"""Build heritage-only GIS derivatives from preserved OSM and Copernicus inputs.

Run with Python 3.11+ and shapely, pyproj, rasterio, numpy, matplotlib, Pillow.
This script does not fetch or change any online data.
"""
from pathlib import Path
from collections import Counter
import csv
import json
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
from pyproj import Proj, Transformer
import rasterio
from rasterio.features import geometry_mask
from rasterio.windows import from_bounds
from shapely.geometry import Point, Polygon, LineString, mapping, shape
from shapely.ops import transform

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw/geospatial"
DATA = ROOT / "datasets"
NORM = ROOT / "processed/normalized-geodata"
MAPS = ROOT / "processed/annotated-maps"
SOURCE = "GEO-01"
COPYRIGHT = "© OpenStreetMap contributors, ODbL 1.0"
DEM_NOTICE = ("produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and "
              "© Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS "
              "by the European Union and ESA; all rights reserved.")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")


def collection(features):
    return {"type": "FeatureCollection", "attribution": COPYRIGHT,
            "license": "https://www.openstreetmap.org/copyright",
            "features": features}


def feature(kind, osm, geometry, projected, category, corroborated=False):
    tags = osm.get("tags", {})
    properties = {
        "id": f"osm-{kind}-{osm['id']}", "name": tags.get("name"),
        "category": category, "source_id": SOURCE,
        "osm_id": osm["id"], "osm_type": kind, "osm_version": osm["version"],
        "osm_timestamp": osm["timestamp"], "tags": tags,
        "existence_confidence": "CORROBORATED" if corroborated else "ESTIMATED",
        "geometry_confidence": "ESTIMATED",
        "geometry_basis": "OSM mapped geometry; survey accuracy unknown",
        "height_m": None, "height_confidence": "UNKNOWN",
        "public_access": "UNKNOWN", "license": "ODbL-1.0",
    }
    if projected.geom_type == "Polygon":
        bounds = projected.bounds
        rectangle = projected.minimum_rotated_rectangle
        corners = list(rectangle.exterior.coords)
        edges = [(math.hypot(b[0]-a[0], b[1]-a[1]), a, b)
                 for a, b in zip(corners, corners[1:])]
        longest = max(edges, key=lambda item: item[0])
        properties.update(
            area_m2=round(projected.area, 1),
            perimeter_m=round(projected.length, 1),
            axes_bbox_m=[round(bounds[2]-bounds[0], 1), round(bounds[3]-bounds[1], 1)],
            oriented_bbox_m=[round(longest[0], 1), round(min(e[0] for e in edges), 1)],
            long_axis_bearing_grid_deg=round(math.degrees(math.atan2(
                longest[2][0]-longest[1][0], longest[2][1]-longest[1][1])) % 180, 1),
        )
    elif projected.geom_type == "LineString":
        properties["length_m"] = round(projected.length, 1)
    if tags.get("access") in {"private", "no"}:
        properties["public_access"] = "RESTRICTED_OSM_TAG"
    return {"type": "Feature", "id": properties["id"],
            "geometry": mapping(geometry), "properties": properties}


def category_for_way(tags):
    if tags.get("building") == "roof":
        return "Roof Structures"
    if "building" in tags:
        return "Architecture"
    if tags.get("historic") == "archaeological_site":
        return "Archaeological Remains"
    if tags.get("highway") in {"footway", "steps", "corridor", "path"}:
        return "Walkways"
    if tags.get("landuse") == "grass" or tags.get("leisure") == "garden" or tags.get("natural") in {"wood", "grassland"}:
        return "Vegetation"
    if tags.get("natural") == "water":
        return "Decorative Objects"
    if tags.get("barrier") in {"wall", "fence", "hedge", "railing"}:
        return "Fences and Railings"
    return None


def category_for_node(tags):
    if tags.get("natural") == "tree":
        return "Vegetation"
    if tags.get("information") == "board":
        return "Signage"
    if tags.get("barrier") == "gate" or "entrance" in tags:
        return "Architecture"
    if tags.get("amenity") in {"toilets", "cafe", "vending_machine"} or tags.get("shop") == "ticket":
        return "Decorative Objects"
    return None


def draw_shape(ax, geom, **style):
    if geom.geom_type == "Polygon":
        ax.fill(*geom.exterior.xy, **style)
    elif geom.geom_type == "LineString":
        ax.plot(*geom.xy, **style)
    elif geom.geom_type == "Point":
        ax.scatter(geom.x, geom.y, **style)


def draw_map(boundary, features, local_transform, stats):
    fig, ax = plt.subplots(figsize=(10, 10), dpi=180)
    fig.patch.set_facecolor("#f8f6f0")
    ax.set_facecolor("#f8f6f0")
    local_boundary = transform(local_transform, boundary)
    draw_shape(ax, local_boundary, color="#efeadc", ec="#403e37", lw=1.5, zorder=1)
    palette = {"Vegetation": "#a9c49b", "Decorative Objects": "#a3c8cf",
               "Roof Structures": "#648ea5", "Architecture": "#b6aa94",
               "Archaeological Remains": "#b96b47"}
    for f in features:
        p = f["properties"]
        g = transform(local_transform, shape(f["geometry"]))
        cat = p["category"]
        if g.geom_type == "Polygon":
            draw_shape(ax, g, color=palette.get(cat, "#aaa999"), ec="#56564e",
                       alpha=.83, lw=.65, zorder=3 if cat in {"Vegetation", "Decorative Objects"} else 4)
        elif g.geom_type == "LineString":
            if cat == "Walkways":
                bridge = p["tags"].get("bridge") == "yes"
                draw_shape(ax, g, color="#c67534" if bridge else "#77746b",
                           ls="--" if bridge else "-", lw=1.15, zorder=5)
            else:
                draw_shape(ax, g, color="#4d504b", lw=.8, zorder=6)
        else:
            draw_shape(ax, g, c="#467645" if cat == "Vegetation" else "#87482f",
                       s=12, ec="white", lw=.4, zorder=7)
        if p["osm_id"] in {185531402, 185531403, 1162175499, 696389287, 6539667033, 6638972473}:
            point = g.representative_point()
            names = {185531402:"Khu A", 185531403:"Khu B", 1162175499:"Khu D*",
                     696389287:"Nhà bát giác*", 6539667033:"Biển chân tảng",
                     6638972473:"Cổng OSM*"}
            ax.annotate(names[p["osm_id"]], (point.x, point.y),
                        xytext=(5, 5), textcoords="offset points", fontsize=8,
                        fontweight="bold", color="#202e32", zorder=8,
                        bbox=dict(boxstyle="round,pad=.16", fc="#fdfcf9", ec="none", alpha=.9))
    ax.axhline(0, color="#817b6b", lw=.55, ls=":", zorder=0)
    ax.axvline(0, color="#817b6b", lw=.55, ls=":", zorder=0)
    ax.scatter(0, 0, marker="+", s=100, color="#1c1c1c", zorder=10)
    xmin, ymin, xmax, ymax = local_boundary.bounds
    ax.annotate("N (grid)", xy=(xmax-5, ymax+12), xytext=(xmax-5, ymax-17),
                ha="center", fontsize=9, arrowprops={"arrowstyle":"-|>", "lw":1.7})
    ax.plot([xmin, xmin+50], [ymin-9, ymin-9], color="#1e302a", lw=2.4)
    ax.text(xmin+25, ymin-16, "50 m", ha="center", fontsize=9)
    ax.set_xlim(xmin-15, xmax+19)
    ax.set_ylim(ymin-22, ymax+22)
    ax.set_aspect("equal")
    ax.set_xlabel("Đông lưới UTM (m)")
    ax.set_ylabel("Bắc lưới UTM (m)")
    ax.set_title("18 HOÀNG DIỆU  |  MẶT BẰNG OSM", loc="left", fontsize=17, fontweight="bold")
    handles = [Patch(fc="#efeadc", ec="#403e37", label="Ranh OSM"),
               Patch(fc=palette["Roof Structures"], label="Mái A/B"),
               Patch(fc=palette["Architecture"], label="Công trình"),
               Patch(fc=palette["Archaeological Remains"], label="Dấu tích"),
               Patch(fc=palette["Vegetation"], label="Cây/cỏ"),
               Patch(fc=palette["Decorative Objects"], label="Nước"),
               Line2D([0], [0], color="#77746b", label="Lối đi"),
               Line2D([0], [0], color="#c67534", ls="--", label="Cầu/sàn"),
               Line2D([0], [0], marker="+", color="#202020", ls="", label="Gốc mô hình")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(.5,-.10), ncol=3,
              fontsize=8, frameon=False)
    fig.text(.08, .03, "© OpenStreetMap contributors (ODbL), 18/12/2026 • "
             "*Tên/vị trí OSM, tiếp cận cần xác nhận.\n"
             "Ranh và hình học cộng đồng; không phải bản đồ địa chính. "
             f"Diện tích tính từ polygon: {stats['area_m2']:,.0f} m².", fontsize=9)
    fig.subplots_adjust(bottom=.19, top=.91, left=.11, right=.95)
    for extension in ("png", "svg"):
        fig.savefig(MAPS / f"site-layout-osm.{extension}", bbox_inches="tight")
    plt.close(fig)


def process_dem(boundary):
    source = next(RAW.glob("Copernicus_DSM_COG_*.tif"))
    with rasterio.open(source) as src:
        window = from_bounds(*boundary.bounds, src.transform).round_offsets().round_lengths()
        array = src.read(1, window=window)
        affine = src.window_transform(window)
        mask = geometry_mask([mapping(boundary)], array.shape, affine, invert=True)
        valid = mask & np.isfinite(array)
        if src.nodata is not None:
            valid &= array != src.nodata
        statistics = dict(
            sample_count=int(valid.sum()), minimum_m=float(array[valid].min()),
            maximum_m=float(array[valid].max()), median_m=float(np.median(array[valid])),
            resolution_deg=list(src.res), source_crs=str(src.crs),
            vertical_datum="EGM2008 orthometric heights (Copernicus product metadata)",
            meaning="DSM includes vegetation, roofs and infrastructure; not a site DTM",
            confidence="ESTIMATED", source_id="GEO-02", attribution=DEM_NOTICE,
        )
        profile = src.profile.copy()
        profile.update(width=array.shape[1], height=array.shape[0], transform=affine,
                       dtype="float32", nodata=-9999, tiled=False, compress="deflate",
                       blockxsize=None, blockysize=None)
        with rasterio.open(NORM/"site-dsm-glo30.tif", "w", **profile) as dest:
            dest.write(np.where(valid, array, -9999).astype("float32"), 1)
            dest.update_tags(source=source.name, attribution=DEM_NOTICE, vertical_datum="EGM2008")
        write_json(NORM/"dsm-statistics.json", statistics)
        fig, ax = plt.subplots(figsize=(6, 6), dpi=160)
        img = ax.imshow(np.where(valid, array, np.nan), cmap="terrain")
        fig.colorbar(img, ax=ax, label="DSM (m, EGM2008)")
        ax.set_title("Copernicus GLO-30 | pixel ~30 m\nMặt bề mặt, không đo cao độ hố khảo cổ")
        ax.set_axis_off()
        fig.text(.02, .03, DEM_NOTICE, wrap=True, fontsize=6)
        fig.savefig(MAPS/"site-dsm-preview.png", bbox_inches="tight")
        plt.close(fig)
    return statistics


def main():
    original = read_json(RAW/"osm-boundary-full.json")
    snapshot = read_json(RAW/"osm-bbox.json")
    nodes = {e["id"]: e for e in snapshot["elements"] if e["type"] == "node"}
    ways = {e["id"]: e for e in snapshot["elements"] if e["type"] == "way"}
    boundary_way = next(e for e in original["elements"] if e["type"] == "way")
    boundary_nodes = {e["id"]: e for e in original["elements"] if e["type"] == "node"}
    boundary = Polygon([(boundary_nodes[i]["lon"], boundary_nodes[i]["lat"])
                        for i in boundary_way["nodes"]])
    assert boundary.is_valid and boundary.exterior.is_ring
    utm = Transformer.from_crs("EPSG:4326", "EPSG:32648", always_xy=True)
    inv = Transformer.from_crs("EPSG:32648", "EPSG:4326", always_xy=True)
    projected_boundary = transform(utm.transform, boundary)
    origin = projected_boundary.centroid
    lon, lat = inv.transform(origin.x, origin.y)
    xmin, ymin, xmax, ymax = projected_boundary.bounds
    stats = {
        "source_id": SOURCE, "osm_way": boundary_way["id"], "osm_version": boundary_way["version"],
        "area_m2": round(projected_boundary.area, 1), "perimeter_m": round(projected_boundary.length, 1),
        "bounds_wgs84_lonlat": list(boundary.bounds),
        "width_east_m": round(xmax-xmin, 1), "length_north_m": round(ymax-ymin, 1),
        "origin": {"method":"UTM polygon area centroid", "crs":"EPSG:32648",
                   "easting_m": origin.x, "northing_m": origin.y,
                   "longitude": lon, "latitude": lat, "vertical_reference": None,
                   "grid_convergence_deg": Proj("EPSG:32648").get_factors(lon, lat).meridian_convergence},
        "bounds_local_xy_m": [round(xmin-origin.x, 2), round(ymin-origin.y, 2),
                              round(xmax-origin.x, 2), round(ymax-origin.y, 2)],
        "geometry_confidence": "ESTIMATED", "attribution": COPYRIGHT,
    }

    def local_transform(x, y, z=None):
        easting, northing = utm.transform(x, y)
        return np.asarray(easting)-origin.x, np.asarray(northing)-origin.y

    boundary_f = feature("way", boundary_way, boundary, projected_boundary, "Terrain", True)
    write_json(DATA/"site-boundary.geojson", collection([boundary_f]))
    features = []
    for way in ways.values():
        tags = way.get("tags", {})
        category = category_for_way(tags)
        if not category or way["id"] == boundary_way["id"] or tags.get("access") in {"private", "no"}:
            continue
        coords = [(nodes[i]["lon"], nodes[i]["lat"]) for i in way["nodes"]]
        is_area = category in {"Architecture", "Roof Structures", "Vegetation", "Archaeological Remains", "Decorative Objects"}
        if is_area and len(coords) >= 4 and coords[0] == coords[-1]:
            geometry = Polygon(coords)
        elif category in {"Walkways", "Fences and Railings"} and len(coords) >= 2:
            geometry = LineString(coords)
        else:
            continue
        if not geometry.is_valid:
            continue
        projected = transform(utm.transform, geometry)
        # Tiny numeric buffer allows coincident boundary vertices; no clipped extraneous areas.
        if not projected_boundary.buffer(.02).covers(projected):
            continue
        corroborated = way["id"] in {185531402, 185531403, 696389287} or tags.get("bridge") == "yes"
        features.append(feature("way", way, geometry, projected, category, corroborated))
    for node in nodes.values():
        tags = node.get("tags", {})
        category = category_for_node(tags)
        if not category or tags.get("access") in {"private", "no"}:
            continue
        geometry = Point(node["lon"], node["lat"])
        if boundary.covers(geometry):
            features.append(feature("node", node, geometry, transform(utm.transform, geometry),
                                    category, node["id"] == 6539667033))
    features.sort(key=lambda f: (f["properties"]["category"], f["id"]))
    building = [f for f in features if f["properties"]["category"] in {"Architecture", "Roof Structures"}
                and f["geometry"]["type"] == "Polygon"]
    write_json(DATA/"building-footprints.geojson", collection(building))
    write_json(NORM/"site-features-wgs84.geojson", collection(features))
    for category, filename in [("Walkways","walkways.geojson"), ("Vegetation","vegetation.geojson"),
                               ("Fences and Railings","walls.geojson"),
                               ("Archaeological Remains","archaeology.geojson")]:
        items = [f for f in features if f["properties"]["category"] == category]
        if items:
            write_json(NORM/filename, collection(items))
    local = []
    for f in [boundary_f, *features]:
        geom = shape(f["geometry"])
        local_geom = transform(local_transform, geom)
        representative = local_geom.representative_point()
        position = inv.transform(representative.x+origin.x, representative.y+origin.y)
        p = f["properties"].copy()
        p["local_geometry_xy_m"] = mapping(local_geom)
        p["representative_point"] = {"longitude": position[0], "latitude": position[1],
                                      "east_m": round(representative.x, 3),
                                      "north_m": round(representative.y, 3), "height_m": None,
                                      "method": "Point on mapped polygon/line/point; not a measured visitor anchor"}
        local.append(p)
    write_json(DATA/"spatial-objects.json", {"crs": "EPSG:32648 offset, XY east/grid north, meters",
               "vertical_known": False, "origin": stats["origin"], "license": "ODbL-1.0",
               "attribution": COPYRIGHT, "objects": local})
    stats["feature_count"] = len(features)
    stats["building_footprint_count"] = len(building)
    stats["counts_by_category"] = dict(Counter(f["properties"]["category"] for f in features))
    stats["dsm"] = process_dem(boundary)
    stats["walkway_total_centerline_m"] = round(sum(
        f["properties"].get("length_m", 0) for f in features
        if f["properties"]["category"] == "Walkways"), 1)
    stats["raised_path_count"] = sum(f["properties"]["tags"].get("bridge") == "yes" for f in features
                                    if f["properties"]["category"] == "Walkways")
    stats["raised_path_total_centerline_m"] = round(sum(
        f["properties"].get("length_m", 0) for f in features
        if f["properties"]["category"] == "Walkways" and f["properties"]["tags"].get("bridge") == "yes"), 1)
    write_json(NORM/"gis-summary.json", stats)
    draw_map(boundary, features, local_transform, stats)

    # Coarse Sentinel scene and independently mapped OSM outlines. Pixel values
    # stay at native resolution. The overlay does not spatially refine the OSM.
    satellite = NORM / "sentinel-2-20261128-tci.tif"
    if satellite.exists():
        with rasterio.open(satellite) as image:
            rgb = np.moveaxis(image.read([1, 2, 3]), 0, -1)
            left, bottom, right, top = image.bounds
        fig, ax = plt.subplots(figsize=(8, 7), dpi=180)
        ax.imshow(rgb, extent=(left-origin.x, right-origin.x, bottom-origin.y, top-origin.y),
                  interpolation="nearest")
        boundary_local = transform(local_transform, boundary)
        ax.plot(*boundary_local.exterior.xy, color="#fff4b2", lw=1.4, label="Ranh OSM")
        for f in building:
            if f["properties"]["category"] != "Roof Structures":
                continue
            g = transform(local_transform, shape(f["geometry"]))
            ax.plot(*g.exterior.xy, color="#41ecf0", lw=1.2)
            pt = g.representative_point()
            ax.text(pt.x, pt.y, f["properties"]["name"], fontsize=9, ha="center", va="center",
                    color="white", bbox=dict(fc="#152e36", ec="none", alpha=.8))
        ax.set_aspect("equal")
        ax.set_title("Sentinel-2 | 28/11/2026\nRGB 10 m + ranh và mái A/B OSM")
        ax.set_xlabel("Đông lưới UTM (m)"); ax.set_ylabel("Bắc lưới UTM (m)")
        ax.legend(loc="lower left")
        fig.text(.06,.02,"Contains modified Copernicus Sentinel data 2026 • © OpenStreetMap contributors (ODbL).\n"
                 "Ảnh phóng pixel gốc; chi tiết mái không được đo từ raster này.",fontsize=8)
        fig.subplots_adjust(bottom=.12)
        fig.savefig(MAPS/"site-satellite-overlay.png", bbox_inches="tight")
        plt.close(fig)
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

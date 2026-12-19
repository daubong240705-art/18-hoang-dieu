"""Kiểm tra schema, khóa ngoại, tệp, quyền và tính nhất quán của bộ bàn giao."""
import collections
import sys
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seed-preparation'))
from common import *


def as_rows(value):
    return value if isinstance(value, list) else [value] if value else []


def indexed(data):
    return {name: {r['id']: r for r in as_rows(value) if 'id' in r} for name, value in data.items()}


ENTITY_TYPES = {'RELIC': 'relics', 'ARTIFACT': 'artifacts', 'ARTICLE': 'articles', 'CATEGORY': 'categories', 'SITE': 'site-profile',
                'BANNER': 'banners', 'MAP_CONFIG': 'map-config', 'MEDIA': 'media-assets', 'QR': 'qr-codes', 'MARKER': 'map-markers',
                'KNOWLEDGE': 'knowledge-documents', 'FEEDBACK': 'demo-feedbacks', 'FAQ': 'faqs', 'PERIOD': 'historical-periods'}
LIST_REFS = {'source_ids': 'sources', 'expected_sources': 'sources', 'relic_ids': 'relics', 'key_relic_ids': 'relics', 'related_relic_ids': 'relics',
             'featured_relic_ids': 'relics', 'artifact_ids': 'artifacts', 'related_artifact_ids': 'artifacts', 'featured_artifact_ids': 'artifacts',
             'article_ids': 'articles', 'related_article_ids': 'articles', 'featured_article_ids': 'articles', 'period_ids': 'historical-periods',
             'periodIds': 'historical-periods', 'periods': 'historical-periods', 'historic_period_ids': 'historical-periods', 'media_ids': 'media-assets',
             'banner_ids': 'banners', 'knowledge_document_ids': 'knowledge-documents', 'materialIds': 'categories', 'materials': 'categories', 'tags': 'categories'}
SCALAR_REFS = {'source_id': 'sources', 'relic_id': 'relics', 'artifact_id': 'artifacts', 'marker_id': 'map-markers', 'script_id': 'narration-scripts',
               'document_id': 'knowledge-documents', 'cover': 'media-assets', 'coverMediaId': 'media-assets', 'audioMediaId': 'media-assets',
               'ogImageMediaId': 'media-assets', 'base_media_id': 'media-assets', 'hero_media_id': 'media-assets', 'image': 'media-assets',
               'desktop_media_id': 'media-assets', 'mobile_media_id': 'media-assets', 'media_id': 'media-assets', 'typeId': 'categories',
               'assignee_id': 'demo-admins', 'actor_id': 'demo-admins', 'author_id': 'demo-admins', 'defaultOgMediaId': 'media-assets'}


class Validation:
    def __init__(self):
        self.errors = []
        self.counts = collections.Counter()
        self.warnings = []
        self.schemas = {k: Draft202012Validator(load(v), format_checker=FormatChecker()) for k, v in load('schemas/schema-index.json').items()}

    def check(self, condition, group, location, message):
        self.counts[group] += 1
        if not condition:
            self.errors.append(f'{group} | {location} | {message}')

    def schema(self, name, row, location):
        if name not in self.schemas:
            return
        errors = list(self.schemas[name].iter_errors(row))
        self.check(not errors, 'schema', location, '; '.join(f'{e.json_path}: {e.message}' for e in errors))

    def validate_graph(self, label_, data, sources):
        lookup = indexed(data)
        lookup['sources'] = {key: r for r in sources for key in [r['id'], *r.get('aliases', [])]}
        entity_ids = set().union(*(set(v) for k, v in lookup.items() if k != 'sources'))

        def foreign(ident, target, location):
            if ident is None:
                return
            allowed = lookup.get(target, {}) if target else entity_ids
            self.check(isinstance(ident, str) and ident in allowed, 'foreign', location, f'{ident} thiếu trong {target or "tập thực thể"}')

        def check_row(name, row, location):
            for key, target in LIST_REFS.items():
                if key in row:
                    for i in row[key] or []:
                        foreign(i, target, location + '.' + key)
            for key, target in SCALAR_REFS.items():
                if key in row and row[key] is not None:
                    foreign(row[key], target, location + '.' + key)
            for key in ('entity_ids', 'related_entity_ids'):
                for i in row.get(key, []):
                    foreign(i, None, location + '.' + key)
            for kind_key, id_key in [('entity_type', 'entity_id'), ('target_type', 'target_id'), ('context_type', 'context_id')]:
                if row.get(id_key):
                    target = ENTITY_TYPES.get(row.get(kind_key))
                    self.check(target is not None, 'foreign', location, f'Loại thực thể chưa biết: {row.get(kind_key)}')
                    foreign(row[id_key], target, location + '.' + id_key)
            for item in row.get('gallery', []):
                foreign(item['mediaId'], 'media-assets', location + '.gallery')
            for item in row.get('images', []):
                foreign(item.get('mediaId') if isinstance(item, dict) else item, 'media-assets', location + '.images')
            if name == 'articles':
                for topic in row.get('topics', []):
                    foreign(topic, 'categories', location + '.topics')
                foreign(row.get('topic'), 'categories', location + '.topic')
            if name in {'artifacts', 'relics'} and row.get('typeId'):
                expected = 'RELIC_TYPE' if name == 'relics' else 'ARTIFACT_TYPE'
                self.check(lookup['categories'].get(row['typeId'], {}).get('type') == expected, 'foreign', location, 'Sai loại danh mục')
            if name == 'artifacts':
                for material in row.get('materialIds', []):
                    self.check(lookup['categories'].get(material, {}).get('type') == 'MATERIAL', 'foreign', location, 'Sai danh mục chất liệu')
            if row.get('context'):
                ctx = row['context']
                foreign(ctx.get('id'), ENTITY_TYPES.get(ctx.get('type')), location + '.context')
            for part in ['area_observations', 'notes', 'messages']:
                for nested in row.get(part, []) if isinstance(row.get(part), list) else []:
                    if isinstance(nested, dict):
                        check_row(name, nested, location + '.' + part)
            for part in ['metadata', 'props', 'seo']:
                nested = row.get(part)
                if isinstance(nested, dict):
                    # Metadata POI/ảnh Phase 01 là định danh truy vết hồ sơ gốc, không phải FK CMS.
                    for key in ('source_ids', 'entity_ids', 'marker_id', 'defaultOgMediaId'):
                        if key in nested:
                            check_row(name, {key: nested[key]}, location + '.' + part)

        for name, value in data.items():
            records = as_rows(value)
            ids = [r['id'] for r in records if 'id' in r]
            self.check(len(ids) == len(set(ids)), 'duplicate', label_ + '/' + name, 'ID trùng')
            slugs = [(r.get('type') if name in {'categories', 'tags'} else '', r['slug']) for r in records if 'slug' in r and name not in {'qr-codes', 'search-dictionary'}]
            self.check(len(slugs) == len(set(slugs)), 'duplicate', label_ + '/' + name, 'Slug trùng')
            for row in records:
                location = f'{label_}/{name}/{row.get("id", "singleton")}'
                self.schema(name, row, location)
                check_row(name, row, location)
                self.files(row, location)

        if 'map-config' in data and data['map-config']:
            config = data['map-config']
            self.check(config['min_east_m'] < config['max_east_m'] and config['min_north_m'] < config['max_north_m'], 'map', label_, 'Khung bao không hợp lệ')
            covered = set()
            for marker in data.get('map-markers', []):
                self.check(config['min_east_m'] <= marker['east_m'] <= config['max_east_m'] and config['min_north_m'] <= marker['north_m'] <= config['max_north_m'], 'map', marker['id'], 'Tọa độ ngoài khung')
                self.check(marker['relic_id'] not in covered, 'map', marker['id'], 'Một di tích có nhiều marker')
                self.check(not marker['visible'] or marker['confidence'] in CONFIRMED, 'map', marker['id'], 'Marker chưa xác minh lại công khai')
                covered.add(marker['relic_id'])
            for mapping in data.get('spatial-content-mapping', []):
                marker = lookup['map-markers'].get(mapping['marker_id'])
                self.check((marker is not None and all(mapping[k] == marker[k] for k in ['relic_id', 'east_m', 'north_m'])) or (mapping['marker_id'] is None and mapping['east_m'] is None and mapping['north_m'] is None),
                           'map', mapping['id'], 'Mapping khác tọa độ marker hoặc điểm chưa có anchor lại được định vị')

        for row in data.get('qr-codes', []):
            entity = lookup[ENTITY_TYPES[row['target_type']]].get(row['target_id'], {})
            route = '/di-tich/' if row['target_type'] == 'RELIC' else '/hien-vat/'
            self.check(entity.get('code') == row['code'] and row['path'] == '/qr/' + row['code'] and row['target_path'] == route + entity.get('slug', ''), 'qr', row['id'], 'Mã hoặc đích QR sai')
            self.check(bool(row['qr_path']) == bool(row['base_url']), 'qr', row['id'], 'PNG cần có origin thực tế')
        for relic in data.get('relics', []):
            expected = {a['id'] for a in data.get('artifacts', []) if relic['id'] in a['relic_ids']}
            self.check(set(relic['artifact_ids']) == expected == set(relic['related_artifact_ids']), 'relation', relic['id'], 'Quan hệ di tích – hiện vật lệch')
        for row in data.get('media-assets', []):
            if row['status'] == 'READY':
                self.check(rights(row) == 'REUSABLE' and bool(row['local_path']) and bool(row['sourceNote']) and bool(row['license']), 'rights', row['id'], 'Tệp sẵn sàng thiếu quyền/nguồn')
                if row['local_path'] and (ROOT / row['local_path']).is_file():
                    path = ROOT / row['local_path']
                    self.check(path.stat().st_size == row['sizeBytes'], 'file', row['id'], 'Sai số byte')
                    if row['kind'] == 'IMAGE' and path.suffix.lower() != '.svg':
                        try:
                            with Image.open(path) as img:
                                self.check(img.size == (row['width'], row['height']), 'file', row['id'], 'Sai kích thước ảnh')
                                img.verify()
                        except Exception as error:
                            self.check(False, 'file', row['id'], str(error))
            else:
                self.check(row['local_path'] is None and not row['publishable'], 'rights', row['id'], 'Metadata chưa tải lại có đường dẫn hoặc cờ xuất bản')
        hashes = [r['sha256'] for r in data.get('media-assets', []) if r.get('sha256') and r['status']=='READY']
        self.check(len(hashes) == len(set(hashes)), 'duplicate', label_ + '/media-assets', 'Checksum tệp trùng')

    def files(self, value, location):
        if isinstance(value, list):
            for child in value:
                self.files(child, location)
            return
        if not isinstance(value, dict):
            return
        keys = {'local_path', 'raw_path', 'content_path', 'background_path', 'audio_path', 'qr_path', 'processed_path'}
        for key, child in value.items():
            paths = [child] if key in keys and child else child if key == 'source_data_paths' else []
            for path in paths:
                p = (ROOT / path).resolve()
                self.check(p.is_relative_to(ROOT) and p.is_file(), 'file', location, f'Tệp không tồn tại trong workspace: {path}')
                if p.is_file() and p.is_relative_to(ROOT):
                    sha = value.get('original_sha256') if key == 'raw_path' else value.get('sha256') if key in {'local_path', 'background_path'} else None
                    if sha:
                        self.check(checksum(p.relative_to(ROOT)) == sha, 'file', location, f'Sai SHA-256: {path}')
            self.files(child, location)

    def run(self):
        datasets = {p.stem: load(p.relative_to(ROOT)) for p in (ROOT / 'datasets').glob('*.json')}
        demo = {p.stem: load(p.relative_to(ROOT)) for p in (ROOT / 'demo-only').glob('*.json')}
        sources = load('sources/sources.json')
        aliases = [i for row in sources for i in [row['id'], *row['aliases']]]
        self.check(len(aliases) == len(set(aliases)), 'duplicate', 'sources', 'ID hoặc alias nguồn trùng')
        for row in sources:
            self.schema('sources', row, row['id'])
            self.files(row, row['id'])
        chunks = [json.loads(line) for line in (ROOT / 'datasets/rag-ingestion.jsonl').read_text(encoding='utf-8').splitlines() if line]
        self.validate_graph('workspace', {**datasets, **demo, 'rag-ingestion': chunks}, sources)
        public = load('deliverables/publishable-dataset.json')
        self.validate_graph('publishable', public['datasets'], public['source_references'])
        for name, value in public['datasets'].items():
            for row in as_rows(value):
                self.check(not row.get('is_mock') and row.get('data_type') != 'SYNTHETIC', 'rights', name, 'Dữ liệu demo lọt vào tập công khai')
                if 'rights' in row:
                    self.check(row['rights'] == 'REUSABLE', 'rights', row.get('id', name), 'Quyền không đủ')
        packaged = load('deliverables/demo-dataset.json')
        self.check(packaged['datasets'] == datasets and packaged['demo_only'] == demo and packaged['sources'] == sources, 'package', 'demo-dataset', 'Bộ tổng hợp đã cũ')
        for package in (packaged, public):
            expected = {(r['id'], aid) for r in package['datasets']['relics'] for aid in r['artifact_ids']}
            actual = [(r['relic_id'], r['artifact_id']) for r in package['relic_artifacts']]
            self.check(expected == set(actual) and len(actual) == len(expected), 'relation', package['mode'], 'Bảng nối di tích – hiện vật khác dữ liệu nguồn')
        mapping = load('deliverables/id-map.json')
        self.check(len(set(mapping.values())) == len(mapping) and all(v == stable_id(k) for k, v in mapping.items()), 'package', 'id-map', 'UUID không ổn định hoặc trùng')
        self.check(all('password' not in str(k).lower() for r in demo['demo-admins'] for k in r), 'privacy', 'demo-admins', 'Có trường mật khẩu trong dữ liệu')
        self.check({r['role'] for r in demo['demo-admins']} == {'ADMIN', 'EDITOR'}, 'privacy', 'demo-admins', 'Vai trò ngoài D1')
        assets = load('deliverables/asset-manifest.json')
        self.check(assets['ready_count'] == sum(r['upload_eligible'] for r in assets['assets']), 'package', 'asset-manifest', 'Sai thống kê asset')
        self.check(all(not r['upload_eligible'] or rights(r) == 'REUSABLE' and r['status'] == 'READY' for r in assets['assets']), 'rights', 'asset-manifest', 'Asset upload sai quyền')
        manifest = load('deliverables/seed-manifest.json')
        self.files(manifest, 'seed-manifest')
        self.check(all(manifest['counts'][n] == len(as_rows(v)) for n, v in {**datasets, **demo}.items()), 'package', 'seed-manifest', 'Sai số lượng')
        result = {'status': 'PASS' if not self.errors else 'FAIL', 'checks': dict(self.counts), 'errors': self.errors, 'warnings': self.warnings,
                  'schemas': len(self.schemas), 'rag_chunks': len(chunks), 'source_aliases': len(aliases)}
        write('reports/validation-results.json', result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return not self.errors


if __name__ == '__main__':
    raise SystemExit(0 if Validation().run() else 1)

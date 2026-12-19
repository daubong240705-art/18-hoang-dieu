"""Ghi JSON Schema Draft 2020-12 cho các bản ghi bàn giao."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seed-preparation'))
from common import write, RIGHTS

STRING = {'type': 'string', 'minLength': 1}
NULL_STRING = {'type': ['string', 'null']}
INTEGER = {'type': 'integer'}
NULL_INT = {'type': ['integer', 'null']}
NUMBER = {'type': 'number'}
BOOLEAN = {'type': 'boolean'}
URL = {'type': ['string', 'null'], 'pattern': '^https?://'}
DATE = {'type': ['string', 'null'], 'format': 'date'}
HASH = {'type': ['string', 'null'], 'pattern': '^[a-f0-9]{64}$'}
ID = {'type': 'string', 'pattern': '^[A-Z][A-Z0-9-]+$'}
NULL_ID = {'anyOf': [ID, {'type': 'null'}]}
SLUG = {'type': 'string', 'pattern': '^[a-z0-9]+(?:-[a-z0-9]+)*$', 'maxLength': 120}
IDS = {'type': 'array', 'items': ID, 'uniqueItems': True}
TEXTS = {'type': 'array', 'items': STRING}
CONFIDENCE = {'enum': ['VERIFIED', 'CORROBORATED', 'ESTIMATED', 'UNKNOWN']}
RIGHT = {'enum': sorted(RIGHTS)}
STATUS = {'enum': ['DRAFT', 'PENDING_REVIEW', 'PUBLISHED', 'ARCHIVED']}
REFERENCE = {'type': 'object', 'required': ['kind', 'title'], 'properties': {
    'kind': {'enum': ['BOOK', 'JOURNAL', 'EXCAVATION_REPORT', 'WEBSITE', 'ARCHIVE', 'INTERVIEW', 'OTHER']},
    'title': {**STRING, 'maxLength': 500}, 'authors': {**NULL_STRING, 'maxLength': 500},
    'publisher': {**NULL_STRING, 'maxLength': 300}, 'year': {**NULL_STRING, 'maxLength': 20},
    'pages': {**NULL_STRING, 'maxLength': 50}, 'url': URL, 'accessedAt': DATE, 'note': {**NULL_STRING, 'maxLength': 1000}}}
GALLERY = {'type': 'array', 'maxItems': 50, 'items': {'type': 'object', 'required': ['mediaId', 'caption'],
           'properties': {'mediaId': ID, 'caption': {**NULL_STRING, 'maxLength': 500}}}}
CONTENT = {'id': ID, 'language': {'const': 'vi'}, 'status': STATUS, 'source_ids': {**IDS, 'minItems': 1},
           'confidence': CONFIDENCE, 'data_type': {'enum': ['FACTUAL', 'DERIVED', 'ESTIMATED']}, 'rights': RIGHT,
           'references': {'type': 'array', 'maxItems': 50, 'items': REFERENCE}, 'media_ids': IDS}
NAMED = {'name': STRING, 'slug': SLUG}
LOCATED = {'east_m': NUMBER, 'north_m': NUMBER}
OBJECT = {'type': 'object'}
ARRAY = {'type': 'array'}
MEDIA = {'cover': NULL_ID, 'coverMediaId': NULL_ID, 'gallery': GALLERY}
RELATION = {'relic_ids': IDS, 'artifact_ids': IDS, 'period_ids': IDS, 'article_ids': IDS}
RELIC_FIELDS = {**NAMED, **MEDIA, 'code': {'pattern': '^DT-[0-9]{4,}$', 'type': 'string'},
                'altNames': {**TEXTS, 'maxItems': 20, 'items': {**STRING, 'maxLength': 100}},
                'typeId': NULL_ID, 'periodIds': {**IDS, 'maxItems': 20}, 'summary': {'type': 'string', 'minLength': 20, 'maxLength': 300},
                'datingText': {**NULL_STRING, 'maxLength': 200}, 'locationText': {**NULL_STRING, 'maxLength': 200},
                'bodyHtml': {**STRING, 'maxLength': 100000}, 'significanceHtml': {**NULL_STRING, 'maxLength': 100000},
                'audioTranscript': {**NULL_STRING, 'maxLength': 20000}, 'seoTitle': {**NULL_STRING, 'maxLength': 200},
                'seoDescription': {**NULL_STRING, 'maxLength': 300}, 'audioMediaId': NULL_ID, 'ogImageMediaId': NULL_ID,
                'sortOrder': {'type': 'integer', 'minimum': 0, 'maximum': 1000000}}
CATEGORY = {**NAMED, 'type': {'enum': ['HISTORICAL_PERIOD', 'RELIC_TYPE', 'ARTIFACT_TYPE', 'MATERIAL', 'ARTICLE_TOPIC', 'TAG']},
            'start_year': NULL_INT, 'end_year': NULL_INT, 'source_note': NULL_STRING, 'active': BOOLEAN, 'sort_order': INTEGER}


def record(name, properties, required=None):
    return {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'title': name, 'type': 'object',
            'properties': properties, 'required': list(properties) if required is None else required}


def main():
    models = {
        'relics': record('Di tích', {**CONTENT, **RELIC_FIELDS, 'artifact_ids': IDS, 'article_ids': IDS}),
        'artifacts': record('Hiện vật', {**CONTENT, **NAMED, **MEDIA, **RELATION, 'code': {'type': 'string', 'pattern': '^HV-[0-9]{4,}$'},
                            'typeId': NULL_ID, 'periodIds': IDS, 'materialIds': IDS, 'datingText': NULL_STRING, 'dimensionsText': NULL_STRING,
                            'bodyHtml': STRING, 'summary': RELIC_FIELDS['summary'], 'significanceHtml': NULL_STRING,
                            'audioTranscript': NULL_STRING, 'locationText': NULL_STRING},
                            [*CONTENT, *NAMED, *MEDIA, 'code', 'typeId', 'periodIds', 'materialIds', 'datingText', 'dimensionsText', 'bodyHtml', 'summary', 'significanceHtml', 'audioTranscript', 'locationText', 'relic_ids', 'article_ids']),
        'articles': record('Bài viết', {**CONTENT, **MEDIA, **RELATION, 'title': STRING, 'slug': SLUG, 'summary': STRING, 'bodyHtml': STRING, 'topics': IDS, 'tags': IDS, 'content_path': STRING},
                           [*CONTENT, *MEDIA, 'title', 'slug', 'summary', 'bodyHtml', 'topics', 'tags', 'content_path', 'relic_ids', 'artifact_ids', 'period_ids']),
        'media-assets': record('Tài nguyên', {'id': ID, 'kind': {'enum': ['IMAGE', 'AUDIO', 'VIDEO', 'DOCUMENT']}, 'title': STRING, 'rights': RIGHT,
                            'source_ids': IDS, 'entity_ids': IDS, 'source_page': URL, 'original_url': URL, 'author': NULL_STRING, 'license': NULL_STRING,
                            'license_url': URL, 'accessedAt': DATE, 'local_path': NULL_STRING, 'raw_path': NULL_STRING, 'sha256': HASH, 'sourceNote': NULL_STRING,
                            'width': NULL_INT, 'height': NULL_INT, 'sizeBytes': NULL_INT, 'mimeType': NULL_STRING, 'status': {'enum': ['READY', 'NOT_DOWNLOADED']}, 'publishable': BOOLEAN}),
        'sources': record('Nguồn', {'id': ID, 'aliases': IDS, 'title': STRING, 'url': URL, 'publisher': NULL_STRING, 'kind': STRING,
                      'accessedAt': DATE, 'confidence': CONFIDENCE, 'rights': RIGHT, 'license': NULL_STRING, 'local_path': NULL_STRING}),
        'site-profile': record('Hồ sơ địa điểm', {**CONTENT, **NAMED, **MEDIA, 'summary': STRING, 'introduction': STRING, 'key_relic_ids': IDS, 'historic_period_ids': IDS}),
        'historical-periods': record('Thời kỳ', {**CONTENT, **NAMED, **MEDIA, 'start_year': INTEGER, 'end_year': INTEGER, 'source_note': STRING, 'relic_ids': IDS, 'artifact_ids': IDS}),
        'categories': record('Danh mục', {'id': ID, **CATEGORY}),
        'tags': record('Nhãn', {'id': ID, **CATEGORY, 'type': {'const': 'TAG'}}),
        'timeline-events': record('Dòng thời gian', {**CONTENT, **RELATION, 'title': STRING, 'start_year': NULL_INT, 'end_year': NULL_INT, 'date_text': STRING, 'summary': STRING, 'image': NULL_ID},
                                  [*CONTENT, 'title', 'start_year', 'end_year', 'date_text', 'summary', 'image', 'relic_ids', 'artifact_ids', 'period_ids']),
        'visitor-information': record('Thông tin tham quan', {**CONTENT, 'key': STRING, 'scope': STRING, 'value': {}, 'verified': BOOLEAN}),
        'faqs': record('Hỏi đáp', {**CONTENT, 'question': STRING, 'answer': STRING, 'use_for_chatbot': BOOLEAN, 'knowledge_document_ids': IDS}),
        'media-relations': record('Quan hệ tài nguyên', {'id': ID, 'media_id': ID, 'entity_id': ID, 'entity_type': STRING, 'role': STRING, 'caption': NULL_STRING, 'sort_order': INTEGER}),
        'map-config': record('Sơ đồ 2D', {'id': ID, 'base_media_id': ID, 'background_path': STRING, 'source_ids': IDS, 'crs': {'const': 'EPSG:32648'}, 'origin': OBJECT,
                       **{k: NUMBER for k in ['min_east_m', 'min_north_m', 'max_east_m', 'max_north_m']}, 'attribution': STRING, 'sha256': HASH}),
        'map-markers': record('Marker 2D', {'id': ID, 'relic_id': ID, **LOCATED, 'type': {'enum': ['POINT', 'ZONE']}, 'visible': BOOLEAN,
                        'source_ids': IDS, 'confidence': CONFIDENCE, **{k: {'type': 'null'} for k in ['x', 'y', 'z', 'mesh', 'camera']}, 'mapping_3d_note': STRING}),
        'spatial-content-mapping': record('Ánh xạ POI', {'id': ID, 'relic_id': ID, 'poi_id': ID, 'marker_id': NULL_ID, 'east_m': {'type': ['number','null']}, 'north_m': {'type': ['number','null']},
                                     'confidence': CONFIDENCE, 'source_ids': IDS, **{k: {'type': 'null'} for k in ['x', 'y', 'z', 'mesh', 'camera', 'height_m']}, 'mapping_3d_note': STRING}),
        'qr-codes': record('QR', {'id': ID, 'code': {'type': 'string', 'pattern': '^(DT|HV)-[0-9]{4,}$'}, 'target_type': {'enum': ['RELIC','ARTIFACT']}, 'target_id': ID,
                          'slug': SLUG, 'path': {'type': 'string', 'pattern': '^/qr/(DT|HV)-[0-9]{4,}$'}, 'target_path': STRING, 'qr_path': NULL_STRING, 'base_url': URL}),
        'narration-scripts': record('Kịch bản lời đọc', {'id': ID, 'target_id': ID, 'target_type': {'enum': ['RELIC','ARTIFACT']}, 'text': STRING, 'local_path': STRING, 'source_ids': IDS, 'confidence': CONFIDENCE, 'rights': RIGHT, 'audio_path': NULL_STRING}),
        'audio-manifest': record('Âm thanh', {'id': ID, 'script_id': ID, 'target_id': ID, 'target_type': STRING, 'audio_path': NULL_STRING, 'status': STRING, 'reason': NULL_STRING}),
        'banners': record('Banner', {'id': ID, 'title': STRING, 'description': STRING, 'cta_url': STRING, 'desktop_media_id': NULL_ID, 'mobile_media_id': NULL_ID, 'enabled': BOOLEAN, 'rights': RIGHT, 'status': STATUS}),
        'homepage': record('Trang chủ', {'id': ID, 'title': STRING, 'intro': STRING, 'hero_media_id': NULL_ID, 'banner_ids': IDS, 'featured_relic_ids': IDS, 'featured_artifact_ids': IDS, 'featured_article_ids': IDS, 'source_ids': IDS, 'sections': ARRAY}),
        'website-settings': record('Thiết lập website', {'siteName': STRING, 'defaultLanguage': {'const': 'vi'}, 'timezone': {'const': 'Asia/Ho_Chi_Minh'}, 'reviewRequired': BOOLEAN, 'publicBaseUrl': URL, 'ai': OBJECT, 'seo': OBJECT}),
        'knowledge-documents': record('Tài liệu tri thức', {'id': ID, 'title': STRING, 'content': STRING, 'source_type': {'enum': ['CMS','FILE']}, 'source_ids': IDS, 'entity_ids': IDS, 'use_for_chatbot': BOOLEAN, 'requires_published_cms': BOOLEAN, 'confidence': CONFIDENCE, 'rights': RIGHT, 'local_path': STRING, 'sha256': HASH}),
        'rag-ingestion': record('Đoạn RAG', {'id': ID, 'document_id': ID, 'ordinal': INTEGER, 'content': STRING, 'metadata': OBJECT}),
        'ai-evaluation-dataset': record('Đánh giá AI', {'id': ID, 'question': STRING, 'expected_answer': STRING, 'expected_sources': IDS, 'related_entity_ids': IDS, 'expected_behavior': STRING, 'context': {'type': ['object','null']}}),
        'search-dictionary': record('Từ điển tìm kiếm', {'id': ID, 'entity_id': ID, 'entity_type': STRING, 'title': STRING, 'slug': SLUG, 'terms': TEXTS, 'unaccented_terms': TEXTS, 'source_ids': IDS, 'period_ids': IDS}),
    }
    mock = {'id': ID, 'is_mock': {'const': True}, 'data_type': {'const': 'SYNTHETIC'}}
    models.update({
        'demo-roles': record('Vai trò demo', {**mock, 'id': {'enum': ['ADMIN','EDITOR']}, 'name': STRING}),
        'demo-admins': record('Tài khoản demo', {**mock, 'email': {'type': 'string', 'pattern': '@example\\.invalid$'}, 'fullName': STRING, 'role': {'enum': ['ADMIN','EDITOR']}, 'status': STRING}),
        'demo-feedbacks': record('Phản hồi demo', {**mock, 'kind': STRING, 'message': STRING, 'status': STRING, 'target_id': NULL_ID, 'assignee_id': NULL_ID, 'contact_email': {'type': 'null'}, 'notes': ARRAY}),
        'demo-ai-sessions': record('Hội thoại demo', {**mock, 'context_type': STRING, 'context_id': NULL_ID, 'messages': ARRAY}),
        'demo-analytics-events': record('Thống kê demo', {**mock, 'event_type': STRING, 'at': {'type': 'string', 'format': 'date-time'}, 'target_id': NULL_ID, 'props': OBJECT}),
        'demo-audit-logs': record('Nhật ký demo', {**mock, 'actor_id': ID, 'action': STRING, 'target_id': NULL_ID, 'at': {'type': 'string', 'format': 'date-time'}}),
    })
    names = {'relics': 'relic', 'artifacts': 'artifact', 'articles': 'article', 'media-assets': 'media-asset', 'sources': 'source'}
    index = {}
    for key, schema in models.items():
        path = f'schemas/{names[key]}.schema.json' if key in names else f'schemas/other-schemas/{key}.schema.json'
        write(path, schema)
        index[key] = path
    write('schemas/schema-index.json', index)


if __name__ == '__main__':
    main()

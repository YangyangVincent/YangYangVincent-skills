#!/usr/bin/env python3
"""Fetch the exact public official source into a separate directory; never update installed rules."""
import argparse
import datetime
import hashlib
import json
import urllib.request
from pathlib import Path

SOURCE = 'https://pgy.xiaohongshu.com/help/detail?id=9dc88838d2254b3f33b469c4a1232651&userType=6'
API = 'https://pgy.xiaohongshu.com/api/pgy/help/doc?shortcutId=9dc88838d2254b3f33b469c4a1232651&role=6'

def extract(node):
    if isinstance(node, list):
        return ''.join(extract(n) for n in node)
    if not isinstance(node, dict):
        return ''
    kind = node.get('type', '')
    if kind == 'image':
        return '[示例图片: ' + node.get('key', '') + ']\n'
    value = node.get('text', '') + extract(node.get('children', []))
    if kind == 'td':
        return value.strip().replace('\n', ' / ') + ' | '
    if kind == 'tr':
        return '| ' + value + '\n'
    if kind.startswith('h') and kind[1:].isdigit():
        return '\n' + '#' * int(kind[1:]) + ' ' + value + '\n'
    if kind in ('paragraph', 'numbered-list', 'bulleted-list', 'title'):
        return value + '\n'
    return value

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True, type=Path)
    args = p.parse_args()
    out = args.out.expanduser().resolve()
    skill = Path(__file__).resolve().parent.parent
    if out == skill or skill in out.parents:
        p.error('Use a temporary directory outside the installed skill.')
    request = urllib.request.Request(API, headers={'User-Agent': 'Mozilla/5.0', 'Referer': SOURCE})
    payload = urllib.request.urlopen(request, timeout=30).read()
    response = json.loads(payload)
    if not response.get('success') or not isinstance(response.get('data'), dict):
        raise RuntimeError('Official source returned no usable document.')
    data = response['data']
    doc = json.loads(data['content'])
    if not isinstance(doc, dict) or not doc.get('children'):
        raise RuntimeError('Unsupported source structure; inspect manually.')
    out.mkdir(parents=True, exist_ok=True)
    for name in ('source-response.json', 'current-rules.txt', 'metadata.json'):
        if (out / name).exists():
            raise FileExistsError('Use a new output directory: ' + str(out / name))
    metadata = {'source': SOURCE, 'api': API, 'retrieved_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                'title': data.get('title'), 'updateTime': data.get('updateTime'),
                'content_sha256': hashlib.sha256(data['content'].encode()).hexdigest(),
                'note': 'Text and source tree only; image URLs and embedded nodes must be rechecked before adopting a new version.'}
    (out / 'source-response.json').write_bytes(payload)
    (out / 'current-rules.txt').write_text(extract(doc), encoding='utf-8')
    (out / 'metadata.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(metadata, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

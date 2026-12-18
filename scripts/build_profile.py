#!/usr/bin/env python3
"""Build the clean remote-hiring README and scoped project evidence doc."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def safe_url(value):
    target = urlsplit(value)
    if (target.scheme != 'https' or not target.netloc or target.username or target.password
            or any(c in value for c in '\r\n <>"')):
        raise ValueError('Project and source links must be ordinary HTTPS URLs')
    return value


def plain(value):
    if not isinstance(value, str) or not value.strip() or any(c in value for c in '\n\r<>`[]'):
        raise ValueError('Use nonempty plain text for project copy')
    return value


def project_catalog():
    projects = json.loads((ROOT / 'data/additional-projects.json').read_text())
    if not isinstance(projects, list):
        raise ValueError('Additional projects must be a JSON list')
    seen = set()
    for p in projects:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', p['id']) or p['id'] in seen:
            raise ValueError('Project IDs must be unique lowercase slugs')
        seen.add(p['id'])
        for key in ('name', 'summary'):
            plain(p[key])
        safe_url(p['url'])
        for key in ('stack', 'badges', 'highlights'):
            if not isinstance(p.get(key, []), list):
                raise ValueError(f'{key} must be a list')
            for value in p.get(key, []):
                plain(value)
        for opt in ('period', 'card_title', 'button', 'emoji'):
            if p.get(opt):
                plain(p[opt])
        for source in p.get('sources', []):
            safe_url(source)
        for item in p.get('evidence', []):
            for key in ('id', 'status', 'claim', 'scope'):
                plain(item[key])
    return projects


def evidence_document(projects):
    lines = [
        '# Project evidence and scope',
        '',
        'These are the owner-supplied, dated project records. OBSERVED, IMPLEMENTED, and REPORTED',
        'retain the meanings and limitations supplied by the owner. This profile update does not',
        'rerun the historical test suites, restore drills, production workloads, or provider gates.',
        '',
        'The Rolewisp website could not be read by the web verification tool during this update;',
        'its URL is retained as supplied, without asserting present availability. The supplied',
        'Immune System source files were inspected: the diagnosis client is heuristic, the risk',
        'agent has explicit safety boundaries, and all five domain job families are present.',
        '',
    ]
    for p in projects:
        lines += ['## ' + p['id'].replace('-', ' ').title(), '', f'**{p["name"]}**', '']
        if p.get('period'):
            lines += ['Activity observed: ' + p['period'] + '.', '']
        if p.get('stack'):
            lines += ['Stack: ' + ', '.join(p['stack']) + '.', '']
        for item in p.get('evidence', []):
            lines += [
                f'### {item["id"]} — {item["status"]}',
                '',
                item['claim'],
                '',
                '**Scope and limits:** ' + item['scope'],
                '',
            ]
        lines += ['### Sources', '']
        for n, url in enumerate(p.get('sources', [p['url']]), 1):
            name = urlsplit(url).path.rsplit('/', 1)[-1] or 'Application'
            lines.append(f'- [{name} ({n})]({url})')
        lines.append('')
    return '\n'.join(lines)


def main():
    projects = project_catalog()
    snapshot = json.loads((ROOT / 'data/contributions.json').read_text())
    if snapshot['total'] != sum(day['count'] for day in snapshot['days']):
        raise ValueError('Contribution total must match dated daily data')
    content = (ROOT / 'templates/profile.md').read_text(encoding='utf-8')
    (ROOT / 'docs').mkdir(exist_ok=True)
    (ROOT / 'docs/PROJECT_EVIDENCE.md').write_text(evidence_document(projects), encoding='utf-8')
    (ROOT / 'README.md').write_text(content, encoding='utf-8')
    print(f'Built clean remote-hiring README and evidence doc for {len(projects)} recorded projects')


if __name__ == '__main__':
    main()

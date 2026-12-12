"""Conservative source-level gate; ambiguous cases require explicit review."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

TERM = re.compile(r'\b(?:włącze\w*|włącza\w*|włączy\w*|włoże\w*|wkłada\w*|włoży\w*)\b', re.I)
PROJECTIVE = re.compile(r'\bprojektyw\w*\b', re.I)
INTEGRAL = re.compile(r'\\(?:int|iint|iiint|iiiint|idotsint|oint|oiint|oiiint|intop|smallint)(?![A-Za-z])')
DOMAIN = re.compile(r'\s*(?:(?:\\(?:limits|nolimits|displaystyle|textstyle))\s*)*[_^]')
SKIP = re.compile(r'\\(?:label|ref|eqref|pageref|autoref|cref|Cref|cite|input)\s*\{[^{}]*\}|\\begin\{(lstlisting|verbatim|minted)\}[\s\S]*?\\end\{\1\}|(?<!\\)%[^\n]*')
SAFE_TERM = re.compile(r'\b(?:zasad\w*\s+włączeń\s+i\s+wyłączeń)\b', re.I)

def scan(source, path):
    cleaned = SKIP.sub(lambda m: ''.join('\n' if c == '\n' else ' ' for c in m.group()), source)
    for pattern, rule in [(TERM, 'embedding-context'), (PROJECTIVE, 'projective-context'), (INTEGRAL, 'integral-domain')]:
        for m in pattern.finditer(cleaned):
            if rule == 'integral-domain' and DOMAIN.match(cleaned, m.end()):
                continue
            if rule == 'embedding-context' and any(s.start() <= m.start() < s.end() for s in SAFE_TERM.finditer(cleaned)):
                continue
            line = cleaned.count('\n', 0, m.start()) + 1
            # Bind approval to the complete source, not a mutable line number alone.
            digest = hashlib.sha256(source.encode()).hexdigest()
            key = hashlib.sha256(f'{path}:{digest}:{m.start()}:{rule}'.encode()).hexdigest()
            yield dict(id=key, path=path, line=line, rule=rule, token=m.group(),
                       context=cleaned[max(0,m.start()-100):m.end()+100], offset=m.start(), status='REVIEW')


# Context evidence is for lexical decisions only, never E3/DG-01 or mathematical
# proof validity. Preserve exact TeX, including labels, macros and whitespace.
# Identical contexts in one source do not receive reusable identities.
def context_scan(source, path):
    findings = list(scan(source, path))
    boundaries = [0] + [m.end() for m in re.finditer(r'\n[ \t]*\n', source)]
    if boundaries[-1] != len(source):
        boundaries.append(len(source))
    from bisect import bisect_right
    paragraphs = [source[a:b] for a, b in zip(boundaries, boundaries[1:])]
    headings = list(re.finditer(r'(?m)^[ \t]*\\(?:chapter|section|subsection|subsubsection)\*?\s*\{[^\n]*', source))
    # Bind also to the structural heading and immediately adjacent paragraphs.
    for f in findings:
        i = bisect_right(boundaries, f['offset']) - 1
        heading = next((h.group() for h in reversed(headings) if h.start() <= f['offset']), '')
        context = [path, f['rule'], f['token'], heading, f['offset']-boundaries[i],
                   paragraphs[i-1] if i else '', paragraphs[i],
                   paragraphs[i+1] if i+1 < len(paragraphs) else '']
        f['context_id'] = 'context-v1:' + hashlib.sha256(
            json.dumps(context, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
    counts = Counter(f['context_id'] for f in findings)
    for f in findings:
        if counts[f['context_id']] != 1:
            f['context_id'] = None
    return findings

def apply_approval(item, approvals):
    records = [approvals.get(item['id'], {})]
    if item.get('context_id'):
        records.append(approvals.get(item['context_id'], {}))
    if any(r.get('decision') == 'ERROR' for r in records):
        item['status'] = 'ERROR'
    elif any(r.get('decision') == 'PASS' and isinstance(r.get('reason'), str)
             and r['reason'].strip() for r in records):
        item['status'] = 'PASS'
    return item

def export_context_approvals(findings, approvals):
    # Migration is a proposed output, not a mutation or a fresh review.
    # Only exact historical IDs on this actual snapshot are eligible.
    migrated = dict(approvals)
    for f in findings:
        key = f.get('context_id')
        old = approvals.get(f['id'], {})
        if (key and key not in migrated and f['status'] == 'PASS'
                and old.get('decision') == 'PASS'
                and isinstance(old.get('reason'), str) and old['reason'].strip()):
            migrated[key] = {**old, 'legacy_id': f['id'], 'evidence_path': f['path']}
    return migrated


def self_test():
    assert not list(scan(r'\int_0^1 f(x)\,\mathrm dx', 'x'))
    assert list(scan(r'\int f(x)\,\mathrm dx', 'x'))
    assert list(scan(r'\oint_\gamma \omega'.replace(r'_\gamma',''), 'x'))
    assert not list(scan(r'\oint_\gamma \omega', 'x'))
    assert not list(scan('zasada włączeń i wyłączeń', 'x'))
    assert list(scan('włożenie przestrzeni Sobolewa', 'x'))
    assert list(scan('włączenie dodatkowego założenia', 'x'))
    assert not list(scan(r'\label{włączenie} % \int', 'x'))
    assert list(scan('przestrzeń projektywna', 'x'))[0]['rule'] == 'projective-context'
    assert list(scan('moduły projektywne', 'x'))
    assert list(scan('PROJEKTYWNOŚĆ', 'x'))
    assert not list(scan('przestrzeń rzutowa i moduł rzutowy', 'x'))
    assert not list(scan(r'\label{projektywna} % projektywny', 'x'))
    print('Self-tests PASS')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--root', type=Path, default=Path('.'))
    p.add_argument('--report', type=Path, default=Path('math-standards.json'))
    p.add_argument('--self-test', action='store_true')
    p.add_argument('--export-context-registry', type=Path, help='Write a proposed migrated registry; never overwrite the live registry')
    a = p.parse_args()
    if a.self_test:
        self_test()
        return
    registry = a.root / 'catalog/math_standards_reviews.json'
    approvals = json.loads(registry.read_text(encoding='utf-8')) if registry.exists() else {}
    findings = []
    for folder in ('chapters/pl', 'books/pl'):
        for file in sorted((a.root / folder).rglob('*.tex')):
            findings.extend(context_scan(file.read_text(encoding='utf-8'), file.relative_to(a.root).as_posix()))
    for item in findings:
        apply_approval(item, approvals)
    if a.export_context_registry:
        if a.export_context_registry.resolve() == registry.resolve():
            p.error('migration output must not overwrite live registry')
        migrated = export_context_approvals(findings, approvals)
        a.export_context_registry.write_text(json.dumps(migrated, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        print(f'Context migration proposed: {len(migrated)-len(approvals)} new entries')
    a.report.write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding='utf-8')
    pending = [f for f in findings if f['status'] != 'PASS']
    for f in pending:
        print(f"{f['status']} {f['path']}:{f['line']} {f['rule']} {f['id']}")
    print(f'{len(pending)} unresolved findings / {len(findings)} candidates')
    raise SystemExit(bool(pending))

if __name__ == '__main__':
    main()

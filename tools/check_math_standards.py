"""Conservative source-level gate; ambiguous cases require explicit review."""
import argparse
import hashlib
import json
import re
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
                       context=cleaned[max(0,m.start()-100):m.end()+100], status='REVIEW')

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
    a = p.parse_args()
    if a.self_test:
        self_test()
        return
    registry = a.root / 'catalog/math_standards_reviews.json'
    approvals = json.loads(registry.read_text(encoding='utf-8')) if registry.exists() else {}
    findings = []
    for folder in ('chapters/pl', 'books/pl'):
        for file in sorted((a.root / folder).rglob('*.tex')):
            findings.extend(scan(file.read_text(encoding='utf-8'), file.relative_to(a.root).as_posix()))
    for item in findings:
        approval = approvals.get(item['id'], {})
        if approval.get('decision') == 'PASS' and isinstance(approval.get('reason'), str) and approval['reason'].strip():
            item['status'] = 'PASS'
        elif approval.get('decision') == 'ERROR':
            item['status'] = 'ERROR'
    a.report.write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding='utf-8')
    pending = [f for f in findings if f['status'] != 'PASS']
    for f in pending:
        print(f"{f['status']} {f['path']}:{f['line']} {f['rule']} {f['id']}")
    print(f'{len(pending)} unresolved findings / {len(findings)} candidates')
    raise SystemExit(bool(pending))

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Limited file-type and identifier screen. Not a confidentiality clearance."""
import argparse
import json
import re
from pathlib import Path

ALLOWED = {'.py', '.md', '.json', '.txt', '.dxf'}
EXTRA = {'.gitignore'}
IGNORED = {'.git', '.venv', '__pycache__', '.pytest_cache'}
PATTERNS = {
    'email_address': r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    'local_user_path': r'(?:/mnt/data/|/home/[^/\s]+/|[A-Za-z]:\\Users\\)',
    'private_key_header': r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
    'credential_like_token': r'\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{30,}|AKIA[A-Z0-9]{16})\b',
}

def scan(root, terms=()):
    root = Path(root)
    findings = []
    counts = {'files': 0, 'dxf_files': 0}
    for p in sorted(root.rglob('*')):
        rel = p.relative_to(root)
        if any(part in IGNORED for part in rel.parts):
            continue
        if p.is_symlink():
            findings.append({'path': str(rel), 'kind': 'symlink'})
            continue
        if not p.is_file():
            continue
        counts['files'] += 1
        if p.suffix.lower() not in ALLOWED and p.name not in EXTRA:
            findings.append({'path': str(rel), 'kind': 'unexpected_file_type'})
            continue
        try:
            content = p.read_text(encoding='utf-8')
        except UnicodeError:
            findings.append({'path': str(rel), 'kind': 'non_utf8_file'})
            continue
        if p.suffix.lower() == '.dxf':
            counts['dxf_files'] += 1
            try:
                import ezdxf
                d = ezdxf.readfile(p)
                a = d.audit()
                if a.errors or a.fixes:
                    findings.append({'path': str(rel), 'kind': 'dxf_database_audit'})
                if list(d.header.custom_vars):
                    findings.append({'path': str(rel), 'kind': 'dxf_custom_metadata_requires_review'})
                for name in ('$PROJECTNAME', '$HYPERLINKBASE'):
                    if d.header.get(name):
                        findings.append({'path': str(rel), 'kind': 'dxf_header_requires_review', 'field': name})
            except Exception:
                findings.append({'path': str(rel), 'kind': 'dxf_read_failed'})
        for label, pattern in PATTERNS.items():
            # Do not flag the literal regular expressions in this scanner.
            if rel.as_posix() == 'scripts/public_release_check.py':
                continue
            for m in re.finditer(pattern, content, re.IGNORECASE):
                findings.append({'path': str(rel), 'kind': label, 'line': content.count('\n', 0, m.start())+1})
        for term in terms:
            if term.casefold() in str(rel).casefold() or term.casefold() in content.casefold():
                # Never echo confidential denylist values in public logs.
                findings.append({'path': str(rel), 'kind': 'external_identifier_match'})
    return {**counts, 'external_identifier_count': len(terms), 'status': 'REVIEW' if findings else 'NO_MATCHES', 'findings': findings,
            'limitations': 'Limited literal/regex and DXF database/selected-header checks; no guarantee of confidentiality, IP rights, statutory compliance or hidden/encoded data absence.'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    p.add_argument('--denylist', type=Path, help='Private UTF-8 file containing one literal identifier per line; store outside the distribution tree.')
    args = p.parse_args()
    terms = tuple(x.strip() for x in args.denylist.read_text().splitlines() if x.strip() and not x.lstrip().startswith('#')) if args.denylist else ()
    if args.denylist and args.denylist.resolve().is_relative_to(args.root.resolve()):
        p.error('Private denylist must be outside the release tree')
    result = scan(args.root, terms)
    print(json.dumps(result, indent=2))
    return 1 if result['findings'] else 0

if __name__ == '__main__':
    raise SystemExit(main())

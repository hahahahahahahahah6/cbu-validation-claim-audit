"""Inspect documentation and Python syntax without executing repository code."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import sys

from .phrases import CBUVALIDATION, NOCBUVALIDATION, GENERIC_NAMES, README_PROSE_BAN

MODULES = ('stdnum.ar.cbu',)
ROUTES = tuple(module + '.' + func for module in MODULES for func in ('validate', 'is_valid'))


def normalize(text):
    return ' '.join(text.lower().replace("n't", ' not').replace('-', ' ').split())


def claims(text):
    text = normalize(text)
    found = []
    for phrases in (NOCBUVALIDATION, CBUVALIDATION):
        hit = False
        for phrase in sorted(phrases, key=lambda p: (-len(p), p)):
            pattern = r'(?<!\w)' + re.escape(phrase) + r'(?!\w)'
            text, count = re.subn(pattern, lambda m: ' ' * len(m.group()), text)
            hit = hit or count > 0
        found.append(hit)
    return found[1], found[0]


def prose(text):
    output = []
    active = None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if active is None:
            if marker:
                active = marker.group(1)
                output.append('')
            else:
                output.append(line)
        elif marker and marker.group(1)[0] == active[0] and len(marker.group(1)) >= len(active) and not line[marker.end():].strip():
            active = None
    return '\n'.join(output)


def _is_int_index(sub):
    sl = sub.slice
    if isinstance(sl, ast.Constant) and isinstance(sl.value, int):
        return True
    return (isinstance(sl, ast.UnaryOp) and isinstance(sl.op, ast.USub)
            and isinstance(sl.operand, ast.Constant) and isinstance(sl.operand.value, int))


def _hand_rolled(tree):
    # A hand-rolled CBU check shows its module's signals in the same file:
    # a 22-digit shape (a {22} quantifier, or the split 8+14 group form
    # of the 8-digit bank/branch block and the 14-digit account block),
    # a mod-10 computation, and comparisons against BOTH check-digit
    # positions (integer-index subscripts such as number[7] and
    # number[-1] inside comparisons). A Luhn-only check has the shape
    # and a % 10 but compares a running total against zero, never the
    # two check positions, so it is not evidence; a regex alone, a
    # regex with only one check digit, or a regex without the 22-digit
    # shape is not evidence either. Slice subscripts (number[:7]) do
    # not count as check positions.
    shape = False
    mod10 = False
    positions = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            shape = shape or bool(re.search(r"(?:\\d|\[0-9\])\{22\}", node.value))
            shape = shape or bool(re.search(r"(?:\\d|\[0-9\])\{8\}.*(?:\\d|\[0-9\])\{14\}", node.value))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
            mod10 = mod10 or (isinstance(node.right, ast.Constant) and node.right.value == 10)
        if isinstance(node, ast.Compare):
            for sub in ast.walk(node):
                if isinstance(sub, ast.Subscript) and _is_int_index(sub):
                    positions += 1
    return shape and mod10 and positions >= 2


def evidence(source):
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return False
    imports = {}
    bases = {}
    roots = set()
    definitions = set()
    bindings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions.add(node.name)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname:
                    imports[alias.asname] = alias.name
                    if alias.name == 'stdnum.ar.cbu':
                        bases[alias.asname] = 'stdnum.ar.cbu'
                else:
                    first = alias.name.split('.')[0]
                    imports[first] = first
                    if alias.name in ('stdnum', 'stdnum.ar', 'stdnum.ar.cbu'):
                        roots.add(first)
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            for alias in node.names:
                if alias.name != '*':
                    bound = alias.asname or alias.name
                    imports[bound] = node.module + '.' + alias.name
                    if node.module == 'stdnum.ar' and alias.name == 'cbu':
                        bases[bound] = 'stdnum.ar.cbu'
                    elif node.module == 'stdnum.ar.cbu' and alias.name == 'cbu':
                        bases[bound] = 'stdnum.ar.cbu'
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.NamedExpr)):
            targets = [node.target]
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            targets = [item.optional_vars for item in node.items if item.optional_vars]
        for target in targets:
            bindings.update(n.id for n in ast.walk(target) if isinstance(n, ast.Name))
    shadows = definitions | bindings
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id not in shadows:
            route = imports.get(func.id, '')
            name = route.rsplit('.', 1)[-1]
            if name not in definitions and (route in ROUTES or ('.' in route and name in GENERIC_NAMES)):
                return True
        elif isinstance(func, ast.Attribute) and func.attr not in definitions:
            base = func.value
            parts = []
            while isinstance(base, ast.Attribute):
                parts.insert(0, base.attr)
                base = base.value
            if isinstance(base, ast.Name):
                if base.id in imports and base.id in shadows:
                    continue
                if base.id in bases and not parts:
                    route = bases[base.id]
                elif base.id in roots and parts == ['ar', 'cbu']:
                    route = 'stdnum.ar.cbu'
                else:
                    route = ''
            else:
                route = ''
            if func.attr in GENERIC_NAMES:
                return True
            if route in MODULES and func.attr in ('validate', 'is_valid'):
                return True
    return _hand_rolled(tree)


def audit(root, ignore=()):
    root = Path(root)
    if root.is_symlink() or not root.is_dir() or not os.access(root, os.R_OK | os.X_OK):
        raise OSError('invalid or unreadable directory: ' + str(root))
    positive = negative = production = testing = False
    documents, sources = [], []
    def raise_error(error):
        raise error
    def ignored(path):
        return any(path.startswith(prefix) for prefix in ignore)
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=raise_error):
        base = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (base / d).is_symlink() and not ignored((base / d).relative_to(root).as_posix()))
        for name in sorted(files):
            path = base / name
            rel = path.relative_to(root)
            if path.is_symlink() or ignored(rel.as_posix()):
                continue
            parts = rel.parts
            if (len(parts) == 1 and name == 'README.md') or (name.endswith('.md') and 'docs' in parts[:-1]):
                documents.append(rel.as_posix())
                for paragraph in re.split(r'\n\s*\n', prose(path.read_text(encoding='utf-8'))):
                    yes, no = claims(paragraph)
                    positive = positive or yes
                    negative = negative or no
            elif name.endswith('.py'):
                sources.append(rel.as_posix())
                if any(p in ('fixtures', 'docs', 'examples') for p in parts[:-1]):
                    continue
                is_test = 'tests' in parts[:-1] or name.startswith('test_') or name.endswith('_test.py')
                found = evidence(path.read_text(encoding='utf-8'))
                if is_test:
                    testing = testing or found
                else:
                    production = production or found
    findings = []
    if positive and not production:
        findings.append({'id': 'documented-cbu-validation-claim-false', 'severity': 'MEDIUM' if testing else 'HIGH', 'message': 'Evidence occurs only in tests.' if testing else 'No production evidence found.'})
    if negative and production:
        findings.append({'id': 'documented-no-cbu-validation-claim-false', 'severity': 'HIGH', 'message': 'Production evidence contradicts the negative claim.'})
    return {'findings': findings, 'production_evidence': production, 'test_evidence': testing, 'documents': documents, 'source_files': sources}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, self.prog + ': error: ' + message + '\n')


def main(argv=None):
    parser = Parser(prog='cbu-validation-claim-audit')
    parser.add_argument('--version', action='version', version='0.1.0')
    sub = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
    command = sub.add_parser('audit')
    command.add_argument('repo', nargs='?', default='.')
    command.add_argument('--json', action='store_true')
    command.add_argument('--verbose', action='store_true')
    command.add_argument('--ignore', action='append', default=[])
    command.add_argument('--fail-on', choices=('high', 'medium'), default='high')
    args = parser.parse_args(argv)
    try:
        result = audit(args.repo, args.ignore)
    except (OSError, UnicodeError) as exc:
        print('error: ' + str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for item in result['findings']:
            print(item['severity'] + ' ' + item['id'] + ': ' + item['message'])
        if not result['findings']:
            print('PASS')
        if args.verbose:
            print('Documents: ' + str(len(result['documents'])) + '; Python files: ' + str(len(result['source_files'])))
    return 2 if any(item['severity'] == 'HIGH' or args.fail_on == 'medium' for item in result['findings']) else 0

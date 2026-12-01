"""Repository packaging checks; no inference about model behavior. Python stdlib only."""
from pathlib import Path
import argparse,json,re,hashlib

# Same script ranges and weights as Books-to-Skill-Refs/bookrefs/tokens.py.
# Keep this check runnable from a standalone checkout with the standard library.
DENSE_CHARACTERS = re.compile(
    r"[\u0e00-\u0e7f\u2e80-\u2eff\u3000-\u303f\u3040-\u30ff"
    r"\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uf900-\ufaff"
    r"\uff00-\uffef\U00020000-\U0002a6df]"
)


def estimated_tokens(text):
    dense = sum(1 for _ in DENSE_CHARACTERS.finditer(text))
    return int(dense / 1.5 + (len(text) - dense) / 4.0)


def check(root):
    errors=[]; checked=0
    text=(root/'SKILL.md').read_text(); m=re.match(r'---\nname: ([a-z0-9-]+)\ndescription: .+\n---\n',text)
    if not m:errors.append('Missing/invalid skill frontmatter')
    else:
        aliases=list((root/'.agents/skills').iterdir())
        if len(aliases)!=1 or aliases[0].name!=m.group(1) or not aliases[0].is_symlink() or aliases[0].resolve()!=root.resolve(): errors.append('Discovery must be one canonical symlink matching skill name')
    refs=sorted((root/'references').glob('reference-*.md'))
    manifest = json.loads((root / 'fidelity-ledger/source-manifest.json').read_text())
    declared = [source['reference'] for source in manifest['sources']]
    present = {ref.relative_to(root).as_posix() for ref in refs}
    if (manifest['distinct_sources'] != len(declared) or len(set(declared)) != len(declared)
            or set(declared) != present):
        errors.append('Each declared source needs exactly one canonical reference')
    minimum_by_ref = {source['reference']: source.get('minimum_estimated_tokens')
                      for source in manifest['sources']}
    sizes = {}
    stages = ['翻譯初稿', '雙語校訂', '依母語標準審讀', '定稿覆核']
    expected_stages = [f'{i}. {label}' for i, label in enumerate(stages, 1)]
    if re.findall(r'^### (\d+\. .+)$', text, re.MULTILINE) != expected_stages:
        errors.append('The four editorial stages must appear in order')
    sections = ['Mental Model (read first)', 'Frameworks & Structure', 'Worked Example',
                'Decision Rules & Judgment', 'Key Takeaways']
    for ref in refs:
        body = ref.read_text()
        name = ref.relative_to(root).as_posix()
        minimum = minimum_by_ref.get(name)
        actual = estimated_tokens(body)
        if type(minimum) is not int or minimum <= 0:
            errors.append(f'{name}: missing a positive length allocation')
        elif actual < minimum:
            errors.append(f'{name}: {actual} estimated tokens, below the minimum of {minimum}')
        sizes[name] = {'minimum': minimum, 'actual': actual}
        if re.findall(r'^## (.+)$', body, re.MULTILINE) != sections:
            errors.append(f'{ref.name}: missing, repeated or out-of-order study sections')
        if not re.search(r'^\*\*Source\*\*: \S', body, re.MULTILINE):
            errors.append(f'{ref.name}: missing source attribution')
        if f'({name})' not in text:
            errors.append(f'Unrouted reference: {ref.name}')
    for md in [root/'SKILL.md',root/'README.md',root/'AGENTS.md',root/'NOTICE.md',root/'CHANGELOG.md',*refs,*sorted((root/'fidelity-ledger').glob('*.md'))]:
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',md.read_text()):
            if target.startswith(('https:','http:','mailto:','#')):continue
            file=target.split('#')[0]
            if file and not (md.parent/file).exists():errors.append(f'{md.relative_to(root)}: missing {file}')
            checked+=1
    forbidden=[]
    for folder in [root,root/'references',root/'fidelity-ledger']:
        for p in folder.iterdir():
            if p.is_file() and p.suffix.lower() in {'.pdf','.epub','.docx','.zip'}:forbidden.append(str(p.relative_to(root)))
    if forbidden:errors.append(f'Raw/packaged material in deliverable: {forbidden}')
    runtime=[root/'SKILL.md',*refs]
    return {'status':'pass' if not errors else 'fail','errors':errors,'relative_links_checked':checked,'canonical_references':len(refs),'estimated_reference_tokens': sizes, 'runtime_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in runtime},'scope':'Reference lengths and structure, links, discovery and raw-material exclusion; not translation quality.'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('root',nargs='?',default=str(Path(__file__).resolve().parents[1]));ap.add_argument('--out');a=ap.parse_args();r=check(Path(a.root));s=json.dumps(r,ensure_ascii=False,indent=2)
    if a.out:Path(a.out).write_text(s+'\n')
    print(s);raise SystemExit(bool(r['errors']))

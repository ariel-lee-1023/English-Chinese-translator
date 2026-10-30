"""Repository packaging checks; no inference about model behavior. Python stdlib only."""
from pathlib import Path
import argparse,json,re,hashlib

def check(root):
    errors=[]; checked=0
    text=(root/'SKILL.md').read_text(); m=re.match(r'---\nname: ([a-z0-9-]+)\ndescription: .+\n---\n',text)
    if not m:errors.append('Missing/invalid skill frontmatter')
    else:
        aliases=list((root/'.agents/skills').iterdir())
        if len(aliases)!=1 or aliases[0].name!=m.group(1) or not aliases[0].is_symlink() or aliases[0].resolve()!=root.resolve(): errors.append('Discovery must be one canonical symlink matching skill name')
    refs=sorted((root/'references').glob('reference-*.md'))
    if len(refs)!=4:errors.append('Expected four canonical source references')
    for ref in refs:
        if f'(references/{ref.name})' not in text:errors.append(f'Unrouted reference: {ref.name}')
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
    return {'status':'pass' if not errors else 'fail','errors':errors,'relative_links_checked':checked,'canonical_references':len(refs),'runtime_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in runtime},'scope':'Packaging, links, discovery and raw-material exclusion only; not translation quality.'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('root',nargs='?',default=str(Path(__file__).resolve().parents[1]));ap.add_argument('--out');a=ap.parse_args();r=check(Path(a.root));s=json.dumps(r,ensure_ascii=False,indent=2)
    if a.out:Path(a.out).write_text(s+'\n')
    print(s);raise SystemExit(bool(r['errors']))

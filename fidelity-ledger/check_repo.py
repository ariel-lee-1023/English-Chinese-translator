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

HAN_CHARACTERS = re.compile(
    r"[\u3007\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\U00020000-\U0002fa1f\U00030000-\U0003347f]"
)

TRANSLITERATION_EXAMPLES = (
    "(e.g., *Zionism* as `錫安主義`/`锡安主义` and "
    "*bourgeois* or *bourgeoisie* as `布爾喬亞`/`布尔乔亚`)"
)


PRESIDENT_TITLE = 'The head of our publishing house is the **President** in English, **社長** in Traditional Chinese and **社长** in Simplified Chinese.'
CONNECTIVE_EXAMPLE = '`要麼……要麼……` (Simplified `要么……要么……`) in place of `要嘛……要嘛……`'
PARTICLE_EXAMPLES = 'Compare `有必要嗎？` with `有必要嘛？` and `不需要嗎？` with `不需要嘛。`'


def first_unexpected_han(filename, content):
    allow_examples = filename == 'SKILL.md'
    allow_title = filename == 'SKILL.md'
    allow_connective = filename == 'SKILL.md'
    allow_particles = filename == 'SKILL.md'
    for number, line in enumerate(content.splitlines(), 1):
        if allow_title and line.startswith(PRESIDENT_TITLE):
            line = line[len(PRESIDENT_TITLE):]
            allow_title = False
        if allow_examples and line.startswith('**Transliteration and accuracy.** '):
            line = line.replace(TRANSLITERATION_EXAMPLES, '', 1)
            allow_examples = False
        if allow_connective and line.startswith('**Connectives in Chinese translations.** '):
            line = line.replace(CONNECTIVE_EXAMPLE, '', 1)
            allow_connective = False
        if allow_particles and line.startswith('- Preserve sentence-final particles in everyday Taiwan writing. '):
            line = line.replace(PARTICLE_EXAMPLES, '', 1)
            allow_particles = False
        if HAN_CHARACTERS.search(line):
            return number
    return None


def estimated_tokens(text):
    dense = sum(1 for _ in DENSE_CHARACTERS.finditer(text))
    return int(dense / 1.5 + (len(text) - dense) / 4.0)


def prose_body(text):
    return '\n'.join(line.strip() for line in text.splitlines()
                     if line.strip() and not line.lstrip().startswith(('#', '**Source**', '**Format**')))


def has_expected_script(text, language):
    # A coarse regression check for this English/Chinese library. Bilingual examples are expected.
    han = len(re.findall(r'[\u3400-\u4dbf\u4e00-\u9fff]', text))
    words = len(re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?", text))
    return (language == 'en' and words > han) or (language in {'zh-Hant-TW', 'zh-Hans-CN'} and han > words)


def section_key(title):
    match = re.search(r'<!--\s*([^<>]+?)\s*-->$', title)
    return match.group(1) if match else title


def check(root):
    errors=[]; checked=0
    text=(root/'SKILL.md').read_text(); m=re.match(r'---\nname: ([a-z0-9-]+)\ndescription: .+\n---\n',text)
    for filename, content in [('SKILL.md', text), ('README.md', (root/'README.md').read_text())]:
        line = first_unexpected_han(filename, content)
        if line is not None:
            errors.append(f'{filename}: unexpected Han character at line {line}')
    if not m:errors.append('Missing/invalid skill frontmatter')
    else:
        aliases=list((root/'.agents/skills').iterdir())
        if len(aliases)!=1 or aliases[0].name!=m.group(1) or not aliases[0].is_symlink() or aliases[0].resolve()!=root.resolve(): errors.append('Discovery must be one canonical symlink matching skill name')
    refs=sorted((root/'references').glob('reference-*.md'))
    manifest = json.loads((root / 'fidelity-ledger/source-manifest.json').read_text())
    if not has_expected_script(text, manifest['skill_language']['language']):
        errors.append('SKILL.md: prose does not match its declared writing language')
    sources = {source['reference']: source for source in manifest['sources']}
    declared = [source['reference'] for source in manifest['sources']]
    present = {ref.relative_to(root).as_posix() for ref in refs}
    if (manifest['distinct_sources'] != len(declared) or len(set(declared)) != len(declared)
            or set(declared) != present):
        errors.append('Each declared source needs exactly one canonical reference')
    sizes = {}
    stages = [
        'Draft the translation',
        'Check the draft against the source',
        'Edit the translation on its own',
        'Verify the final translation',
    ]
    expected_stages = [f'{i}. {label}' for i, label in enumerate(stages, 1)]
    if re.findall(r'^### (\d+\. .+)$', text, re.MULTILINE) != expected_stages:
        errors.append('The four editorial stages must appear in order')
    stage_text = dict(re.findall(
        r'^### ([1-4])\. [^\n]+\n(.*?)(?=^#{1,3} |\Z)', text, re.MULTILINE | re.DOTALL
    ))
    # Check the route table's assignments, not whether a model followed the brief.
    editorial_guides = [
        ('3', 'English → Chinese', 'reference-zhu-yikang-voice.md', r'^Default\b', r'\bTaiwan(?:ese)?\b'),
        ('3', 'English → Chinese', 'reference-he-zhaowu-voice.md',
         r'^(?:explicit(?:ly)?\b|conditional\b.*\bexplicit(?:ly)?\b)', r'\bmainland\b'),
        ('4', 'English → Chinese', 'reference-yu-chinese.md', r'^Default\b', ''),
        ('3', 'Chinese → English', 'reference-williams-bizup-style.md', r'^Default\b', ''),
        ('4', 'Chinese → English', 'reference-orwell-english.md', r'^Default\b', ''),
    ]
    router = text.partition('## Loading depth')[2]
    route_rows = [line.split('|')[1:-1] for line in router.splitlines()
                  if re.match(r'^\| [1-4] · ', line)]
    for stage, expected_direction, filename, trigger, locale in editorial_guides:
        link = f'(references/{filename})'
        if [number for number, body in stage_text.items() if link in body] != [stage]:
            errors.append(f'{filename} must be assigned to stage {stage} in the workflow')
        routes = [(row[0].strip()[0], row[1].strip(), row[2].strip(), row[3].strip())
                  for row in route_rows if len(row) == 4 and link in row[3]]
        if len(routes) != 1:
            errors.append(f'{filename} must have exactly one loading-table assignment')
            continue
        number, direction, when, decision = routes[0]
        if ((number, direction) != (stage, expected_direction)
                or not re.search(trigger, when, re.I) or not re.search(locale, when, re.I)):
            errors.append(f'{filename}: incorrect stage, direction or loading condition in the loading table')
        if locale and not all(re.search(pattern, decision, re.I)
                              for pattern in (locale, r'\bnames\b', r'\bterms\b')):
            errors.append(f'{filename}: stage 3 decision must specify regional names and terms')
        if expected_direction == 'Chinese → English':
            target_locale = r'\b(?:target|selected|requested|chosen|active)\s+(?:English\s+)?(?:locale|variety)\b'
            if stage == '3' and not all(re.search(pattern, decision, re.I) for pattern in
                                        (target_locale, r'\bspelling\b', r'\bnames\b', r'\bterms\b')):
                errors.append(f'{filename}: stage 3 must check spelling, names and terms for the target English locale')
            if stage == '4' and not re.search(
                    r'\b(?:retain|keep|preserve|maintain)\s+(?:the\s+)?' + target_locale, decision, re.I):
                errors.append(f'{filename}: stage 4 must preserve the selected English locale')
    sections = ['Mental Model (read first)', 'Frameworks & Structure', 'Worked Example',
                'Decision Rules & Judgment', 'Key Takeaways']
    for ref in refs:
        body = ref.read_text()
        name = ref.relative_to(root).as_posix()
        source = sources.get(name, {})
        minimum = source.get('minimum_estimated_tokens')
        maximum = source.get('maximum_estimated_tokens')
        prose = prose_body(body)
        prose_tokens = estimated_tokens(prose)
        if not has_expected_script(prose, source.get('reference_language')):
            errors.append(f'{name}: prose does not match its declared writing language')
        actual = estimated_tokens(body)
        if type(minimum) is not int or minimum <= 0:
            errors.append(f'{name}: missing a positive length allocation')
        elif actual < minimum:
            errors.append(f'{name}: {actual} estimated tokens, below the minimum of {minimum}')
        elif prose_tokens < minimum:
            errors.append(f'{name}: prose alone has {prose_tokens} estimated tokens, below {minimum}')
        sizes[name] = {'minimum': minimum, 'actual': actual, 'prose': prose_tokens}
        if maximum is not None or ref.name == 'reference-he-zhaowu-voice.md':
            if type(maximum) is not int or type(minimum) is not int or maximum < minimum:
                errors.append(f'{name}: missing or invalid maximum length allocation')
            elif actual > maximum:
                errors.append(f'{name}: {actual} estimated tokens, above the maximum of {maximum}')
            sizes[name]['maximum'] = maximum
        if [section_key(title) for title in re.findall(r'^## (.+)$', body, re.MULTILINE)] != sections:
            errors.append(f'{ref.name}: missing, repeated or out-of-order study sections')
        if not re.search(r'^\*\*Source\*\*: \S', body, re.MULTILINE):
            errors.append(f'{ref.name}: missing source attribution')
        if not any(len(row) == 4 and row[1].strip() and row[2].strip()
                   and f'({name})' in row[3] for row in route_rows):
            errors.append(f'{ref.name} needs a route with a stage, direction and scenario')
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
    return {'status':'pass' if not errors else 'fail','errors':errors,'relative_links_checked':checked,'canonical_references':len(refs),'estimated_reference_tokens': sizes, 'runtime_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in runtime},'scope':'Whole-file and prose lengths, predominant script, Han-character checks in README and SKILL with a limited SKILL glossary exception, stage and locale routing, section order, links, discovery, and raw-material exclusion.'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('root',nargs='?',default=str(Path(__file__).resolve().parents[1]));ap.add_argument('--out');a=ap.parse_args();r=check(Path(a.root));s=json.dumps(r,ensure_ascii=False,indent=2)
    if a.out:Path(a.out).write_text(s+'\n')
    print(s);raise SystemExit(bool(r['errors']))

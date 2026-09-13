"""Structural validation only; no claim of live host behavior."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
required = ('SKILL.md', 'README.md', 'REFERENCE.md', 'agents/openai.yaml', 'tests/acceptance.md')
for name in required:
    assert (ROOT / name).is_file(), name
skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
assert skill.startswith('---\nname: project-knowledge-memory\n')
assert skill.split('---', 2)[1].count('description:') == 1
for marker in ('Project', 'Global', 'INDEX.md', 'project-only', 'authorization', 'superseded'):
    assert marker in skill, marker
links = 0
for name in required:
    text = (ROOT / name).read_text(encoding='utf-8')
    assert '/hpc2hdd/' not in text, 'Machine-specific path leaked into portable docs'
    prose = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    for target in re.findall(r'\]\(([^)]+)\)', prose):
        if '://' in target or target.startswith('#'):
            continue
        assert (ROOT / name).parent.joinpath(target.split('#', 1)[0]).is_file(), (name, target)
        links += 1
print(f'PASS: {len(required)} required files; {links} local links; portable core contract markers')

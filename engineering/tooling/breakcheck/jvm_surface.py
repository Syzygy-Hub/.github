#!/usr/bin/env python3
"""Compare the public/protected surface of two sets of JVM classes (dumped with javap).
usage: jvm_surface.py OLD_CLASSES_DIR NEW_CLASSES_DIR"""
import os, re, subprocess, sys

def surface(root):
    names = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith('.class') and not re.search(r'\$\d|\$\$|module-info', f):
                names.append(os.path.join(d, f))
    out = {}
    for i in range(0, len(names), 200):
        text = subprocess.run(['javap', '-protected', *names[i:i+200]], capture_output=True, text=True, check=True).stdout
        for block in re.split(r'^Compiled from .*$\n', text, flags=re.M):
            lines = [l.strip() for l in block.strip().split('\n') if l.strip()]
            for j, line in enumerate(lines):
                if not line.endswith('{'):
                    continue
                decl = line[:-1].strip()
                if not decl.startswith(('public', 'protected')):
                    continue
                head = decl
                while '<' in head:
                    head = re.sub(r'<[^<>]*>', '', head)
                m = re.search(r'\b(class|interface|enum)\s+(\S+)', head)
                body = []
                for member in lines[j+1:]:
                    if member == '}':
                        break
                    if not re.search(r'\$|\bstatic \{\}', member.split('(')[0]):
                        body.append(member)
                out[m.group(2)] = (head, m.group(1), set(body))
    return out

def supertypes(head):
    return {t for part in re.findall(r'(?:extends|implements)\s+([\w.$, ]+?)(?=\s+implements|$)', head) for t in re.findall(r'[\w.$]+', part)}

old, new = surface(sys.argv[1]), surface(sys.argv[2])
if not old:
    sys.exit('nothing to compare, refusing to pass')
bad = []
for name, (head, kind, members) in sorted(old.items()):
    if name not in new:
        bad.append(f'removed type {name}')
        continue
    nhead, nkind, nmembers = new[name]
    if nkind != kind:
        bad.append(f'{name}: was {kind}, now {nkind}')
    for word in ('final', 'abstract'):
        if word in nhead.split() and word not in head.split():
            bad.append(f'{name}: now {word}')
    for s in sorted(supertypes(head) - supertypes(nhead)):
        bad.append(f'{name}: no longer extends or implements {s}')
    bad += [f'{name}: removed or changed: {m}' for m in sorted(members - nmembers)]
    is_enum = 'java.lang.Enum' in head
    for m in sorted(nmembers - members):
        if ' abstract ' in f' {m} ':
            bad.append(f'{name}: new abstract member (existing implementers break): {m}')
        elif is_enum and re.match(r'public static final ' + re.escape(name) + r' \w+;', m):
            bad.append(f'{name}: new enum case (existing `when` breaks): {m}')
for line in bad:
    print(line)
print(f'{len(old)} types compared, {len(bad)} breaking')
sys.exit(1 if bad else 0)

"""Compiles phrases.txt into the PHR block in game.js.

Format (see the header of phrases.txt):
  [section]                 every name below gets the prefix "section."
  name = a | b | c          variants, picked at random
  name [big] = a | b        line tag: every variant on this line needs tag "big"
  name = a [big] | b [!big] variant tag (needs / must not have); several: [big,young]
  {slot}                    another slot (section first, then global)
  {PLAYER}                  UPPERCASE = filled in by the game
  # comment                 ignored; an empty variant is allowed (e.g. "a |  | b")
"""
import re, json, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/lm/phrases.txt'
GAME = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/lm/game.js'

def tags(s):
    need, nope = [], []
    for t in s.split(','):
        t = t.strip()
        if not t: continue
        (nope if t.startswith('!') else need).append(t.lstrip('!'))
    return need, nope

def parse(text):
    out, sec, errs = {}, '', []
    for ln, raw in enumerate(text.split('\n'), 1):
        line = raw.strip()
        if not line or line.startswith('#'): continue
        m = re.fullmatch(r'\[([a-z0-9_.]+)\]', line)
        if m: sec = m.group(1); continue
        m = re.fullmatch(r'([a-z0-9_.]+)\s*(?:\[([^\]]*)\])?\s*=\s*(.*)', line)
        if not m: errs.append(f'line {ln}: cannot read "{line[:60]}"'); continue
        name, ltags, body = m.group(1), m.group(2) or '', m.group(3)
        key = f'{sec}.{name}' if sec else name
        ln_need, ln_nope = tags(ltags)
        for v in body.split('|'):
            v = v.strip()
            vm = re.search(r'\s*\[([!a-z0-9_,\s]+)\]\s*$', v)
            need, nope = list(ln_need), list(ln_nope)
            if vm:
                a, b = tags(vm.group(1)); need += a; nope += b; v = v[:vm.start()].rstrip()
            e = {'t': v}
            if need: e['c'] = need
            if nope: e['n'] = nope
            out.setdefault(key, []).append(e)
    # every {slot} must exist (UPPERCASE ones are filled in by the game)
    for k, vs in out.items():
        sec = k.rsplit('.', 1)[0] if '.' in k else ''
        for v in vs:
            for s in re.findall(r'\{([a-z0-9_.]+)\}', v['t']):
                if not (f'{sec}.{s}' in out or s in out):
                    errs.append(f'{k}: unknown slot {{{s}}}')
    return out, errs

if __name__ == '__main__':
    data, errs = parse(open(SRC, encoding='utf-8').read())
    if errs:
        print('phrases.txt has problems:\n  ' + '\n  '.join(errs)); sys.exit(1)
    g = open(GAME, encoding='utf-8').read()
    block = '// <PHR> generated from phrases.txt by hist/phrases.py, do not edit here\nconst PHR=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n// </PHR>'
    g2, n = re.subn(r'// <PHR>.*?// </PHR>', lambda m: block, g, flags=re.S)
    if n != 1: print('PHR markers not found in game.js'); sys.exit(1)
    open(GAME, 'w', encoding='utf-8').write(g2)
    print(f'phrases: {len(data)} slots, {sum(len(v) for v in data.values())} variants')

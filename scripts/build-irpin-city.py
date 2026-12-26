#!/usr/bin/env python3
"""Irpin for the /irpin/ page: real outlines, streets, river, rails, shelters and the train timetable.
Source: the app's repository (tools/city3d/city.json = OpenStreetMap, ODbL; Resources/Data; TrainTimetable.swift).
  python3 scripts/build-irpin-city.py ~/dev/irpin-look   ->  irpin/city/city.json, irpin/city/trains.json
Units: half metres from the town centre (50.5195, 30.2470), x east, y north; every line is delta-coded."""
import json, math, re, sys
from pathlib import Path
APP = Path(sys.argv[1]).expanduser(); OUT = Path(__file__).resolve().parent.parent / 'irpin/city'
D = json.loads(next(p for p in (APP / 'tools/city3d/city.json', APP.parent / 'irpin/tools/city3d/city.json') if p.exists()).read_text()); RES = APP / 'Irpin/Resources/Data'
KX, KY = 111320 * math.cos(math.radians(50.5195)), 110540.0
geo = lambda la, lo: ((lo - 30.2470) * KX, (la - 50.5195) * KY)
BOX = (-4700, -4600, 4300, 5000)
inside = lambda p: BOX[0] < p[0] < BOX[2] and BOX[1] < p[1] < BOX[3]

def thin(p, e):
    """Douglas-Peucker"""
    if len(p) < 3: return p
    keep = {0, len(p) - 1}; st = [(0, len(p) - 1)]
    while st:
        a, b = st.pop(); (x0, y0), (x1, y1) = p[a], p[b]; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); m, k = 0, 0
        for i in range(a + 1, b):
            d = abs((p[i][0] - x0) * dy - (p[i][1] - y0) * dx) / L if L > 1e-6 else math.hypot(p[i][0] - x0, p[i][1] - y0)
            if d > m: m, k = d, i
        if m > e: keep.add(k); st += [(a, k), (k, b)]
    return [p[i] for i in sorted(keep)]
def ring(p, e):
    p = p[:-1] if p[0] == p[-1] else p
    if len(p) < 3: return []
    k = max(range(len(p)), key=lambda i: math.hypot(p[i][0] - p[0][0], p[i][1] - p[0][1]))
    return thin(p[:k + 1], e)[:-1] + thin(p[k:] + p[:1], e)[:-1]
def code(p):
    out, x, y = [], 0, 0
    for a, b in p:
        u, v = round(a * 2), round(b * 2); out += [u - x, v - y]; x, y = u, v
    return out
area = lambda r: abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2

B, seen = [], set()
for b in D['buildings']:
    r = ring(b['p'][0], .45)
    if len(r) < 3 or not inside(r[0]): continue
    c = (round(sum(p[0] for p in r) / len(r)), round(sum(p[1] for p in r) / len(r)))
    if c in seen or area(r) < 22: continue
    seen.add(c); B.append([round(b['h']), code(r)])
CL = {'trunk': 0, 'primary': 0, 'secondary': 1, 'tertiary': 2, 'minor': 3, 'service': 4, 'track': 5, 'path': 5}
R = []
for r in D['roads']:
    p = thin(r['p'], .8)
    if r['c'] in CL and any(map(inside, p)) and (CL[r['c']] < 5 or len(p) > 2): R.append([CL[r['c']], code(p)])
rail = [code(thin(r['p'], .4)) for r in D['rail'] if not r.get('v') and len(r['p']) > 2]
riv = [[1 if r['c'] == 'river' else 0, code(thin(r['p'], .8))] for r in D['rivers'] if any(map(inside, r['p']))]
wat = [code(ring(q[0], 1)) for q in D['water'] if any(map(inside, q[0]))]
wood = [code(ring(q[0], 3)) for q in D['wood']]

LAT = dict(zip('абвгґдежзиійклмнопрстуфхцчшщью', ['a','b','v','h','g','d','e','zh','z','y','i','i','k','l','m','n','o','p','r','s','t','u','f','kh','ts','ch','sh','shch','','iu'])); LAT.update({'я': 'ia', 'є': 'ie', 'ї': 'i', "'": '', '’': ''})
FIRST = {'я': 'ya', 'є': 'ye', 'ї': 'yi', 'ю': 'yu', 'й': 'y'}
def latin(s):
    def w(m):
        t = m.group(0); o = ''.join((FIRST if i == 0 else {}).get(c.lower(), LAT.get(c.lower(), c)) for i, c in enumerate(t)); o = o.replace('zgh', 'zgh'); return o[:1].upper() + o[1:] if t[0].isupper() else o
    return re.sub(r"[а-яіїєґА-ЯІЇЄҐ'’]+", w, s)
def en(a):
    m = re.match(r'вул\. (.+?), (.+)$', a)
    return f'{latin(m[2]).upper()} {latin(m[1])} St' if m else latin(a)
sh = []
for s in json.loads((RES / 'shelters.json').read_text()):
    x, y = geo(s['lat'], s['lon'])
    if inside((x, y)): sh.append([round(x), round(y), s['address'], en(s['address'])])
walk = {r['id']: r for r in json.loads((RES / 'walks.json').read_text())['routes']}
route = lambda i: code(thin([geo(*p[:2]) for p in walk[i]['line']], 1.2))
(OUT / 'city.json').write_text(json.dumps({'b': B, 'r': R, 'rail': rail, 'riv': riv, 'wat': wat, 'wood': wood, 'sh': sh, 'walk': route('w-embankment'), 'loop': route('b-grand-loop')}, ensure_ascii=False, separators=(',', ':')))

# trains: number, minutes after midnight, 1 = to Kyiv, days, last station (uk, en), minutes to Sviatoshyn or from it
DAYS = {'everyday': '1111111', 'weekdays': '1111100', 'weekend': '0000011', 'notSunday': '1111110', 'notSaturday': '1111101', 'sunday': '0000001', 'saturday': '0000010'}
src = (APP / 'Irpin/Content/TrainTimetable.swift').read_text(); T = []
for n, h, m, way, days, line in re.findall(r'\.init\("([^"]+)", "(\d+):(\d+)", \.(\w+), \.(\w+),\s*"([^"]+)"', src):
    st = [x.split('=') for x in line.split('|')]; T.append([n, int(h) * 60 + int(m), int(way == 'toKyiv'), DAYS[days], st[-1][0], latin(st[-1][0]), int(st[-1][1])])
(OUT / 'trains.json').write_text(json.dumps({'since': re.search(r'trainsSince = "([^"]+)"', src)[1], 't': sorted(T, key=lambda t: t[1])}, ensure_ascii=False, separators=(',', ':')))
print(len(B), 'buildings', len(R), 'roads', len(sh), 'shelters', len(T), 'trains')

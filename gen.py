import math

# ---------------------------------------------------------------- BANNER
W, H = 1200, 320
CYCLE = 12.0
FS = 22
CW = FS * 0.6
X0 = 72
phrases = ["BUET CSE Undergraduate", "Aspiring Research Engineer", "Algorithms / ML / Systems"]
Y = 222

def timeline():
    """global events [(t, phrase_idx, width)] over a 12s cycle, 4s slots"""
    ev = [(0.0, -1, 0)]
    for s, p in enumerate(phrases):
        n = len(p)
        t0 = s * 4.0
        for k in range(1, n + 1):                    # type
            ev.append((t0 + 0.15 + 1.25 * k / n, s, k))
        for k in range(n - 1, -1, -1):               # erase
            ev.append((t0 + 3.25 + 0.55 * (n - k) / n, s, k))
    return ev

ev = timeline()
def smil(attr_vals, times):
    times = [min(max(t / CYCLE, 0), 1) for t in times]
    times[0] = 0.0
    vs = ";".join(str(round(v, 2)) for v in attr_vals)
    ks = ";".join(f"{t:.4f}" for t in times)
    return vs, ks

# clip widths per phrase
clip_defs, texts = [], []
for s, p in enumerate(phrases):
    times, vals = [0.0], [0]
    for (t, ps, k) in ev[1:]:
        if ps == s:
            times.append(t); vals.append(k * CW)
    # ensure ends at 0 then stays 0
    vs, ks = smil(vals, times)
    clip_defs.append(
        f'<clipPath id="c{s}"><rect x="{X0}" y="{Y-30}" height="42" width="{(len(p)*CW) if s==0 else 0}">'
        f'<animate attributeName="width" dur="{CYCLE}s" repeatCount="indefinite" calcMode="discrete" values="{vs}" keyTimes="{ks}"/></rect></clipPath>')
    texts.append(f'<text x="{X0}" y="{Y}" class="mono sub" clip-path="url(#c{s})">{p}</text>')

# cursor x over the whole timeline
cx_t, cx_v = [], []
for (t, ps, k) in ev:
    cx_t.append(t)
    cx_v.append(X0 + (k * CW if ps >= 0 else 0) + 3)
vs, ks = smil(cx_v, cx_t)

# BST + in-order traversal highlight
nodes = {50:(980,78), 30:(870,150), 70:(1090,150), 20:(815,222), 40:(925,222), 60:(1035,222), 80:(1145,222)}
edges = [(50,30),(50,70),(30,20),(30,40),(70,60),(70,80)]
order = [20,30,40,50,60,70,80]
TR = 14.0
edge_svg = "".join(
    f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" class="edge"/>' for a, b in edges)
node_svg = ""
for v, (x, y) in nodes.items():
    i = order.index(v)
    k0, k1 = i / 7, (i + 1) / 7
    # fill opacity of highlight circle: on during its slot
    kt = [0, k0, k0 + 0.0001, k1, k1 + 0.0001, 1] if i not in (0,) else [0, 0.0001, k1, k1 + 0.0001, 1]
    if i == 0:
        vals = "1;1;0;0;0"; kts = f"0;0.0001;{k1:.4f};{k1+0.0001:.4f};1"
        vals = "1;1;0;0"; kts = f"0;{k1:.4f};{k1+0.0001:.4f};1"
    else:
        vals = "0;0;1;1;0;0"
        kts = ";".join(f"{t:.4f}" for t in [0, k0, k0 + 0.0001, k1, k1 + 0.0001, 1])
        vals = "0;0;1;1;0;0"
        if i == 6:
            kts = f"0;{k0:.4f};{k0+0.0001:.4f};1"; vals = "0;0;1;1"
            kts = f"0;{k0:.4f};{k0+0.0001:.4f};0.9999;1"; vals = "0;0;1;1;0"
        else:
            kts = f"0;{k0:.4f};{k0+0.0001:.4f};{k1:.4f};{k1+0.0001:.4f};1"
            vals = "0;0;1;1;0;0"
    node_svg += (f'<g><circle cx="{x}" cy="{y}" r="{TR}" class="node"/>'
                 f'<circle cx="{x}" cy="{y}" r="{TR}" fill="url(#hl)" opacity="0">'
                 f'<animate attributeName="opacity" dur="14s" repeatCount="indefinite" calcMode="discrete" values="{vals}" keyTimes="{kts}"/></circle>'
                 f'<text x="{x}" y="{y+4}" text-anchor="middle" class="mono nl">{v}</text></g>')

grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 60)) + \
       "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 60))

banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Turjo Sarker Prince</title>
<desc id="d">BUET CSE undergraduate and aspiring research engineer. Animated banner with a binary search tree traversal.</desc>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#10141f"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6edf3"/><stop offset="0.6" stop-color="#a5d6ff"/><stop offset="1" stop-color="#b6a6ff"/></linearGradient>
<radialGradient id="hl"><stop offset="0" stop-color="#79c0ff"/><stop offset="1" stop-color="#6e7bff"/></radialGradient>
<radialGradient id="glowA"><stop offset="0" stop-color="#388bfd" stop-opacity=".28"/><stop offset="1" stop-color="#388bfd" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB"><stop offset="0" stop-color="#8b6dff" stop-opacity=".24"/><stop offset="1" stop-color="#8b6dff" stop-opacity="0"/></radialGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#388bfd" stop-opacity="0"/><stop offset=".5" stop-color="#79c0ff"/><stop offset="1" stop-color="#8b6dff" stop-opacity="0"/></linearGradient>
{"".join(clip_defs)}
<style>
.mono{{font-family:'JetBrains Mono','SF Mono','Cascadia Code',Consolas,'DejaVu Sans Mono',monospace}}
.sans{{font-family:'Inter','Segoe UI',Helvetica,Arial,sans-serif}}
.prompt{{font-size:15px;fill:#6e7681}}
.prompt tspan{{fill:#58a6ff}}
.title{{font-size:58px;font-weight:700;fill:url(#name);letter-spacing:-1px;animation:rise 1.2s .2s ease-out backwards}}
.sub{{font-size:{FS}px;fill:#79c0ff}}
.tag{{font-size:14px;fill:#8b949e;animation:rise 1.2s .9s ease-out backwards}}
.edge{{stroke:#30363d;stroke-width:1.6;stroke-dasharray:140;animation:draw 1.6s .4s ease-out backwards}}
.node{{fill:#161b22;stroke:#3d4655;stroke-width:1.4}}
.nl{{font-size:12px;fill:#c9d1d9}}
.grid line{{stroke:#ffffff;stroke-opacity:.035;stroke-width:1}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@keyframes draw{{from{{stroke-dashoffset:140}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;stroke-dashoffset:0!important}}}}
</style>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g class="grid">{grid}</g>
<circle cx="180" cy="80" r="260" fill="url(#glowA)"><animate attributeName="cx" values="180;420;180" dur="16s" repeatCount="indefinite"/><animate attributeName="cy" values="80;200;80" dur="16s" repeatCount="indefinite"/></circle>
<circle cx="1000" cy="260" r="240" fill="url(#glowB)"><animate attributeName="cx" values="1000;760;1000" dur="19s" repeatCount="indefinite"/><animate attributeName="cy" values="260;120;260" dur="19s" repeatCount="indefinite"/></circle>
<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#21262d" stroke-width="2"/>
<g>{edge_svg}{node_svg}</g>
<text x="{X0}" y="82" class="mono prompt"><tspan>~</tspan>/turjo4620 <tspan>$</tspan> whoami</text>
<text x="{X0}" y="160" class="sans title">Turjo Sarker Prince</text>
{"".join(texts)}
<rect x="{X0+len(phrases[0])*CW+3}" y="{Y-20}" width="2.5" height="26" fill="#79c0ff"><animate attributeName="x" dur="{CYCLE}s" repeatCount="indefinite" calcMode="discrete" values="{vs}" keyTimes="{ks}"/><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite" calcMode="discrete"/></rect>
<text x="{X0}" y="272" class="mono tag">Bangladesh University of Engineering and Technology  /  Computer Science and Engineering</text>
<rect x="0" y="{H-3}" width="{W}" height="3" fill="url(#bar)"/>
</svg>'''
open("assets/banner.svg", "w").write(banner)

# ---------------------------------------------------------------- DIVIDER
div = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 14" width="1200" height="14" role="presentation" aria-hidden="true">
<defs>
<linearGradient id="l" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#30363d" stop-opacity="0"/><stop offset=".5" stop-color="#30363d"/><stop offset="1" stop-color="#30363d" stop-opacity="0"/></linearGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#58a6ff" stop-opacity="0"/><stop offset=".5" stop-color="#79c0ff"/><stop offset="1" stop-color="#8b6dff" stop-opacity="0"/></linearGradient>
</defs>
<rect x="0" y="6" width="1200" height="1.5" fill="url(#l)"/>
<rect x="-300" y="5.5" width="300" height="2.5" fill="url(#g)"><animate attributeName="x" from="-300" to="1200" dur="5s" repeatCount="indefinite"/></rect>
<rect x="594" y="3" width="12" height="8" rx="2" fill="#0d1117" stroke="#3d4655"/>
</svg>'''
open("assets/divider.svg", "w").write(div)

# ---------------------------------------------------------------- SORT MOTIF (illustrative)
vals = [5, 2, 7, 3, 8, 1, 6, 4]
n = len(vals)
state = list(range(n))        # state[pos] = bar id
snaps = [state[:]]
arr = vals[:]
for i in range(n):
    for j in range(n - 1 - i):
        if arr[state[j]] > arr[state[j + 1]]:
            state[j], state[j + 1] = state[j + 1], state[j]
            snaps.append(state[:])
steps = len(snaps)
hold = 4
total = steps + hold
BW, GAP, SW, SH, BASE = 38, 12, 8 * 50 + 24, 200, 176
def xpos(pos): return 12 + pos * (BW + GAP)
bars = ""
for bar in range(n):
    xs = []
    for s in snaps:
        xs.append(xpos(s.index(bar)))
    xs += [xs[-1]] * hold
    xs.append(xpos(bar))            # reset
    kts = [i / (total) for i in range(total + 1)] + [1.0]
    kts = kts[: len(xs)]
    kts[-1] = 1.0
    h = vals[bar] * 18
    bars += (f'<rect y="{BASE-h}" width="{BW}" height="{h}" rx="3" fill="url(#b)">'
             f'<animate attributeName="x" dur="{total*0.7:.1f}s" repeatCount="indefinite" values="{";".join(map(str,xs))}" keyTimes="{";".join(f"{k:.4f}" for k in kts)}"/></rect>')
sort_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}" role="img" aria-label="Decorative animation of bars being sorted">
<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#79c0ff"/><stop offset="1" stop-color="#6e7bff"/></linearGradient></defs>
<rect width="{SW}" height="{SH}" rx="10" fill="#0d1117" stroke="#30363d"/>
<line x1="12" y1="{BASE+4}" x2="{SW-12}" y2="{BASE+4}" stroke="#30363d"/>
{bars}
</svg>'''
open("assets/sorting-motif.svg", "w").write(sort_svg)
print("ok", steps)

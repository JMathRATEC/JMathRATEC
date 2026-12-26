"""Generates the animated SVGs and both READMEs. Run: python3 scripts/build.py"""
from html import escape as e
from math import cos
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
G, A, W, S, D, P, LN = '#7db2ee', '#d3deec', '#f5f8fc', '#c3cfde', '#93a3b8', '#0a1220', '#2c3e58'
PORTFOLIO = 'https://portfolio-main-gu3ef4.laravel.cloud/'
LINKEDIN = 'https://www.linkedin.com/in/joao-matheus-engsoftware/'
REPO = 'https://github.com/JMathRATEC/'

BASE = '''text{font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif}
.m,.m text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace}
.b{transform-box:fill-box}
'''


def svg(name, w, h, label, css, body, gap=0):
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + gap}" role="img" aria-label="{e(label)}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1628"/><stop offset="1" stop-color="#182a47"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="{G}" stop-opacity=".22"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>
<style>{BASE}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</g></svg>
'''
    (ROOT / 'img' / name).write_text(out)


def t(x, y, s, size, fill=S, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{e(s)}</text>'


BOLD = 'font-weight="700"'


# ---------- typing line: one <text> per character, so any font fallback stays aligned ----------
def typing(phrases, x, y, size):
    cw, slot = size * .62, 3.6
    total = slot * len(phrases)
    css, out, cur = [], [], []
    for p, ph in enumerate(phrases):
        t0 = p * slot
        end = (t0 + slot - .25) / total * 100
        for i, ch in enumerate(ph):
            a = (t0 + .15 + i * .055) / total * 100
            cur.append(f'{a:.2f}%{{transform:translateX({(i + 1) * cw:.1f}px)}}')
            if ch == ' ':
                continue
            k = f'k{p}_{i}'
            css.append(f'@keyframes {k}{{0%{{opacity:0}}{a:.2f}%{{opacity:1}}{end:.2f}%,100%{{opacity:0}}}}'
                       f'.{k}{{opacity:{int(p == 0)};animation:{k} {total}s step-end infinite}}')
            out.append(f'<text class="m {k}" x="{x + i * cw:.1f}" y="{y}" font-size="{size}" fill="{A}">{e(ch)}</text>')
        cur.append(f'{end:.2f}%{{transform:translateX(0)}}')
    css.append('@keyframes cur{0%{transform:translateX(0)}' + ''.join(cur) + '100%{transform:translateX(0)}}'
               f'.cur{{transform:translateX({len(phrases[0]) * cw:.1f}px);animation:cur {total}s step-end infinite}}')
    out.append(f'<rect class="cur" x="{x + 3}" y="{y - size * .82:.1f}" width="{size * .5:.1f}" height="{size}" fill="{G}"/>')
    return ''.join(css), ''.join(out)


# ---------- request travelling through the stack ----------
def diagram(L):
    def node(cls, x, y, title, sub):
        return (f'<g class="{cls}"><rect x="{x}" y="{y}" width="132" height="84" rx="12" fill="{P}" stroke="{LN}" stroke-width="2"/>'
                f'<rect class="h" x="{x}" y="{y}" width="132" height="84" rx="12" fill="{G}" fill-opacity=".12" stroke="{G}" stroke-width="2.5"/>'
                f'{t(x + 66, y + 38, title, 19, W, BOLD + " text-anchor=" + chr(34) + "middle" + chr(34))}'
                f'{t(x + 66, y + 64, sub, 16, D, "text-anchor=" + chr(34) + "middle" + chr(34))}</g>')
    # centres: web (66,42) mobile (66,218) api (268,130) db (470,130)
    css = '''.h{opacity:0}
@keyframes pk{0%{transform:translate(66px,42px)}9%{transform:translate(268px,130px)}12%{transform:translate(268px,130px)}21%{transform:translate(470px,130px)}
27%{transform:translate(470px,130px)}36%{transform:translate(268px,130px)}39%{transform:translate(268px,130px)}48%{transform:translate(66px,42px)}
49.9%{transform:translate(66px,42px)}50%{transform:translate(66px,218px)}59%{transform:translate(268px,130px)}62%{transform:translate(268px,130px)}71%{transform:translate(470px,130px)}
77%{transform:translate(470px,130px)}86%{transform:translate(268px,130px)}89%{transform:translate(268px,130px)}98%,100%{transform:translate(66px,218px)}}
@keyframes col{0%,23%{fill:#7db2ee}24%,49%{fill:#d3deec}50%,73%{fill:#7db2ee}74%,100%{fill:#d3deec}}
.pk{transform:translate(168px,87px);animation:pk 12s ease-in-out infinite}.pk circle{animation:col 12s step-end infinite}
@keyframes hw{0%{opacity:1}7%,44%{opacity:0}48%{opacity:1}56%,100%{opacity:0}}
@keyframes hm{0%{opacity:1}5%,48%{opacity:0}51%{opacity:1}58%,94%{opacity:0}98%,100%{opacity:1}}
@keyframes ha{0%,6%{opacity:0}10%{opacity:1}18%,32%{opacity:0}37%{opacity:1}45%,56%{opacity:0}60%{opacity:1}68%,82%{opacity:0}87%{opacity:1}95%,100%{opacity:0}}
@keyframes hd{0%,17%{opacity:0}22%,27%{opacity:1}35%,67%{opacity:0}72%,77%{opacity:1}85%,100%{opacity:0}}
.nw .h{animation:hw 12s infinite}.nm .h{animation:hm 12s infinite}.na .h{animation:ha 12s infinite}.nd .h{animation:hd 12s infinite}
@keyframes q1{0%{opacity:1}24%{opacity:0}50%{opacity:1}74%,100%{opacity:0}}@keyframes q2{0%{opacity:0}24%{opacity:1}50%{opacity:0}74%,100%{opacity:1}}
.q1{opacity:0;animation:q1 12s step-end infinite}.q2{animation:q2 12s step-end infinite}
'''
    body = (f'<g stroke="#53709a" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"><path d="M66 42L268 130M66 218L268 130M268 130H470"/></g>'
            '<g class="pk"><circle r="9" fill="#7db2ee"/></g>'
            + node('nw', 0, 0, 'React · Vue', 'Web') + node('nm', 0, 176, 'React Native', 'Mobile')
            + node('na', 202, 88, 'Laravel', 'API') + node('nd', 404, 88, 'SQL', L['dbsub'])
            + f'<g class="m q1"><text x="202" y="246" font-size="20" fill="{G}">GET /api/reports</text></g>'
            + f'<g class="m q2"><text x="202" y="246" font-size="20" fill="{A}">200 OK</text></g>')
    return css, body


def hero(L, m):
    w, h = (600, 650) if m else (1200, 400)
    tx, ty = (36, 0) if m else (64, 20)
    c1, typ = typing(L['typed'], tx, ty + 236, 27 if m else 28)
    c2, dia = diagram(L)
    css = c1 + c2 + '''@keyframes up{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
.u{animation:up .8s cubic-bezier(.2,.8,.2,1) backwards}.u2{animation-delay:.15s}.u3{animation-delay:.3s}
@keyframes dr{50%{transform:translate(-140px,60px)}}.gl{animation:dr 16s ease-in-out infinite}
'''
    body = (f'<circle class="gl" cx="{w - 120}" cy="80" r="330" fill="url(#gl)"/>'
            + t(tx, ty + 120, 'João Matheus', 76 if m else 72, W, BOLD + ' class="u"')
            + t(tx, ty + 178, L['role'], 31, G, 'font-weight="600" class="u u2"') + typ
            + t(tx, ty + 296, L['years'], 25, D, 'class="u u3"')
            + (f'<g transform="translate(32 356)">{dia}</g>' if m else f'<g transform="translate(616 68)">{dia}</g>'))
    svg(f"hero{'-m' if m else ''}.{L['k']}.svg", w, h, L['heroalt'], css, body)


def results(L, m):
    w, h = (600, 480) if m else (1200, 300)
    css = '''.fa,.fb{transform-origin:0 50%}
@keyframes fa{0%{transform:scaleX(0)}20%,96%{transform:scaleX(1);opacity:1}99%{transform:scaleX(1);opacity:0}100%{transform:scaleX(0);opacity:0}}
@keyframes fb{0%{transform:scaleX(0)}60%,96%{transform:scaleX(1);opacity:1}99%{transform:scaleX(1);opacity:0}100%{transform:scaleX(0);opacity:0}}
@keyframes la{0%,19%{opacity:0}22%,96%{opacity:1}99%,100%{opacity:0}}@keyframes lb{0%,59%{opacity:0}62%,96%{opacity:1}99%,100%{opacity:0}}
.fa{animation:fa 10s linear infinite}.fb{animation:fb 10s linear infinite}.la{animation:la 10s infinite}.lb{animation:lb 10s infinite}
'''
    bw = 528 if m else 620

    def race(x, y):
        def lane(yy, lab, val, c, f, col, full):
            return (t(x, yy, lab, 23, S) + f'<g class="{c}">' + t(x + bw, yy, val, 26, col, BOLD + ' text-anchor="end"') + '</g>'
                    f'<rect x="{x}" y="{yy + 14}" width="{bw}" height="26" rx="8" fill="{P}" stroke="{LN}"/>'
                    f'<rect class="b {f}" x="{x}" y="{yy + 14}" width="{full}" height="26" rx="8" fill="{col}"/>')
        return lane(y, L['before'], '5 min', 'lb', 'fb', '#6b7c93', bw) + lane(y + 94, L['after'], '1 min 40 s', 'la', 'fa', G, round(bw / 3))
    x0 = 36 if m else 64
    body = (t(x0, 124 if m else 142, L['pct'], 92, G, BOLD) + t(x0, 172 if m else 190, L['less'], 27, W, 'font-weight="600"')
            + t(x0, 208 if m else 226, 'Laravel · Vue · MySQL', 22, D)
            + (race(36, 284) if m else race(516, 98)))
    svg(f"results{'-m' if m else ''}.{L['k']}.svg", w, h, L['resalt'], css, body)


STACK = [['PHP', 'Laravel', 'Node.js', 'NestJS', 'C#', '.NET'], ['React', 'Vue.js', 'TypeScript', 'React Native', 'Nuxt'],
         ['PostgreSQL', 'MySQL', 'MongoDB'], ['Docker', 'Git', 'CI/CD']]


def stack(L, m):
    w, h = (600, 470) if m else (1200, 270)
    css = '@keyframes on{0%,100%{opacity:0}4%,10%{opacity:1}18%{opacity:0}}.o{opacity:0;animation:on 10s ease-in-out infinite}\n'
    body, n = '', 0
    for g, items in enumerate(STACK):
        x = 36 + 272 * (g % 2) if m else 40 + 284 * g
        y = (60 + 236 * (g // 2)) if m else 66
        body += t(x, y, L['groups'][g], 25, W, BOLD)
        for i, it in enumerate(items):
            cx, cy = x + 132 * (i % 2), y + 24 + 54 * (i // 2)
            r = f'x="{cx}" y="{cy}" width="124" height="44" rx="10"'
            body += (f'<rect {r} fill="{P}" stroke="{LN}" stroke-width="1.5"/>'
                     f'<rect class="o" style="animation-delay:{n * .45:.2f}s" {r} fill="{G}" fill-opacity=".18" stroke="{G}" stroke-width="2"/>'
                     + t(cx + 62, cy + 28, it, 18, S, 'text-anchor="middle"'))
            n += 1
    svg(f"stack{'-m' if m else ''}.{L['k']}.svg", w, h, L['stackalt'], css, body)


# ---------- project scenes, drawn in a 600x190 area ----------
def px(rows, x, y, s, pal):
    return '<g shape-rendering="crispEdges">' + ''.join(
        f'<rect x="{x + i * s}" y="{y + j * s}" width="{s + .5}" height="{s + .5}" fill="{pal[c]}"/>'
        for j, r in enumerate(rows) for i, c in enumerate(r) if c in pal) + '</g>'


def s_social(L):
    css = '''.l{transform-origin:0 50%;animation:l 7s ease-out infinite backwards}@keyframes l{0%,8%{transform:scaleX(0)}28%,94%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.im{animation:im 7s infinite}@keyframes im{0%,42%{opacity:0}58%,94%{opacity:1}100%{opacity:0}}
.sh{opacity:0;animation:sh 7s linear infinite}@keyframes sh{0%{opacity:.25;transform:translateX(-80px)}42%{opacity:.25;transform:translateX(200px)}43%,100%{opacity:0}}
.tg{animation:tg 7s infinite}@keyframes tg{0%,36%{opacity:0}44%,94%{opacity:1}100%{opacity:0}}
'''
    b = f'<rect x="36" y="30" width="290" height="140" rx="12" fill="{P}" stroke="{LN}"/>'
    for i, wd in enumerate((250, 220, 160)):
        b += f'<rect class="b l" style="animation-delay:{i * .5}s" x="56" y="{52 + i * 26}" width="{wd}" height="12" rx="6" fill="{S}" opacity=".75"/>'
    b += f'<g class="tg">{t(56, 152, "#laravel  #ai", 19, G, "class=" + chr(34) + "m" + chr(34))}</g>'
    b += (f'<clipPath id="i"><rect x="350" y="30" width="214" height="140" rx="12"/></clipPath><g clip-path="url(#i)"><rect x="350" y="30" width="214" height="140" fill="{P}"/>'
          f'<g class="im"><rect x="350" y="30" width="214" height="140" fill="#1f3a5f"/><circle cx="510" cy="74" r="20" fill="{A}"/><path d="M350 170l70-80 48 50 34-30 62 60z" fill="{G}"/><path d="M350 170l40-34 60 34z" fill="#4a7fbd"/></g>'
          f'<rect class="sh" x="350" y="30" width="70" height="140" fill="{W}"/></g><rect x="350" y="30" width="214" height="140" rx="12" fill="none" stroke="{LN}"/>')
    return css, b


def s_erp(L):
    css = '''.i{animation:i 8s infinite backwards}@keyframes i{0%,4%{opacity:0;transform:translateX(-24px)}10%,94%{opacity:1;transform:none}100%{opacity:0}}
.dot{opacity:0;animation:dot 8s ease-in-out infinite}@keyframes dot{0%,44%{opacity:0;transform:none}46%{opacity:1;transform:none}58%{opacity:1;transform:translateY(46px)}60%,100%{opacity:0;transform:translateY(46px)}}
.s1{opacity:0;animation:s1 8s step-end infinite}@keyframes s1{0%{opacity:1}59%,100%{opacity:0}}.s2{animation:s2 8s step-end infinite}@keyframes s2{0%{opacity:0}59%,100%{opacity:1}}
'''
    b = f'<rect x="36" y="24" width="300" height="150" rx="12" fill="{P}" stroke="{LN}"/>'
    for i, wd in enumerate((120, 90, 140)):
        y = 44 + i * 42
        b += (f'<g class="i" style="animation-delay:{i * .6}s"><rect x="54" y="{y}" width="30" height="30" rx="6" fill="{(G, A, "#4a7fbd")[i]}"/><rect x="98" y="{y + 9}" width="{wd}" height="12" rx="6" fill="{S}" opacity=".7"/>'
              + t(316, y + 22, f'×{(2, 1, 3)[i]}', 20, W, 'text-anchor="end"') + '</g>')
    mid = 'text-anchor="middle"'
    b += (f'<rect x="360" y="24" width="204" height="50" rx="10" fill="{P}" stroke="{LN}"/>' + t(462, 56, 'POST /webhook', 20, S, mid + ' class="m"')
          + f'<path d="M462 78v42" stroke="{LN}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/><circle class="dot" cx="462" cy="76" r="7" fill="{G}"/>'
          + f'<g class="s1"><rect x="360" y="124" width="204" height="50" rx="10" fill="none" stroke="{A}" stroke-width="2"/>{t(462, 157, L["st"][0], 22, A, mid)}</g>'
          + f'<g class="s2"><rect x="360" y="124" width="204" height="50" rx="10" fill="{G}"/>{t(462, 157, L["st"][1], 22, "#0d1628", mid + " " + BOLD)}</g>')
    return css, b


def s_cine(L):
    css = '''.sl{animation:sl 18s linear infinite}@keyframes sl{to{transform:translateX(-600px)}}
.st{animation:st 5s infinite backwards}@keyframes st{0%{opacity:.18;transform:scale(.7)}12%{opacity:1;transform:scale(1.25)}18%,92%{opacity:1;transform:none}100%{opacity:.18;transform:scale(.7)}}.st{transform-origin:50% 50%}
'''
    cols = [('#1f3a5f', G), ('#28364c', A), ('#1b3350', '#8fb8e0'), ('#2b3350', '#a9b6dd'), ('#22405a', '#9cc4dc'), ('#262f4a', '#8f9fd0')]
    b = '<g class="sl">'
    for i in range(12):
        c, f = cols[i % 6]
        x = 14 + i * 100
        shape = [f'<circle cx="{x + 43}" cy="58" r="20" fill="{f}"/>', f'<path d="M{x + 12} 96l31-60 31 60z" fill="{f}"/>', f'<rect x="{x + 22}" y="38" width="42" height="42" rx="6" fill="{f}" transform="rotate(20 {x + 43} 59)"/>'][i % 3]
        b += f'<rect x="{x}" y="20" width="86" height="116" rx="8" fill="{c}"/>{shape}<rect x="{x + 14}" y="114" width="58" height="8" rx="4" fill="{f}" opacity=".6"/>'
    b += '</g>'
    for i in range(5):
        b += f'<g transform="translate({212 + i * 38} 150)"><path class="b st" style="animation-delay:{i * .25}s" d="M12 0l3.7 7.6 8.3 1.2-6 5.9 1.4 8.3L12 19l-7.4 4 1.4-8.3-6-5.9 8.3-1.2z" fill="{A}"/></g>'
    return css, b


KNIGHT = ['...gggg.....', '..gggggg....', '..gkkkkg..w.', '..gggggg..w.', '...gggg...w.', '.aggggggg.w.', 'aaaggggggaw.', 'aaagggggg.a.', '.aagggggg...', '...gg.gg....', '...gg.gg....', '..ggg.ggg...']
DRAGON = ['..........rr....', '.o.......rrrr...', '..o.....rrrrrr..', '..rrrr..rrrrrrr.', '.rrkrrr.rrrrrrrr', 'rrrrrrrrrrr..rrr', 'rrrrrrrrrrrr..rr', '.ooo.rrrrrrrr..r', '....rroorrrrr...', '....rooorrrrrr..', '....rrr..rrr.rrr', '....rrr..rrr..rr']


def s_rpg(L):
    css = '''.kn{animation:kn 6s ease-in-out infinite}@keyframes kn{0%,8%{transform:none}16%{transform:translateX(150px)}19%{transform:translateX(150px)}30%,100%{transform:none}}
.dg{animation:dg 6s infinite}@keyframes dg{0%,16%{transform:none;opacity:1}18%{transform:translateX(12px);opacity:.35}21%{transform:translateX(4px);opacity:1}23%{opacity:.35}26%,48%{transform:none;opacity:1}54%{transform:translateX(-14px)}62%,100%{transform:none}}
.fb{opacity:0;animation:fb 6s ease-in infinite}@keyframes fb{0%,53%{opacity:0;transform:none}54%{opacity:1;transform:none}70%{opacity:1;transform:translateX(-215px)}71%,100%{opacity:0;transform:translateX(-215px)}}
.sd{opacity:0;animation:sd 6s infinite}@keyframes sd{0%,60%{opacity:0}66%,72%{opacity:1}80%,100%{opacity:0}}
.hd{transform-origin:0 50%;animation:hd 6s infinite}@keyframes hd{0%,17%{transform:none}22%,96%{transform:scaleX(.55)}100%{transform:none}}
.hk{transform-origin:0 50%;animation:hk 6s infinite}@keyframes hk{0%,70%{transform:none}75%,96%{transform:scaleX(.85)}100%{transform:none}}
'''
    b = f'<rect y="160" width="600" height="30" fill="{P}" opacity=".6"/>'
    for x, c, f in ((36, 'hk', G), (384, 'hd', '#8193b5')):
        b += f'<rect x="{x}" y="18" width="180" height="14" rx="5" fill="{P}" stroke="{LN}"/><rect class="b {c}" x="{x}" y="18" width="180" height="14" rx="5" fill="{f}"/>'
    b += f'<g class="kn">{px(KNIGHT, 80, 52, 9, dict(g="#b4c2d4", k="#0d1628", w=W, a=G))}</g>'
    b += f'<g class="dg">{px(DRAGON, 388, 52, 9, dict(r="#5b6f96", o=A, k="#0d1628"))}</g>'
    b += f'<g class="fb"><circle cx="385" cy="112" r="15" fill="#4a7fbd"/><circle cx="381" cy="112" r="8" fill="{A}"/></g>'
    b += f'<path class="sd" d="M196 60q26 50 0 100" fill="none" stroke="{G}" stroke-width="7" stroke-linecap="round"/>'
    return css, b


CARDS = [('socialai', 'geradorPostsIA', 'SocialAI', s_social, 'Laravel · React · TypeScript'),
         ('minierp', 'desafio_mini_erp', 'Mini ERP', s_erp, 'Laravel · Blade'),
         ('cinelog', 'my-list-movie', 'CineLog', s_cine, 'React Native · Expo · TypeScript'),
         ('dragao', 'store-hero', 'Crônicas do Dragão', s_rpg, 'Vue 3 · TypeScript · Laravel')]


def cards(L):
    for (k, _, title, scene, tags), d in zip(CARDS, L['desc']):
        css, b = scene(L)
        body = b + f'<rect y="190" width="600" height="180" fill="{P}" opacity=".55"/>' + t(36, 238, title, 34, W, BOLD)
        body += t(36, 274, d[0], 23, S) + t(36, 304, d[1], 23, S) + t(36, 344, tags, 20, G, 'class="m"')
        svg(f'{k}.{L["k"]}.svg', 600, 370, f'{title}: {d[0]} {d[1]}', css, body, gap=12)


def cta(L, m):
    w, h = (600, 340) if m else (1200, 220)
    css = '''.tl{animation:tl 9s ease-in-out infinite;transform-origin:0 0}@keyframes tl{50%{transform:rotate(10deg)}}
.ar{animation:ar 1.8s ease-in-out infinite}@keyframes ar{50%{transform:translateX(12px)}}
'''
    # eight meridians sweeping edge -> centre -> edge read as a rotating wireframe globe
    R = 84
    kf = ''.join(f'{i * 6.25}%{{transform:scaleX({abs(cos(i * 3.14159265 / 16)):.3f})}}' for i in range(17))
    css += f'@keyframes mer{{{kf}}}.me{{transform-origin:50% 50%;animation:mer 12s linear infinite}}'
    globe = f'<g fill="none" stroke="{G}" stroke-width="1.6"><circle r="{R}" stroke-width="2.4"/>'
    for i in range(6):
        sx = abs(cos(i * 3.14159265 / 6 + .2))
        globe += f'<ellipse class="b me" style="transform:scaleX({sx:.3f});animation-delay:-{i * 2}s" rx="{R}" ry="{R}" opacity=".6"/>'
    for y in (-50, 0, 50):
        globe += f'<ellipse cy="{y}" rx="{(R * R - y * y) ** .5:.1f}" ry="{(R * R - y * y) ** .5 * .16:.1f}" opacity=".5"/>'
    globe += '</g>'
    gx, gy = (300, 110) if m else (1040, 110)
    an, x = ('text-anchor="middle"', 300) if m else ('', 64)
    y = 256 if m else 100
    body = f'<g transform="translate({gx} {gy})"><g class="tl">{globe}</g></g>'
    body += t(x, y, L['cta1'], 38 if m else 44, W, BOLD + ' ' + an) + t(x, y + 46, L['cta2'], 25, G, an)
    if not m:
        body += f'<path class="ar" d="M870 110h48m-16-16l16 16-16 16" fill="none" stroke="{A}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    svg(f"portfolio{'-m' if m else ''}.{L['k']}.svg", w, h, L['cta1'] + '. ' + L['cta2'], css, body)


def button(L, name, label, solid):
    fill, ink = (G, '#0d1628') if solid else ('#0d1628', W)
    (ROOT / 'img' / f"btn-{name}.{L['k']}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 48" width="250" height="48" role="img" aria-label="{e(label)}"><style>{BASE}</style>'
        f'<rect x="1" y="1" width="248" height="46" rx="12" fill="{fill}" stroke="{G}" stroke-width="2"/>'
        + t(125, 31, label, 19, ink, BOLD + ' text-anchor="middle"') + '</svg>\n')


def pic(n, k, alt):
    return (f'<picture><source media="(max-width: 600px)" srcset="./img/{n}-m.{k}.svg">'
            f'<img src="./img/{n}.{k}.svg" alt="{e(alt)}" width="100%"></picture>')


def readme(L):
    k = L['k']
    c = '\n'.join(f'  <a href="{REPO}{r}"><img src="./img/{n}.{k}.svg" alt="{e(ti)}: {e(d[0])} {e(d[1])} ({e(tags)})" width="412"></a>'
                  for (n, r, ti, _, tags), d in zip(CARDS, L['desc']))
    (ROOT / L['file']).write_text(f'''{pic('hero', k, L['heroalt'])}

<p align="center">
  <a href="{LINKEDIN}"><img src="./img/btn-linkedin.{k}.svg" alt="LinkedIn: {L['talk']}" height="44"></a>
  <a href="{PORTFOLIO}"><img src="./img/btn-portfolio.{k}.svg" alt="{L['pf']}" height="44"></a>
</p>

<p align="center">{L['lang']}</p>

{L['intro']}

## {L['h1']}

{pic('results', k, L['resalt'])}

{L['res']}

## {L['hx']}

{L['exp']}

## {L['h2']}

<p align="center">
{c}
</p>

## Stack

{pic('stack', k, L['stackalt'])}

## {L['h3']}

{L['edu']}

<a href="{PORTFOLIO}">{pic('portfolio', k, L['cta1'])}</a>

<p align="center">{L['end']}</p>
''')


names = ', '.join(i for g in STACK for i in g)
EN = dict(k='en', file='README.md', role='Full Stack Software Engineer', years='8+ years · Ceará, Brazil', dbsub='Database',
          typed=['Laravel APIs', 'React and Vue interfaces', 'React Native apps', 'Faster SQL reports'],
          heroalt='João Matheus, Full Stack Software Engineer: Laravel, React, Vue and React Native. 8+ years, Ceará, Brazil.',
          pct='−66%', less='time per report', before='Before', after='After', resalt='Report processing time cut from 5 minutes to 1 minute 40 seconds, more than 65% less.',
          groups=['Backend', 'Web & mobile', 'Databases', 'Tooling'], stackalt='Stack: ' + names, st=('paid', 'shipped'),
          desc=[('Writes social media captions and', 'generates images with AI.'), ('Stock, coupons, cart, order emails', 'and a status webhook.'),
                ('Track movies, series and anime,', 'and see where to watch them.'), ('Turn-based browser RPG with', 'two classes and seven stages.')],
          cta1='See my interactive portfolio', cta2='3D scenes, experience and selected work', talk='Message me', pf='Open portfolio',
          lang='<b>English</b> · <a href="./README.pt-BR.md">Português</a>',
          intro="""I'm a **full-stack software engineer** with **8+ years** of experience delivering web, mobile and enterprise systems, from the data model and API to the screen. My core stack is **Laravel**, **React**, **Vue** and **TypeScript**, backed by professional experience with Node.js, React Native and C#/.NET.

I've built and maintained software for clients such as **Grendene**, **Paris Filmes** and **IIPC**, across industry, entertainment, education and e-commerce. I ship new features and also improve systems already in production, through SQL optimization, refactoring and careful debugging.""",
          h1='Results', h2='Projects', h3='Education & languages', hx='Experience',
          res='''- **Performance.** Cut the average processing time of an enterprise reporting system from 5 minutes to 1 minute 40 seconds, through SQL optimization and a workflow review.
- **Payments and APIs.** Built Node.js/TypeScript APIs with JWT, Prisma and PostgreSQL, and integrated Asaas payments.
- **Enterprise systems.** Built API features and business rules in C#/.NET for a production system at Grendene, and contributed to its web and mobile interfaces.''',
          exp='''| Company | Role | What I did |
|---|---|---|
| **Bean Softwares** | Software Developer | Enterprise APIs, business rules and web and mobile features with C#/.NET, React and React Native |
| **Fator3** | Full-Stack Developer | Enterprise applications and system integrations with React, Vue 3, Node.js and PostgreSQL |
| **Zaya Software** | Full-Stack Developer | Enterprise reporting with Laravel, Vue.js and MySQL |
| **2UP Systems** | Full-Stack Developer | Project management system with Laravel, React and MySQL |
| **Duo.me** | WordPress Developer | Custom plugins and production support for clients such as Paris Filmes and IIPC |

Also: Stridek, Kolabs, IBRAPSI, Hub Versão Holística, and Shopify stores as a freelancer.''',
          edu='B.Sc. in Computer Engineering, Federal University of Ceará (UFC), Sobral campus.\n\nPortuguese (native) · English (B2) · Spanish (conversational)',
          end=f'<b>Hiring for a full-stack or Laravel role?</b> <a href="{LINKEDIN}">Message me on LinkedIn</a>.')
PT = dict(k='pt', file='README.pt-BR.md', role='Engenheiro de Software Full Stack', years='Mais de 8 anos · Ceará, Brasil', dbsub='Banco de dados',
          typed=['APIs em Laravel', 'Telas em React e Vue', 'Apps em React Native', 'Relatórios mais rápidos'],
          heroalt='João Matheus, engenheiro de software full stack: Laravel, React, Vue e React Native. Mais de 8 anos, Ceará, Brasil.',
          pct='−66%', less='tempo por relatório', before='Antes', after='Depois', resalt='Tempo de geração de relatórios reduzido de 5 minutos para 1 minuto e 40 segundos, mais de 65%.',
          groups=['Backend', 'Web e mobile', 'Bancos de dados', 'Ferramentas'], stackalt='Stack: ' + names, st=('pago', 'enviado'),
          desc=[('Escreve legendas e gera imagens', 'para redes sociais com IA.'), ('Estoque, cupons, carrinho, e-mails', 'de pedido e webhook de status.'),
                ('Acompanhe filmes, séries e animes', 'e veja onde assistir.'), ('RPG de turnos no navegador, com', 'duas classes e sete fases.')],
          cta1='Veja meu portfólio interativo', cta2='Cenas 3D, experiência e trabalhos', talk='Fale comigo', pf='Abrir portfólio',
          lang='<a href="./README.md">English</a> · <b>Português</b>',
          intro="""Sou **engenheiro de software full stack** com **mais de 8 anos** de experiência na entrega de sistemas web, mobile e corporativos, da modelagem de dados e da API até a tela. Minha stack principal é **Laravel**, **React**, **Vue** e **TypeScript**, somada à experiência profissional com Node.js, React Native e C#/.NET.

Desenvolvi e mantive software para clientes como **Grendene**, **Paris Filmes** e **IIPC**, nos setores de indústria, entretenimento, educação e e-commerce. Entrego novas funcionalidades e também melhoro sistemas que já estão em produção, com otimização de SQL, refatoração e investigação cuidadosa de bugs.""",
          h1='Resultados', h2='Projetos', h3='Formação e idiomas', hx='Experiência',
          res='''- **Performance.** Reduzi o tempo médio de processamento de um sistema corporativo de relatórios de 5 minutos para 1 minuto e 40 segundos, com otimização de SQL e revisão do fluxo.
- **Pagamentos e APIs.** Desenvolvi APIs em Node.js/TypeScript com JWT, Prisma e PostgreSQL, e integrei pagamentos com o Asaas.
- **Sistemas corporativos.** Desenvolvi APIs e regras de negócio em C#/.NET para um sistema em produção na Grendene, e contribuí com as interfaces web e mobile.''',
          exp='''| Empresa | Cargo | O que fiz |
|---|---|---|
| **Bean Softwares** | Desenvolvedor de Software | APIs corporativas, regras de negócio e funcionalidades web e mobile com C#/.NET, React e React Native |
| **Fator3** | Desenvolvedor Full Stack | Aplicações corporativas e integrações entre sistemas com React, Vue 3, Node.js e PostgreSQL |
| **Zaya Software** | Desenvolvedor Full Stack | Relatórios corporativos com Laravel, Vue.js e MySQL |
| **2UP Systems** | Desenvolvedor Full Stack | Sistema de gestão de projetos com Laravel, React e MySQL |
| **Duo.me** | Desenvolvedor WordPress | Plugins sob medida e suporte em produção para clientes como Paris Filmes e IIPC |

Também: Stridek, Kolabs, IBRAPSI, Hub Versão Holística e lojas Shopify como freelancer.''',
          edu='Bacharelado em Engenharia da Computação, Universidade Federal do Ceará (UFC), campus Sobral.\n\nPortuguês (nativo) · Inglês (B2) · Espanhol (conversação)',
          end=f'<b>Tem uma vaga full stack ou Laravel?</b> <a href="{LINKEDIN}">Fale comigo no LinkedIn</a>.')

for L in (EN, PT):
    for m in (0, 1):
        hero(L, m); results(L, m); stack(L, m); cta(L, m)
    button(L, 'linkedin', L['talk'] + (' on LinkedIn' if L is EN else ' no LinkedIn'), True)
    button(L, 'portfolio', L['pf'], False)
    cards(L); readme(L)

# Nieuwe planten (december 2026), uitgewerkt met Claude op basis van de eerste, handgetekende fiches. Wordt door build.py ingelezen
# (gedeelde globals: INK, page, sun, drop, spray, ghs, SKULL, recap, dust_wipe, light_scene).
import math as _m

POT = '#FFE24A'

def _pot(top=236, bot=316, wt=112, wb=84, rim=12, color=POT):
    l, r = 150 - wt / 2, 150 + wt / 2
    lb, rb = 150 - wb / 2, 150 + wb / 2
    return (f'<path d="M{l+6} {top+rim}H{r-6}L{rb} {bot}H{lb}Z" fill="{color}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{l} {top}H{r}V{top+rim}H{l}Z" fill="{color}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')

def _shadow(y=322, rx=74):
    return f'<ellipse cx="160" cy="{y}" rx="{rx}" ry="9" fill="{INK}" opacity=".28"/>'

def _leaf(x, y, rot, L, W, fill, vein='#BFE6C6', sw=3.5, side=0, stroke=None, extra=''):
    """Bladvorm vanuit (x,y), wijst naar boven en draait rot graden."""
    stroke = stroke or INK
    d = f'M0 0C{-W:.1f} {-L*.22:.1f} {-W*.92:.1f} {-L*.74:.1f} 0 {-L:.1f}C{W*.92:.1f} {-L*.74:.1f} {W:.1f} {-L*.22:.1f} 0 0Z'
    v = f'<path d="M0 -3V{-L*.9:.1f}" stroke="{vein}" stroke-width="{max(1.5, sw*.6):.1f}" fill="none" stroke-linecap="round"/>' if vein else ''
    sv = ''
    for i in range(side):
        t = (i + 1) / (side + 1)
        yy = -L * t
        ww = W * .75 * _m.sin(_m.pi * t) + 2
        sv += f'<path d="M0 {yy:.1f}l{-ww:.1f} {-L*.12:.1f}M0 {yy:.1f}l{ww:.1f} {-L*.12:.1f}" stroke="{vein}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>{extra}{v}{sv}</g>'

def _qb(p0, p1, p2, t):
    a = (1 - t) ** 2; b = 2 * (1 - t) * t; c = t * t
    x = a * p0[0] + b * p1[0] + c * p2[0]; y = a * p0[1] + b * p1[1] + c * p2[1]
    dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]); dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
    return x, y, _m.degrees(_m.atan2(dx, -dy))

# ---------- tekeningen (elk in een vak van 300 breed, pot onderaan rond y 316) ----------

def koffie_art():
    out = _shadow() + f'<path d="M150 240V64" stroke="#6B4A34" stroke-width="6" stroke-linecap="round"/>'
    pairs = [(212, 50, 58, 20), (172, 46, 54, 19), (132, 40, 48, 17), (96, 34, 42, 15)]
    for y, L, W2, W in pairs:
        out += _leaf(148, y, -62, W2 + 30, W, '#2F8A4A', side=4) + _leaf(152, y, 62, W2 + 30, W, '#2F8A4A', side=4)
    out += _leaf(148, 70, -18, 42, 12, '#4FB06A', side=2) + _leaf(152, 70, 18, 42, 12, '#4FB06A', side=2)
    return out + _pot()

def geldboom_art():
    tr = '#8C6B4F'
    trunk = 'M150 240C150 200 146 176 150 150M150 168C130 150 118 136 104 110M150 160C170 140 184 122 196 100M150 150C150 120 152 100 150 72'
    out = _shadow() + f'<path d="{trunk}" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="{trunk}" stroke="{tr}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    for cx, cy in [(104, 106), (196, 96), (150, 68), (122, 140), (180, 132)]:
        for k in range(7):
            a = k * 51 + cx
            out += (f'<g transform="translate({cx} {cy}) rotate({a % 360})"><ellipse cx="0" cy="-15" rx="10" ry="16" fill="#5E9E6A" stroke="{INK}" stroke-width="3"/>'
                    f'<ellipse cx="0" cy="-15" rx="6" ry="11" fill="none" stroke="#C0573E" stroke-width="1.4" opacity=".55"/></g>')
    return out + _pot()

def watercastanje_art():
    tr = '#A98560'
    braids = ['M140 240C122 210 166 190 148 160C132 136 160 124 150 112',
              'M150 240C170 214 128 194 152 164C170 140 140 128 150 112',
              'M160 240C140 214 176 186 150 160C140 146 158 126 150 112']
    out = _shadow()
    for b in braids:
        out += f'<path d="{b}" stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="{b}" stroke="{tr}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    for (cx, cy, rot) in [(86, 92, -30), (214, 86, 30), (150, 46, 0), (112, 56, -14), (190, 52, 14)]:
        out += f'<path d="M150 114Q{(150+cx)/2:.0f} {cy+30} {cx} {cy}" stroke="#2E7D46" stroke-width="4" fill="none"/>'
        for k in range(5):
            out += _leaf(cx, cy, rot - 64 + k * 32, 46, 11, '#5DBB72', side=0)
    return out + _pot()

def paradijsvogel_art():
    out = _shadow(rx=84)
    leaves = [(64, 176, -70, 112), (92, 108, -42, 124), (136, 62, -12, 128), (178, 70, 16, 124), (214, 116, 44, 118), (240, 178, 70, 108)]
    for (lx, ly, rot, L) in leaves:
        out += f'<path d="M150 236Q{(150+lx)/2:.0f} {ly+60} {lx} {ly}" stroke="#2E7D46" stroke-width="6" fill="none" stroke-linecap="round"/>'
    for (lx, ly, rot, L) in leaves:
        splits = ''.join(f'<path d="M{s*16} {-L*t:.0f}l{s*14} {-6}" stroke="#FFFDF6" stroke-width="2.4"/>' for s, t in [(-1, .45), (1, .62), (-1, .7)])
        out += _leaf(lx, ly, rot, L, 36, '#3E9E57', vein='#CDEBC8', side=6, extra=splits)
    return _shadow(rx=84) + f'<g transform="translate(150 236) scale(.8) translate(-150 -236)">{out[len(_shadow(rx=84)):]}</g>' + _pot(wt=120, wb=92)

def vredeslelie_art():
    out = _shadow()
    for (rot, L) in [(-58, 128), (-36, 150), (-14, 162), (10, 160), (32, 146), (56, 124), (-24, 108), (22, 112)]:
        out += _leaf(150 + rot * .3, 236, rot, L, 22, '#2F8A4A', side=5)
    for (fx, fy, rot) in [(116, 74, -14), (190, 88, 16)]:
        out += f'<path d="M150 236Q{(150+fx)/2:.0f} {fy+80} {fx} {fy+44}" stroke="#4FB06A" stroke-width="4" fill="none"/>'
        out += _leaf(fx, fy + 46, rot, 58, 20, '#FFFDF6', vein='#E6E1D3', sw=3)
        out += f'<g transform="translate({fx} {fy+46}) rotate({rot})"><rect x="-4" y="-38" width="8" height="26" rx="4" fill="#F2E2A4" stroke="{INK}" stroke-width="2.5"/></g>'
    return out + _pot()

def _heart(x, y, rot, s=1.0, var=True):
    d = 'M0 0C-4 -6 -16 -6 -16 6C-16 18 -6 26 0 34C6 26 16 18 16 6C16 -6 4 -6 0 0Z'
    v = '<path d="M-6 6C-2 14 4 20 2 28C8 20 10 10 6 4Z" fill="#F3EFC9"/>' if var else ''
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s})"><path d="{d}" fill="#3E9E57" stroke="{INK}" stroke-width="{3/s:.2f}" stroke-linejoin="round"/>{v}<path d="M0 2V30" stroke="#BFE6C6" stroke-width="1.6"/></g>'

def pothos_art():
    out = ''
    vines = [((110, 186), (70, 236), (88, 318)), ((128, 188), (120, 260), (112, 300)), ((172, 188), (184, 250), (196, 312)),
             ((190, 186), (236, 226), (218, 318)), ((150, 190), (150, 240), (150, 270))]
    for v in vines:
        out += f'<path d="M{v[0][0]} {v[0][1]}Q{v[1][0]} {v[1][1]} {v[2][0]} {v[2][1]}" stroke="#4FB06A" stroke-width="4" fill="none" stroke-linecap="round"/>'
    leaves = ''
    for v in vines:
        n = 4
        for k in range(1, n + 1):
            t = k / (n + .2)
            x, y, a = _qb(v[0], v[1], v[2], t)
            side = 1 if k % 2 else -1
            leaves += _heart(x + side * 6, y, side * 40, .95)
    top = ''.join(_heart(150 + dx, 176, rot + 180, 1.05) for dx, rot in [(-30, -30), (-8, -8), (14, 14), (34, 34)])
    pot = (f'<path d="M110 186H190L180 240H120Z" fill="{POT}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
           f'<path d="M104 176H196V188H104Z" fill="{POT}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    return out + top + pot + leaves

def _serr(L, W, teeth=9):
    pts = []
    for i in range(teeth * 2 + 1):
        t = i / (teeth * 2)
        ang = _m.pi * t
        r = 1.0 if i % 2 == 0 else .86
        x = -W * _m.sin(ang) * r
        y = -L * (1 - _m.cos(ang)) / 2
        pts.append((x, y))
    pts2 = [(-x, y) for x, y in reversed(pts)]
    return 'M0 0' + ''.join(f'L{x:.1f} {y:.1f}' for x, y in pts + pts2) + 'Z'

def _coleus(x, y, rot, L, W):
    o = _serr(L, W)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="{o}" fill="#7DC24B" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="{_serr(L*.78, W*.68, 7)}" transform="translate(0 {-L*.02:.1f})" fill="#7A2E4A" opacity=".55"/>'
            f'<path d="M0 -2C{-W*.5:.1f} {-L*.3:.1f} {-W*.4:.1f} {-L*.6:.1f} 0 {-L*.78:.1f}C{W*.4:.1f} {-L*.6:.1f} {W*.5:.1f} {-L*.3:.1f} 0 -2Z" fill="#E58AD0"/>'
            f'<path d="M0 -2C{-W*.2:.1f} {-L*.1:.1f} {-W*.18:.1f} {-L*.2:.1f} 0 {-L*.26:.1f}C{W*.18:.1f} {-L*.2:.1f} {W*.2:.1f} {-L*.1:.1f} 0 -2Z" fill="#F6EBDD"/>'
            f'<path d="M0 -2V{-L*.8:.1f}" stroke="#C04FA8" stroke-width="2"/></g>')

def siernetel_art():
    out = _shadow() + '<path d="M150 240V70M150 150L112 110M150 130L190 96" stroke="#7A4E6A" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for (x, y, rot, L, W) in [(150, 214, -70, 78, 34), (150, 214, 70, 78, 34), (150, 172, -60, 72, 30), (150, 172, 60, 72, 30),
                              (112, 112, -40, 60, 26), (190, 98, 40, 60, 26), (150, 118, -20, 62, 26), (150, 118, 20, 62, 26), (150, 76, 0, 54, 22)]:
        out += _coleus(x, y, rot, L, W)
    return out + _pot()

def zz_art():
    out = _shadow()
    stems = [((136, 236), (90, 150), (70, 60)), ((144, 236), (126, 140), (118, 30)), ((152, 236), (156, 130), (160, 18)),
             ((160, 236), (190, 140), (204, 40)), ((166, 236), (224, 170), (246, 96)), ((130, 236), (80, 196), (46, 136))]
    for st in stems:
        out += f'<path d="M{st[0][0]} {st[0][1]}Q{st[1][0]} {st[1][1]} {st[2][0]} {st[2][1]}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{st[0][0]} {st[0][1]}Q{st[1][0]} {st[1][1]} {st[2][0]} {st[2][1]}" stroke="#4E7F46" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for st in stems:
        for k in range(3, 9):
            t = k / 8.6
            x, y, a = _qb(st[0], st[1], st[2], t)
            for s in (-1, 1):
                out += _leaf(x, y, a + s * 52, 30, 11, '#2C7A45', vein='#5FB070', sw=2.6)
        x, y, a = _qb(st[0], st[1], st[2], 1)
        out += _leaf(x, y, a, 30, 11, '#2C7A45', vein='#5FB070', sw=2.6)
    return out + _pot()

def aloe_art():
    out = _shadow()
    for (rot, L) in [(-64, 110), (-44, 136), (-24, 154), (-6, 166), (12, 162), (30, 148), (50, 128), (68, 104), (0, 120)]:
        W = 18
        d = f'M{-W} 0C{-W} {-L*.4:.1f} {-6} {-L*.8:.1f} 0 {-L}C6 {-L*.8:.1f} {W} {-L*.4:.1f} {W} 0Z'
        spots = ''.join(f'<ellipse cx="{(i%2*2-1)*6}" cy="{-L*(.2+i*.12):.1f}" rx="3" ry="1.8" fill="#E7F2E4"/>' for i in range(5))
        teeth = ''.join(f'<path d="M{-W*(1-t)+1:.1f} {-L*t:.1f}l-4 2M{W*(1-t)-1:.1f} {-L*t:.1f}l4 2" stroke="#E7F2E4" stroke-width="2"/>' for t in (.2, .35, .5, .65))
        out += f'<g transform="translate({150+rot*.25:.1f} 238) rotate({rot})"><path d="{d}" fill="#7FAF86" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>{spots}{teeth}</g>'
    return out + _pot()

def benjamin_art():
    trunk = 'M150 240C146 200 156 170 150 128M150 170C136 150 120 140 104 128M150 160C166 146 182 138 198 124'
    out = _shadow() + f'<path d="{trunk}" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="{trunk}" stroke="#9C8063" stroke-width="8" fill="none" stroke-linecap="round"/>'
    crown = [(150, 92, 92, 64), (96, 120, 52, 40), (204, 116, 52, 40)]
    for cx, cy, rx, ry in crown:
        out += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#3C7F47" stroke="{INK}" stroke-width="4"/>'
    k = 0
    for cx, cy, rx, ry in crown:
        n = int(rx * ry / 90)
        for i in range(n):
            a = i * 2.39996; r = _m.sqrt((i + .5) / n)
            x = cx + _m.cos(a) * rx * r * .86; y = cy + _m.sin(a) * ry * r * .86
            k += 1
            var = '<path d="M-3 -3C-5 -9 -2 -14 0 -17" stroke="#F0E6B0" stroke-width="2.2" fill="none"/>' if k % 2 else ''
            out += _leaf(x, y + 10, 150 + (k * 47) % 60, 24, 9, '#5BAA66', vein=None, sw=1.6, stroke='#1E4A2A', extra=var)
    for (x0, y0, x1, y1) in [(64, 136, 52, 190), (236, 130, 250, 186), (110, 150, 102, 196)]:
        out += f'<path d="M{x0} {y0}Q{x0-6} {(y0+y1)//2} {x1} {y1}" stroke="#7A5E44" stroke-width="2.5" fill="none"/>'
        for t in (.35, .7, 1):
            out += _leaf(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 180 + (t * 40 - 20), 18, 6, '#5BAA66', vein=None, sw=1.6, stroke='#1E4A2A')
    return out + _pot()

def kokos_art():
    out = _shadow()
    for (rot, L) in [(-30, 196), (4, 216), (34, 188)]:
        W = 30
        d = f'M0 0C{-W*.4:.1f} {-L*.3:.1f} {-W:.1f} {-L*.6:.1f} {-W*.5:.1f} {-L:.1f}L{W*.5:.1f} {-L:.1f}C{W:.1f} {-L*.6:.1f} {W*.4:.1f} {-L*.3:.1f} 0 0Z'
        pleats = ''.join(f'<path d="M0 -8Q{f*W*.5:.1f} {-L*.5:.1f} {f*W*.5:.1f} {-L:.1f}" stroke="#2E7D46" stroke-width="1.8" fill="none"/>' for f in (-.8, -.4, 0, .4, .8))
        out += f'<g transform="translate(150 214) rotate({rot})"><path d="M0 0V-30" stroke="#6E7F45" stroke-width="7"/><g transform="translate(0 -24)"><path d="{d}" fill="#5FB070" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>{pleats}</g></g>'
    nut = (f'<ellipse cx="150" cy="226" rx="44" ry="32" fill="#8A5A36" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M116 218q34-14 68 0M114 230q36-12 72 0M122 244q28-8 56 0" stroke="#B9875A" stroke-width="3" fill="none"/>')
    return out + nut + _pot(top=240)

def viool_art():
    out = _shadow() + f'<path d="M150 240V60" stroke="{INK}" stroke-width="11" stroke-linecap="round"/><path d="M150 240V60" stroke="#7A6450" stroke-width="5" stroke-linecap="round"/>'
    d = 'M0 0C-10 -10 -30 -20 -28 -48C-27 -62 -42 -76 -28 -94C-14 -106 14 -106 28 -94C42 -76 27 -62 28 -48C30 -20 10 -10 0 0Z'
    for (y, rot, s) in [(214, -62, 1.05), (192, 60, 1.05), (160, -50, 1), (138, 48, 1), (104, -34, .9), (88, 30, .9), (64, 0, .85)]:
        out += (f'<g transform="translate(150 {y}) rotate({rot}) scale({s})"><path d="{d}" fill="#3E8F4F" stroke="{INK}" stroke-width="{3.5/s:.2f}" stroke-linejoin="round"/>'
                f'<path d="M0 -4V-96M0 -30l-16-12M0 -30l16-12M0 -56l-20-14M0 -56l20-14M0 -78l-14-12M0 -78l14-12" stroke="#BFE6C6" stroke-width="1.8" fill="none"/></g>')
    return out + _pot()

def banaan_art():
    out = _shadow()
    for (rot, L) in [(-72, 126), (-40, 140), (-8, 150), (24, 144), (58, 130)]:
        tears = ''.join(f'<path d="M{s*14} {-L*t:.0f}l{s*20} -10" stroke="#FFFDF6" stroke-width="2.6"/>' for s, t in [(-1, .5), (1, .66), (1, .36)])
        out += f'<path d="M150 150Q{150+rot*.6:.0f} {120} {150+_m.sin(_m.radians(rot))*40:.0f} {150-_m.cos(_m.radians(rot))*40:.0f}" stroke="#5E9E4A" stroke-width="6" fill="none"/>'
        out += _leaf(150 + _m.sin(_m.radians(rot)) * 40, 150 - _m.cos(_m.radians(rot)) * 40, rot, L, 34, '#7CC46A', vein='#EAF3C8', side=7, extra=tears)
    stem = (f'<path d="M134 240C132 200 136 170 140 146H160C164 170 168 200 166 240Z" fill="#8DBA6A" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M140 232C140 200 144 176 150 150M160 232C160 200 156 176 150 150" stroke="#6E9A50" stroke-width="2" fill="none"/>')
    return _shadow() + f'<g transform="translate(150 240) scale(.84) translate(-150 -240)">{out[len(_shadow()):]}{stem}</g>' + _pot()


def _arrow(x, y, rot, L, W, fill, vein='#BFE6C6', sw=3.5, inner=None, extra=''):
    """Pijlvormig blad (alocasia, syngonium): steel hecht in de inham, punt naar boven."""
    d = (f'M0 0L{-W*.62:.1f} {L*.2:.1f}C{-W*1.05:.1f} {-L*.18:.1f} {-W*.7:.1f} {-L*.72:.1f} 0 {-L:.1f}'
         f'C{W*.7:.1f} {-L*.72:.1f} {W*1.05:.1f} {-L*.18:.1f} {W*.62:.1f} {L*.2:.1f}Z')
    inn = f'<path d="{d}" transform="scale(.74) translate(0 {-L*.08:.1f})" fill="{inner}"/>' if inner else ''
    vv = (f'<path d="M0 -4V{-L*.9:.1f}M0 0L{-W*.5:.1f} {L*.14:.1f}M0 0L{W*.5:.1f} {L*.14:.1f}" stroke="{vein}" stroke-width="{sw*.7:.1f}" fill="none" stroke-linecap="round"/>'
          + ''.join(f'<path d="M0 {-L*t:.1f}Q{s_*W*.35:.1f} {-L*t-6:.1f} {s_*W*.72*(1-t*.6):.1f} {-L*(t+.12):.1f}" stroke="{vein}" stroke-width="{sw*.5:.1f}" fill="none"/>' for t in (.18, .38, .58) for s_ in (-1, 1)))
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>{inn}{extra}{vv}</g>'

def _stalk(x0, y0, x1, y1, bend, col='#4F8A43', w=6):
    return f'<path d="M{x0} {y0}Q{(x0+x1)/2+bend:.0f} {(y0+y1)/2:.0f} {x1:.0f} {y1:.0f}" stroke="{INK}" stroke-width="{w+4}" fill="none" stroke-linecap="round"/><path d="M{x0} {y0}Q{(x0+x1)/2+bend:.0f} {(y0+y1)/2:.0f} {x1:.0f} {y1:.0f}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'

def alocasia_art():
    out = _shadow()
    leaves = [(84, 150, -38, 118, 50), (214, 140, 36, 120, 50), (128, 96, -12, 132, 56), (178, 84, 14, 128, 54), (150, 150, 2, 96, 40)]
    for (x, y, rot, L, W) in leaves:
        out += _stalk(150, 240, x, y, (x - 150) * -.25)
    for (x, y, rot, L, W) in leaves:
        out += _arrow(x, y, rot, L, W, '#1F5A3A', vein='#A8D8B9', inner='#2A6E47')
    return out + _pot()

def syngonium_art():
    out = _shadow()
    leaves = [(70, 196, -62, 70, 34), (230, 196, 62, 70, 34), (96, 150, -40, 76, 36), (206, 146, 40, 78, 36), (122, 110, -18, 80, 38),
              (182, 104, 18, 80, 38), (150, 132, 0, 74, 34), (150, 70, 4, 70, 32)]
    for (x, y, rot, L, W) in leaves:
        out += _stalk(150, 240, x, y + 4, (x - 150) * -.2, '#7DB65A', 5)
    for k, (x, y, rot, L, W) in enumerate(leaves):
        dots = ''.join(f'<circle cx="{(j%2*2-1)*W*.55*(1-t):.1f}" cy="{-L*t:.1f}" r="{2.2+j%2}" fill="#3E7D3A"/>' for j, t in enumerate((.1, .22, .34, .46, .6, .72)))
        out += _arrow(x, y, rot, L, W, '#9CCB72', vein='#5D9B4A', inner='#E3F2C4', extra=dots, sw=3)
    return out + _pot()

def _holeleaf(x, y, rot, L, W, s=1):
    out = f'M0 0C{-W:.1f} {-L*.18:.1f} {-W*1.02:.1f} {-L*.78:.1f} {-W*.1:.1f} {-L:.1f}C{W*.9:.1f} {-L*.86:.1f} {W:.1f} {-L*.2:.1f} 0 0Z'
    holes = ''
    for (hx, hy, rx, ry) in [(-.5, .32, .18, .08), (-.52, .58, .16, .07), (.48, .4, .18, .08), (.44, .66, .14, .06), (-.36, .8, .1, .05)]:
        cx, cy, a, b = W * hx, -L * hy, W * rx * 1.6, L * ry
        holes += f'M{cx-a:.1f} {cy:.1f}a{a:.1f} {b:.1f} 0 1 0 {2*a:.1f} 0a{a:.1f} {b:.1f} 0 1 0 {-2*a:.1f} 0Z'
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="{out}{holes}" fill-rule="evenodd" fill="#2F7A45" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<path d="M0 -4Q{W*.05:.1f} {-L*.5:.1f} {-W*.08:.1f} {-L*.94:.1f}" stroke="#9FD3A8" stroke-width="2.4" fill="none"/></g>')

def gatenplant_art():
    out = _shadow()
    leaves = [(78, 176, -58, 86, 40), (222, 170, 56, 88, 40), (104, 118, -30, 96, 44), (196, 112, 30, 96, 44), (150, 84, -2, 100, 44), (150, 182, 10, 70, 32)]
    for (x, y, rot, L, W) in leaves:
        out += _stalk(150, 240, x, y + 4, (x - 150) * -.3, '#4F8A43', 5)
    for (x, y, rot, L, W) in leaves:
        out += _holeleaf(x, y, rot, L, W)
    return out + _pot()

# ---------- iconen voor tips (viewBox 0 0 300 240) ----------

def _icon(kind):
    I = INK
    if kind == 'tocht':
        return (f'<g transform="translate(10 40)"><path d="M30 60c-10-30 20-50 40-35 10-25 50-25 55 5 25 0 30 35 5 40-5 20-40 25-55 10-20 10-50 0-45-20Z" fill="#6E9BE6" stroke="{I}" stroke-width="5"/></g>'
                f'<g stroke="#2F6FD6" stroke-width="6" fill="none" stroke-linecap="round"><path class="gust" d="M130 100q30-10 60 0t50-6"/><path class="gust" d="M120 130q35-8 70 0t55 4"/><path class="gust" d="M130 160q30 8 60 0t50 8"/></g>'
                f'<path class="cross" d="M30 30L270 220M270 30L30 220" stroke="#D8263A" stroke-width="10" stroke-linecap="round"/>')
    if kind == 'nevel':
        return _leaf(80, 230, -24, 170, 52, '#3E9E57', side=5) + spray(196, 70, .85) + ''.join(drop(x, y, 1.1, 'drop', '#7FC8E8', f'animation-delay:{d}s') for x, y, d in [(118, 52, 0), (140, 92, .4), (100, 118, .8)])
    if kind == 'verwarming':
        fins = ''.join(f'<rect x="{70+i*28}" y="100" width="20" height="110" rx="8" fill="#E9E4DA" stroke="{I}" stroke-width="5"/>' for i in range(6))
        waves = ''.join(f'<path class="drop" style="animation-delay:{i*.3}s" d="M{88+i*44} 86q-10-14 0-28t0-28" stroke="#D8263A" stroke-width="5" fill="none" stroke-linecap="round"/>' for i in range(4))
        return fins + waves + f'<path class="cross" d="M40 30L260 230M260 30L40 230" stroke="#D8263A" stroke-width="10" stroke-linecap="round"/>'
    if kind == 'verplaats':
        return (f'<g transform="translate(150 120)"><path d="M-36 0h72l-8 70h-56Z" fill="{POT}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M0 0V-70M0 -40l-24-20M0 -52l22-18" stroke="#2E7D46" stroke-width="5" fill="none"/></g>'
                f'<path d="M30 150h60M30 150l16-14M30 150l16 14M270 150h-60M270 150l-16-14M270 150l-16 14" stroke="{I}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                f'<path class="cross" d="M30 30L270 220M270 30L30 220" stroke="#D8263A" stroke-width="10" stroke-linecap="round"/>')
    if kind == 'warm':
        return (f'<rect x="132" y="20" width="36" height="160" rx="18" fill="#FFFDF6" stroke="{I}" stroke-width="5"/>'
                f'<circle cx="150" cy="196" r="32" fill="#D8263A" stroke="{I}" stroke-width="5"/><rect x="142" y="70" width="16" height="120" fill="#D8263A"/>'
                f'<path d="M168 60h16M168 90h16M168 120h16M168 150h16" stroke="{I}" stroke-width="4"/>'
                f'<g class="glow">{sun(60,70,22,False,12)}</g>')
    if kind == 'winter':
        flake = ''.join(f'<path d="M0 0V-46M0 -30l-10-10M0 -30l10-10" transform="rotate({a})" stroke="#6E9BE6" stroke-width="6" stroke-linecap="round" fill="none"/>' for a in range(0, 360, 60))
        return f'<g transform="translate(100 120)" class="glow">{flake}</g>' + drop(200, 90, 2.2, 'drop', '#7FC8E8')
    if kind == 'bloem':
        return (f'<path d="M150 230V120" stroke="#4FB06A" stroke-width="6"/>'
                + _leaf(150, 140, -6, 110, 40, '#FFFDF6', vein='#E6E1D3', sw=5)
                + f'<rect x="142" y="58" width="16" height="56" rx="8" fill="#F2E2A4" stroke="{I}" stroke-width="4"/>'
                + _leaf(140, 230, -40, 90, 22, '#2F8A4A') + _leaf(160, 230, 40, 90, 22, '#2F8A4A'))
    if kind == 'koffiebloem':
        petals = ''.join(f'<ellipse cx="0" cy="-22" rx="9" ry="20" transform="rotate({a})" fill="#FFFDF6" stroke="{I}" stroke-width="3"/>' for a in range(0, 360, 72))
        berries = ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#C8352E" stroke="{I}" stroke-width="4"/>' for x, y in [(206, 150), (232, 170), (210, 186)])
        return f'<g transform="translate(96 110)">{petals}<circle r="8" fill="#F2E2A4" stroke="{I}" stroke-width="3"/></g><g class="a d3">{berries}</g>'
    if kind == 'stof':
        return _leaf(150, 236, 10, 220, 70, '#3E9E57', side=6) + dust_wipe()
    if kind == 'top':
        return (f'<path d="M150 230V70M150 150l-40-30M150 150l40-30" stroke="#4E7F46" stroke-width="6" fill="none" stroke-linecap="round"/>'
                f'<g class="top">' + _leaf(150, 72, 0, 46, 16, '#7DC24B') + '</g>'
                f'<g transform="translate(206 60) rotate(-120) scale(.26)"><path d="M246 262C204 204 176 140 204 70C246 118 270 190 276 254Z" fill="{I}"/><path d="M266 258C282 186 306 124 352 92C364 146 334 214 296 268Z" fill="{I}"/><path d="M248 272L150 448M284 274L342 456" stroke="{I}" stroke-width="52" stroke-linecap="round"/><circle cx="266" cy="262" r="20" fill="#FFD60A" stroke="{I}" stroke-width="10"/></g>')
    if kind == 'draai':
        return (f'<g transform="translate(150 140)"><path d="M-40 0h80l-10 76h-60Z" fill="{POT}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M0 0V-80M0 -40l-26-24M0 -56l24-22" stroke="#2E7D46" stroke-width="5" fill="none"/></g>'
                f'<g class="rays"><path d="M70 110A90 40 0 1 0 150 80" stroke="{I}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M150 80l-18-12M150 80l-14 16" stroke="{I}" stroke-width="7" stroke-linecap="round"/></g>')
    if kind == 'geduld':
        return (f'<path d="M100 30h100M100 210h100" stroke="{I}" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M110 34C110 90 150 100 150 120C150 140 110 150 110 206H190C190 150 150 140 150 120C150 100 190 90 190 34Z" fill="#FFFDF6" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M124 60H176C170 86 156 96 150 110C144 96 130 86 124 60Z" fill="#E8C9A0"/><path class="flash" d="M124 200C130 178 146 168 150 160C154 168 170 178 176 200Z" fill="#E8C9A0"/>')
    if kind == 'voeding':
        return (f'<g class="glow" stroke="{I}" stroke-width="6" stroke-linecap="round"><path d="M150 10v18M150 220v18M70 120h18M212 120h18M96 60l12 12M192 168l12 12M96 180l12-12M192 72l12-12"/></g>'
                f'<rect x="128" y="64" width="44" height="112" rx="22" fill="#FFFDF6" stroke="{I}" stroke-width="5"/><path d="M128 120h44v34a22 22 0 0 1-44 0Z" fill="#B48CF0" stroke="{I}" stroke-width="5"/>')
    if kind == 'noot':
        return (f'<rect x="40" y="150" width="220" height="70" rx="10" fill="#4A3424" stroke="{I}" stroke-width="5"/>'
                f'<ellipse cx="150" cy="150" rx="70" ry="50" fill="#8A5A36" stroke="{I}" stroke-width="5"/>'
                f'<path d="M150 100V30M150 60l-30-26M150 50l30-26" stroke="#4FB06A" stroke-width="7" fill="none" stroke-linecap="round"/>'
                f'<path class="tick" style="--cd:1.4s" d="M210 70l14 14 30-34" stroke="#1E7A3C" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == 'scheur':
        return _leaf(150, 236, 8, 220, 80, '#3E9E57', side=6,
                     extra=''.join(f'<path class="cross" style="--cd:{1+i*.3}s;stroke-dasharray:60;stroke-dashoffset:60" d="M{s*10} {-y}l{s*70} -26" stroke="#FFFDF6" stroke-width="6"/>' for i, (s, y) in enumerate([(-1, 80), (1, 120), (-1, 150)])))
    return ''

# ---------- vermeerderen ----------

def _prop(kind, leaf):
    I = INK
    if kind == 'water':
        return (f'<g class="a d2"><path d="M100 60h100v150h-100Z" fill="#CFE9F7" stroke="{I}" stroke-width="5"/><path d="M100 110h100v100h-100Z" fill="#7FC8E8" opacity=".8"/>'
                f'<path d="M150 190V70" stroke="#4E7F46" stroke-width="5"/>{leaf(150, 80)}'
                f'<path class="tick" style="--cd:1.6s;stroke-dasharray:80;stroke-dashoffset:80" d="M150 188l-18 16M150 188l18 16M150 188v20" stroke="#fff" stroke-width="3"/></g>')
    if kind == 'grond':
        return (f'<g class="a d2"><path d="M100 140h100l-12 80h-76Z" fill="#B5654A" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
                f'<ellipse cx="150" cy="140" rx="50" ry="8" fill="#6B4A34" stroke="{I}" stroke-width="4"/>'
                f'<path d="M150 140V70" stroke="#4E7F46" stroke-width="5"/>{leaf(150, 80)}</g>')
    if kind == 'blad':
        return (f'<g class="a d2"><rect x="60" y="160" width="180" height="50" rx="8" fill="#6B4A34" stroke="{I}" stroke-width="5"/>'
                f'{leaf(150, 160)}<path class="tick" style="--cd:1.6s;stroke-dasharray:80;stroke-dashoffset:80" d="M150 162l-12 18M150 162l12 18M150 162v22" stroke="#E8C9A0" stroke-width="3"/></g>')
    if kind == 'kindje':
        return (f'<g class="a d1"><path d="M60 150h100l-10 70h-80Z" fill="{POT}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>{leaf(110, 150, 1.0)}</g>'
                f'<path class="tick" style="--cd:1.2s;stroke-dasharray:200;stroke-dashoffset:200" d="M150 120Q190 80 220 130" stroke="{I}" stroke-width="5" fill="none"/>'
                f'<g class="a d4"><path d="M190 170h64l-8 48h-48Z" fill="{POT}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>{leaf(222, 170, .6)}</g>')
    if kind == 'scheuren':
        return (f'<g class="a d1"><path d="M40 150h220l-16 70H56Z" fill="{POT}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>{leaf(110, 150, .8)}{leaf(190, 150, .8)}'
                f'<path class="cross" style="--cd:1.2s;stroke-dasharray:8 10" d="M150 40v190" stroke="{I}" stroke-width="5"/></g>')
    return ''

# ---------- scènes ----------

def _light_scene(kind, title, note):
    n = f'<p class="note a d5" style="font-size:8.8cqw">{note}</p>' if note else ''
    if kind == 'indirect':
        return light_scene(n)
    if kind == 'veel':
        return light_scene(n, extra='<g class="glow"><circle cx="150" cy="120" r="112" fill="none" stroke="#F5C400" stroke-width="6" stroke-dasharray="4 14"/></g>')
    half = kind == 'half'
    return f'''<span class="tag a">Licht</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true" style="width:62cqw">{sun(150,120,58,half)}</svg>
<div class="col"><h2 class="a d2">{title}</h2>{n}</div>'''

def _water_scene(title, chip, note, cal):
    c = ''
    if cal == 'week':
        c = '<div class="cal a d2" style="grid-template-columns:repeat(7,1fr)">' + ''.join(f'<span class="{"w" if d=="wo" else ""}"><b>{d}</b></span>' for d in ['ma','di','wo','do','vr','za','zo']) + '</div>'
    elif cal == 'maand':
        c = '<div class="cal a d2" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<span class="{"w" if i==3 else ""}"><b>W{i+1}</b></span>' for i in range(4)) + '</div>'
    n = f'<p class="note a d4" style="color:var(--ink)">{note}</p>' if note else ''
    return f'''<span class="tag a">Water</span>
<svg class="art" viewBox="96 0 108 124" aria-hidden="true">{drop(150,10,4,'flash','#7FC8E8')}</svg>
<div class="col" style="color:var(--blue)"><h2 class="a d1" style="color:var(--ink)">{title}</h2>{c}<span class="chip a d3">{chip}</span>{n}</div>'''

def _tip_scene(tag, icon, title, note):
    n = f'<p class="note a d4">{note}</p>' if note else ''
    return f'''<span class="tag a">{tag}</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true">{_icon(icon)}</svg>
<div class="col"><h2 class="a d2" style="font-size:10cqw">{title}</h2>{n}</div>'''

CAT_HEAD = (f'<g transform="translate(150 170)"><path d="M-30 -18l6-34 22 20ZM30 -18l-6-34-22 20Z" fill="#E39B5B" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle r="36" fill="#E39B5B" stroke="{INK}" stroke-width="5"/><circle cx="-13" cy="-4" r="5" fill="{INK}"/><circle cx="13" cy="-4" r="5" fill="{INK}"/>'
            f'<path d="M-4 10l4 4 4-4" stroke="{INK}" stroke-width="3" fill="none"/></g>')

def _tox_scene(title, note):
    n = f'<p class="note a d4">{note}</p>' if note else ''
    if title.startswith('Niet giftig'):
        art = CAT_HEAD + f'<path class="tick" style="--cd:1s" d="M190 80l20 20 46-52" stroke="#1E7A3C" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return f'''<span class="tag a">Huisdieren</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true" style="width:66cqw">{art}</svg>
<div class="col"><h2 class="a d2" style="font-size:11cqw;color:var(--leaf)">{title}</h2>{n}</div>'''
    return f'''<span class="tag a">Let op</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true" style="width:72cqw"><g transform="translate(-50 0)">{CAT_HEAD}</g><g class="a d2">{ghs(214,110,1.05,SKULL)}</g></svg>
<div class="col"><h2 class="a d2" style="font-size:10cqw">{title}</h2>{n}</div>'''

MOLS = {'benzeen': ('Benzeen', 'C₆H₆'), 'tolueen': ('Tolueen', 'C₇H₈'), 'xyleen': ('Xyleen', 'C₈H₁₀'),
        'ethylbenzeen': ('Ethylbenzeen', 'C₈H₁₀'), 'formaldehyde': ('Formaldehyde', 'CH₂O'),
        'tce': ('Trichloorethyleen', 'C₂HCl₃'), 'ammoniak': ('Ammoniak', 'NH₃')}

def _mol_icon(k):
    R = '#D8263A'
    if k in ('benzeen', 'tolueen', 'xyleen', 'ethylbenzeen'):
        sub = {'benzeen': '', 'tolueen': f'<path d="M0 -26V-44" stroke="{R}" stroke-width="4"/>',
               'xyleen': f'<path d="M0 -26V-44M0 26V44" stroke="{R}" stroke-width="4"/>',
               'ethylbenzeen': f'<path d="M0 -26V-42L16 -52" stroke="{R}" stroke-width="4" fill="none"/>'}[k]
        return f'<svg viewBox="-56 -56 112 112" aria-hidden="true">{benzene(0, 0, 26)}{sub}</svg>'
    if k == 'formaldehyde':
        return f'<svg viewBox="-60 -64 120 110" aria-hidden="true">{formaldehyde(0, 0)}</svg>'
    if k == 'ammoniak':
        return (f'<svg viewBox="-56 -56 112 112" aria-hidden="true"><text x="-12" y="4" class="mol">N</text>'
                f'<path d="M-14 6l-20 18M14 6l20 18M0 -16V-32" stroke="{R}" stroke-width="4"/><text x="-48" y="42" class="mol">H</text><text x="30" y="42" class="mol">H</text><text x="-8" y="-36" class="mol">H</text></svg>')
    return f'<svg viewBox="-56 -56 112 112" aria-hidden="true"><text x="0" y="8" text-anchor="middle" class="mol" style="font-size:26px">Cl</text><path d="M-30 -30l60 60M30 -30l-60 60" stroke="{R}" stroke-width="3" opacity=".35"/></svg>'

def _air_scene(p):
    a = p.get('air')
    if not a:
        return f'''<span class="tag a">Luchtfilter</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true" style="width:56cqw"><g class="a d1"><circle cx="130" cy="104" r="62" fill="#FFFDF6" stroke="{INK}" stroke-width="10"/><path d="M174 150l58 58" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><text x="130" y="128" text-anchor="middle" style="font:800 70px var(--display)" fill="{INK}">?</text></g></svg>
<div class="col"><h2 class="a d2" style="font-size:11cqw">Niet onderzocht</h2><p class="note a d4">geen labotest gevonden voor deze plant</p><div class="need a d5">Verluchten doet het meeste werk</div></div>'''
    keys, src = a
    n = len(keys)
    fs = 5.8 if n > 4 else 7.4
    rows = ''.join(f'<div class="mrow a d{min(1+i,6)}">{_mol_icon(k)}<b style="font-size:{fs}cqw">{MOLS[k][0]}</b><span>{MOLS[k][1]}</span></div>' for i, k in enumerate(keys))
    return f'''<span class="tag a">Luchtfilter</span>
<div class="col" style="gap:{2 if n > 4 else 3}cqw"><h2 class="a" style="font-size:9cqw">Haalt in de test uit de lucht</h2>
<div class="mlist" style="--rh:{11 if n > 4 else 14}cqw">{rows}</div>
<div class="need a d6" style="font-size:5.4cqw">gemeten in een afgesloten testkast<small>in huis doet verluchten veel meer</small></div>
<p class="src a d6">{src}</p></div>'''

def build_new(p):
    leaf = p['propleaf']
    scenes = [dict(dur=5600, bg='#2E9E4F', dark=True, html=f'''<span class="tag a">Plantenfiche</span>
<svg class="art" viewBox="{p.get('introvb','0 0 300 335')}" aria-hidden="true" style="width:80cqw">{p['art']()}</svg>
<div class="col"><h2 class="a d3" style="font-size:{p.get('h2size',12)}cqw">{p['sci']}</h2><p class="note a d4" style="font-size:10cqw;color:var(--pot)">{p['common']}</p></div>''')]
    scenes.append(dict(dur=5600, bg='#FFF6C2', html=_light_scene(*p['light'])))
    scenes.append(dict(dur=6200, bg='#E3ECFF', html=_water_scene(*p['water'])))
    tipbg = ['#E6F6E3', '#F4EEFF', '#FFE7E9']
    for i, t in enumerate(p['tips']):
        scenes.append(dict(dur=5400, bg=tipbg[i % 3], html=_tip_scene(*t)))
    if p.get('prop'):
        kind, title, note = p['prop']
        scenes.append(dict(dur=6200, bg='#E6F6E3', html=f'''<span class="tag a">Vermeerderen</span>
<svg class="art" viewBox="0 0 300 240" aria-hidden="true">{_prop(kind, leaf)}</svg>
<div class="col"><h2 class="a d3" style="font-size:11cqw">{title}</h2><p class="note a d4">{note}</p></div>'''))
    scenes.append(dict(dur=8400 if p.get('air') else 5400, bg='#FFFDF6', html=_air_scene(p)))
    if p.get('tox'):
        scenes.append(dict(dur=5400, bg='#FFFDF6', html=_tox_scene(*p['tox'])))
    scenes.append(dict(dur=6500, bg=INK, dark=True, html=f'''{recap(p['recap'])}
<p class="note a d6" style="color:var(--desk);font-size:8cqw">{p['sci']}</p>'''))
    page(p['slug'], f"{p['name']} in een minuutje",
         f"Geanimeerde explainer over de {p['name'].lower()} ({p['sci']}).", scenes)

def _pl(fill, L=40, W=14):
    return lambda x, y, s=1: _leaf(x, y, 0, L * s, W * s, fill)

Y, B, G, P, R, O = 'var(--sun)', '#AFC7F5', 'var(--leaf-lt)', '#CDB4F5', '#F59AA5', '#FFE24A'

NEW = [
  dict(slug='koffieplant', air=None, name='Koffieplant', common='de koffieplant', sci='Coffea arabica', art=koffie_art, propleaf=_pl('#2F8A4A'),
       light=('indirect', '', 'veel licht, geen felle middagzon'),
       water=('Licht vochtig', 'nooit laten uitdrogen', 'in de winter iets minder', None),
       tips=[('Lucht', 'nevel', 'Vochtige lucht', 'anders krijgt ze bruine puntjes'), ('Plaats', 'tocht', 'Warm en uit de tocht', 'liefst boven 15 °C'),
             ('Geduld', 'koffiebloem', 'Bloemen na een paar jaar', 'wit en geurig, daarna bessen')],
       tox=('Niet laten opeten', 'blad en bessen bevatten cafeïne'),
       recap=[('Licht', 'veel, geen felle zon', Y), ('Water', 'licht vochtig', B), ('Lucht', 'vochtig houden', '#8FD3D5'), ('Plaats', 'warm, geen tocht', G), ('Bloei', 'na een paar jaar', P), ('Kat', 'blad niet laten opeten', R)],
       spot=(3070, 470, 0.5), tagtxt='veel licht, geen felle zon', zone='fel'),
  dict(slug='geldboom', air=(['tolueen', 'xyleen', 'ethylbenzeen', 'benzeen'], 'RSC Advances, 2023'), name='Geldboom', common='de geldboom (jadeplant)', sci='Crassula ovata', art=geldboom_art, propleaf=_pl('#5E9E6A', 26, 14),
       light=('zon', 'Veel licht', 'een beetje zon mag'),
       water=('Weinig', 'laat de grond uitdrogen', 'in de winter ongeveer 1x per maand', 'maand'),
       tips=[('Winter', 'winter', 'Koel en droog in de winter', 'zo kan ze later bloeien')],
       prop=('blad', 'Blad of takje', 'eerst laten drogen, dan op de grond'),
       tox=('Giftig voor katten en honden', ''),
       recap=[('Licht', 'veel, wat zon', Y), ('Water', 'weinig, laten uitdrogen', B), ('Winter', 'koel en droog', '#8FD3D5'), ('Stekken', 'blad of takje', P), ('Kat', 'giftig', R), ('Type', 'vetplant', G)],
       spot=(1817, 480, 0.46), tagtxt='veel licht, wat zon', zone='zon'),
  dict(slug='watercastanje', air=(['formaldehyde'], 'Al Qassimi & Jung, 2022'), name='Watercastanje', common='de watercastanje (ook geldboom)', sci='Pachira aquatica', art=watercastanje_art, propleaf=_pl('#5DBB72'), h2size=11,
       light=('indirect', '', 'veel licht, geen felle middagzon'),
       water=('Matig', 'als de bovenlaag droog is', 'nooit water laten staan', None),
       tips=[('Plaats', 'tocht', 'Geen tocht', 'en niet tegen de verwarming'), ('Groei', 'draai', 'Draai de pot af en toe', 'dan groeit ze recht')],
       prop=('water', 'Stekken', 'een kopstek in water'),
       tox=('Niet giftig', 'veilig voor de kat'),
       recap=[('Licht', 'veel, geen felle zon', Y), ('Water', 'matig, nooit natte voeten', B), ('Plaats', 'geen tocht', G), ('Groei', 'pot af en toe draaien', '#8FD3D5'), ('Stekken', 'kopstek in water', P), ('Kat', 'niet giftig', O)],
       spot=(2660, 690, 0.84), tagtxt='veel licht, geen felle zon', zone='fel'),
  dict(slug='paradijsvogelplant', air=None, name='Paradijsvogelplant', common='de paradijsvogelplant', sci='Strelitzia', art=paradijsvogel_art, propleaf=_pl('#3E9E57', 50, 18), h2size=13,
       light=('zon', 'Zoveel licht als kan', 'zon mag, ook binnen'),
       water=('Regelmatig', 'als de bovenste cm droog is', 'in de winter minder', None),
       tips=[('Blad', 'scheur', 'Gescheurd blad is normaal', 'zo vangt ze minder wind'), ('Blad', 'stof', 'Afstoffen', 'grote bladeren vangen veel stof')],
       prop=('scheuren', 'Scheuren', 'bij het verpotten in de lente'),
       tox=('Licht giftig voor huisdieren', 'vooral zaden en bloemen'),
       recap=[('Licht', 'zoveel als kan', Y), ('Water', 'als de bovenste cm droog is', B), ('Blad', 'scheuren mag', G), ('Verzorging', 'afstoffen', P), ('Vermeerderen', 'scheuren', '#8FD3D5'), ('Kat', 'licht giftig', R)],
       spot=(2160, 690, 1.0), tagtxt='zoveel licht als kan', zone='zon'),
  dict(slug='vredeslelie', air=(['benzeen', 'formaldehyde', 'tce', 'xyleen', 'tolueen', 'ammoniak'], 'NASA 1989, Wolverton 1993'), name='Vredeslelie', common='de vredeslelie', sci='Spathiphyllum', art=vredeslelie_art, propleaf=_pl('#2F8A4A', 46, 12), h2size=12,
       light=('half', 'Halfschaduw', 'geen directe zon'),
       water=('Vochtig', 'hangt ze? dan heeft ze dorst', 'na water geven veert ze terug', None),
       tips=[('Bloei', 'bloem', 'Witte bloemen', 'knip uitgebloeide stelen weg'), ('Lucht', 'nevel', 'Houdt van vochtige lucht', 'anders bruine puntjes')],
       prop=('scheuren', 'Scheuren', 'bij het verpotten'),
       tox=('Giftig voor huisdieren', 'irriteert mond en keel'),
       recap=[('Licht', 'halfschaduw', Y), ('Water', 'vochtig, ze toont dorst', B), ('Bloei', 'witte bloemen', 'var(--paper)'), ('Lucht', 'vochtig', '#8FD3D5'), ('Vermeerderen', 'scheuren', P), ('Kat', 'giftig', R)],
       spot=(3350, 690, 0.64), tagtxt='halfschaduw', zone='schaduw'),
  dict(slug='pothos', air=(['benzeen', 'formaldehyde'], 'NASA, Wolverton'), name='Pothos', common='de pothos (drakenklimop)', sci='Epipremnum aureum', art=pothos_art, propleaf=lambda x, y, s=1: _heart(x, y - 34 * s, 0, 1.3 * s), h2size=11,
       light=('veel', '', 'hoe bonter, hoe meer licht ze wil'),
       water=('Als de bovenlaag droog is', 'liever te droog dan te nat', '', None),
       tips=[('Snoeien', 'top', 'Lange ranken inkorten', 'dan wordt ze voller')],
       prop=('water', 'Stekken', 'stukje rank met een knoop in water'),
       tox=('Giftig voor huisdieren', 'irriteert mond en keel'),
       recap=[('Licht', 'veel, indirect', Y), ('Water', 'liever te droog', B), ('Snoeien', 'ranken inkorten', G), ('Stekken', 'rank in water', P), ('Kat', 'giftig', R), ('Vorm', 'hangplant', '#8FD3D5')],
       spot=(2580, 300, 0.56), tagtxt='veel indirect licht', zone='fel', hang=True),
  dict(slug='siernetel', air=None, name='Siernetel', common='de siernetel (buntblad)', sci='Coleus scutellarioides', art=siernetel_art, propleaf=lambda x, y, s=1: _coleus(x, y, 0, 46 * s, 20 * s), h2size=10.5,
       light=('zon', 'Veel licht', 'wat zon geeft mooie kleuren'),
       water=('Vochtig', 'nooit laten uitdrogen', 'ze laat snel hangen bij dorst', None),
       tips=[('Snoeien', 'top', 'Toppen', 'en bloemaren wegknippen'), ('Winter', 'warm', 'Lastig in de winter', 'warm en licht houden')],
       prop=('water', 'Stekken', 'een topje wortelt snel in water'),
       tox=('Giftig voor katten en honden', ''),
       recap=[('Licht', 'veel, wat zon', Y), ('Water', 'vochtig houden', B), ('Snoeien', 'toppen', G), ('Winter', 'warm en licht', '#8FD3D5'), ('Stekken', 'topje in water', P), ('Kat', 'giftig', R)],
       spot=(1678, 545, 0.48), tagtxt='veel licht, wat zon', zone='zon'),
  dict(slug='zz-plant', air=(['benzeen', 'tolueen', 'ethylbenzeen', 'xyleen'], 'Sriprapat & Thiravetyan, 2013'), name='ZZ-plant', common='de ZZ-plant', sci='Zamioculcas zamiifolia', art=zz_art, propleaf=_pl('#2C7A45', 30, 11), h2size=10,
       light=('half', 'Weinig tot veel', 'maar geen felle zon'),
       water=('Zeer weinig', 'laat volledig uitdrogen', 'haar knollen slaan water op', None),
       tips=[('Blad', 'stof', 'Afstoffen', 'dan blijft het blad glanzen'), ('Groei', 'geduld', 'Groeit traag', 'dat is normaal')],
       prop=('blad', 'Blaadje stekken', 'in de grond, met veel geduld'),
       tox=('Giftig voor huisdieren', 'irriteert mond en keel'),
       recap=[('Licht', 'weinig tot veel', Y), ('Water', 'zeer weinig', B), ('Blad', 'afstoffen', G), ('Groei', 'traag', '#8FD3D5'), ('Stekken', 'blaadje, met geduld', P), ('Kat', 'giftig', R)],
       spot=(3440, 690, 0.48), tagtxt='weinig tot veel licht', zone='schaduw'),
  dict(slug='aloe-vera', air=(['formaldehyde'], 'Wolverton (NASA), 1993'), name='Aloë vera', common='de aloë vera', sci='Aloe vera', art=aloe_art, propleaf=_pl('#7FAF86', 46, 12), h2size=14,
       light=('zon', 'Volle zon', 'hoe meer licht, hoe compacter'),
       water=('Weinig', 'laat de grond uitdrogen', 'in de winter bijna niets', 'maand'),
       tips=[('Groei', 'draai', 'Draai de pot', 'anders groeit ze scheef naar het licht')],
       prop=('kindje', 'Kindjes', 'losmaken en apart oppotten'),
       tox=('Giftig voor katten en honden', 'vooral de schil'),
       recap=[('Licht', 'volle zon', Y), ('Water', 'weinig, laten uitdrogen', B), ('Winter', 'bijna geen water', '#8FD3D5'), ('Groei', 'pot af en toe draaien', G), ('Vermeerderen', 'kindjes', P), ('Kat', 'giftig', R)],
       spot=(1541, 610, 0.46), tagtxt='volle zon', zone='zon'),
  dict(slug='benjamin', air=(['formaldehyde', 'tolueen', 'xyleen'], 'NASA 1989, Wolverton 1993'), name='Benjamin', common='de benjamin (treurvijg)', sci='Ficus benjamina', art=benjamin_art, propleaf=_pl('#4F9A5C', 26, 9),
       light=('veel', '', 'geen felle middagzon'),
       water=('Matig', 'als de bovenlaag droog is', 'niet laten staan in water', None),
       tips=[('Plaats', 'verplaats', 'Niet verplaatsen', 'anders laat ze blad vallen'), ('Plaats', 'tocht', 'Geen tocht', 'ook niet bij de verwarming')],
       tox=('Giftig voor huisdieren', 'het melksap irriteert'),
       recap=[('Licht', 'veel, geen felle zon', Y), ('Water', 'als de bovenlaag droog is', B), ('Plaats', 'niet verplaatsen', G), ('Tocht', 'liever niet', '#8FD3D5'), ('Familie', 'een ficus', P), ('Kat', 'giftig', R)],
       spot=(2500, 690, 0.9), tagtxt='veel licht, geen tocht', zone='fel'),
  dict(slug='kokospalm', air=None, name='Kokospalm', common='de kokospalm', sci='Cocos nucifera', art=kokos_art, propleaf=_pl('#5FB070'),
       light=('zon', 'Zoveel licht als kan', 'zon mag'),
       water=('Licht vochtig', 'nooit uitdrogen, nooit drijven', '', None),
       tips=[('Lucht', 'warm', 'Warm en vochtig', 'minstens 18 °C, nevelen helpt'), ('Planten', 'noot', 'Laat de noot boven de grond', ''),
             ('Eerlijk', 'geduld', 'Binnen moeilijk', 'vaak maar enkele jaren')],
       tox=('Niet giftig', 'veilig voor de kat'),
       recap=[('Licht', 'zoveel als kan', Y), ('Water', 'licht vochtig', B), ('Lucht', 'warm en vochtig', '#8FD3D5'), ('Noot', 'boven de grond', '#E8C9A0'), ('Binnen', 'moeilijk', P), ('Kat', 'niet giftig', O)],
       spot=(1985, 690, 0.86), tagtxt='zoveel licht als kan', zone='zon'),
  dict(slug='vioolbladplant', air=None, name='Vioolbladplant', common='de vioolbladplant', sci='Ficus lyrata', art=viool_art, propleaf=_pl('#3E8F4F'), h2size=13,
       light=('veel', '', 'een beetje ochtendzon mag'),
       water=('Matig', 'als de bovenste 3 cm droog zijn', '', None),
       tips=[('Plaats', 'verplaats', 'Niet verplaatsen', 'ze houdt van vastigheid'), ('Plaats', 'verwarming', 'Niet bij de verwarming', 'en geen tocht'),
             ('Blad', 'stof', 'Afstoffen', 'grote bladeren, veel stof')],
       tox=('Giftig voor huisdieren', 'het melksap irriteert'),
       recap=[('Licht', 'veel, wat ochtendzon', Y), ('Water', 'bovenste 3 cm droog', B), ('Plaats', 'niet verplaatsen', G), ('Warmte', 'niet bij de verwarming', '#8FD3D5'), ('Blad', 'afstoffen', P), ('Kat', 'giftig', R)],
       spot=(2340, 690, 0.9), tagtxt='veel licht, vaste plek', zone='fel'),
  dict(slug='bananenplant', air=(['formaldehyde'], 'Wolverton (NASA)'), name='Bananenplant', common='de bananenplant', sci='Musa', art=banaan_art, propleaf=_pl('#7CC46A', 44, 16), h2size=15,
       light=('zon', 'Zoveel licht als kan', 'zon mag'),
       water=('Veel in de zomer', 'grond vochtig houden', 'in de winter veel minder', None),
       tips=[('Winter', 'winter', 'Blad sterft soms af', 'de stam leeft door, nieuw blad volgt'), ('Voeding', 'voeding', 'Veel voeding', 'elke week in de zomer')],
       prop=('kindje', 'Kindjes', 'uitlopers aan de voet'),
       tox=('Niet giftig', 'veilig voor de kat'),
       recap=[('Licht', 'zoveel als kan', Y), ('Water', 'veel in de zomer', B), ('Winter', 'minder water', '#8FD3D5'), ('Voeding', 'elke week, zomer', P), ('Vermeerderen', 'kindjes', G), ('Kat', 'niet giftig', O)],
       spot=(1405, 690, 0.96), tagtxt='zoveel licht als kan', zone='zon'),
  dict(slug='alocasia', air=None, name='Alocasia', common='de alocasia (olifantsoor)', sci='Alocasia', art=alocasia_art, propleaf=lambda x, y, s=1: _arrow(x, y - 4, 0, 46 * s, 20 * s, '#1F5A3A', sw=3), h2size=14,
       light=('indirect', '', 'veel licht, geen felle zon'),
       water=('Matig', 'als de bovenste 2 cm droog zijn', 'nooit water laten staan: de knol rot', None),
       tips=[('Lucht', 'warm', 'Warm en vochtig', 'minstens 18 °C, nevelen helpt'), ('Blad', 'geduld', 'Eén blad erbij, één eraf', 'normaal; in de winter rust ze'), ('Plaats', 'tocht', 'Geen tocht', '')],
       prop=('kindje', 'Knolletjes', 'aan de wortels, apart oppotten'),
       tox=('Giftig voor mens en dier', 'het sap irriteert mond en keel'),
       recap=[('Licht', 'veel, geen felle zon', Y), ('Water', 'matig, nooit natte voeten', B), ('Lucht', 'warm en vochtig', '#8FD3D5'), ('Blad', 'één erbij, één eraf', G), ('Vermeerderen', 'knolletjes', P), ('Kat', 'giftig', R)],
       spot=(2830, 690, 0.74), tagtxt='veel licht, warm, geen tocht', zone='fel'),
  dict(slug='pijlpuntplant', air=(['benzeen', 'tolueen'], 'Yoo e.a. 2006, Irga e.a. 2013'), name='Pijlpuntplant', common='de pijlpuntplant', sci='Syngonium podophyllum', art=syngonium_art, propleaf=lambda x, y, s=1: _arrow(x, y - 4, 0, 40 * s, 18 * s, '#9CCB72', vein='#5D9B4A', inner='#E3F2C4', sw=3), h2size=10,
       light=('veel', '', 'hoe lichter het blad, hoe meer licht'),
       water=('Als de bovenlaag droog is', 'liever te droog dan te nat', '', None),
       tips=[('Snoeien', 'top', 'Toppen', 'dan blijft hij compact'), ('Lucht', 'nevel', 'Houdt van vochtige lucht', '')],
       prop=('water', 'Stekken', 'stukje stengel met een knoop in water'),
       tox=('Giftig voor huisdieren', 'het sap irriteert'),
       recap=[('Licht', 'veel, indirect', Y), ('Water', 'liever te droog', B), ('Snoeien', 'toppen', G), ('Lucht', 'vochtig', '#8FD3D5'), ('Stekken', 'knoop in water', P), ('Kat', 'giftig', R)],
       spot=(2965, 690, 0.56), tagtxt='veel indirect licht', zone='fel'),
  dict(slug='gatenplant', air=None, name='Gatenplant', common='de gatenplant', sci='Monstera adansonii', art=gatenplant_art, propleaf=lambda x, y, s=1: _holeleaf(x, y, 0, 46 * s, 20 * s), h2size=12,
       light=('indirect', '', 'veel licht, geen felle zon'),
       water=('Matig', 'als de bovenste 2 à 3 cm droog zijn', '', None),
       tips=[('Groei', 'geduld', 'Meer gaten met de jaren', 'en met genoeg licht'), ('Groei', 'draai', 'Klimt of hangt', 'geef een stok of laat hangen')],
       prop=('water', 'Stekken', 'stukje met een knoop en luchtwortel in water'),
       tox=('Giftig voor huisdieren', 'het sap irriteert'),
       recap=[('Licht', 'veel, geen felle zon', Y), ('Water', 'bovenste 2 à 3 cm droog', B), ('Groei', 'klimt of hangt', G), ('Gaten', 'met de jaren', '#8FD3D5'), ('Stekken', 'knoop in water', P), ('Kat', 'giftig', R)],
       spot=(3190, 470, 0.5), tagtxt='veel licht, geen felle zon', zone='fel'),
]

for _p in NEW:
    build_new(_p)

# ---------- de living loopt verder: groot raam en een rustige hoek ----------
ROOM_W = 3720

def serre_svg():
    I = INK
    WALL, OAK, OAKLINE = '#F6EFE2', '#EBCB9C', '#D2A774'
    gx0, gx1, y0, y1 = 1330, 3220, 92, 500
    CUR = 2250
    boards = ''.join(f'<path d="M{x} 560L{x + (x - 2200) * 0.12:.0f} 700" stroke="{OAKLINE}" stroke-width="3"/>' for x in range(1200, 3800, 110))
    panes = [gx0, 1590, 1850, 2110, 2380, 2650, 2935, gx1]
    mull = ''.join(f'<path d="M{x} {y0}V{y1}" stroke="{I}" stroke-width="7"/>' for x in panes[1:-1]) + f'<path d="M{gx0} 176H{gx1}" stroke="{I}" stroke-width="7"/>'
    roofs = ''
    for k, x in enumerate(range(gx0 - 40, gx1 + 40, 150)):
        h = 250 + (k * 53) % 90
        roofs += (f'<path d="M{x} {y1}V{h}l40-50h70l40 50V{y1}Z" fill="{["#C98B6E","#D9B79A","#B9A08A","#CFA48A"][k%4]}" stroke="{I}" stroke-width="4" opacity=".85"/>'
                  f'<rect x="{x+30}" y="{h+30}" width="24" height="32" fill="#9FD3F0" stroke="{I}" stroke-width="3" opacity=".8"/><rect x="{x+96}" y="{h+30}" width="24" height="32" fill="#9FD3F0" stroke="{I}" stroke-width="3" opacity=".8"/>')
    trees = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(1450, 330, 80, '#5E9E58'), (1510, 370, 56, '#6FAE6A'), (2520, 350, 70, '#5E9E58'), (2580, 390, 48, '#6FAE6A')])
    rain = ''.join(f'<path d="M{x} {y}l-8 22" stroke="#3E5F9E" stroke-width="4" stroke-linecap="round"/>' for x, y in [(gx0 + (k*97) % (gx1-gx0), y0 + 20 + (k*71) % 380) for k in range(40)])
    stars = ''.join(f'<circle cx="{gx0 + (k*131) % (gx1-gx0)}" cy="{y0 + 16 + (k*61) % 140}" r="2.4" fill="#FFFDF6"/>' for k in range(22))
    folds = ''.join(f'<path d="M{x} {y0-14}V{y1+6}" stroke="#E2D8C2" stroke-width="3"/>' for x in range(CUR + 18, gx1 + 10, 30))
    stool = lambda x: (f'<path d="M{x-44} 556H{x+44}V568H{x-44}Z" fill="#C98B5E" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
                       f'<path d="M{x-34} 568L{x-44} 690M{x+34} 568L{x+44} 690M{x} 568V690" stroke="{I}" stroke-width="7" stroke-linecap="round"/>'
                       f'<path d="M{x-34} 568L{x-44} 690M{x+34} 568L{x+44} 690M{x} 568V690" stroke="#C98B5E" stroke-width="3" stroke-linecap="round"/>')
    tag = lambda x, w, txt, col: (f'<rect x="{x}" y="14" width="{w}" height="44" rx="10" fill="#FFFDF6" stroke="{I}" stroke-width="3"/>'
                                  f'<text x="{x + w // 2}" y="46" text-anchor="middle" class="lbl" fill="{col}" style="font-size:30px">{txt}</text>')
    return f'''<!-- de living loopt verder -->
<rect x="1200" y="0" width="{ROOM_W-1200}" height="560" fill="{WALL}"/>
<path d="M1200 0H1236V560H1200Z" fill="#EDE2CF"/><path d="M1236 0V560" stroke="{I}" stroke-width="2" opacity=".25"/>
<rect class="sky" x="{gx0}" y="{y0}" width="{gx1-gx0}" height="{y1-y0}" fill="#BFE3FF"/>
<clipPath id="bigwin"><rect x="{gx0}" y="{y0}" width="{gx1-gx0}" height="{y1-y0}"/></clipPath>
<g clip-path="url(#bigwin)"><g class="stars" opacity="0">{stars}</g>{roofs}{trees}<g class="rain" opacity="0">{rain}</g></g>
<g opacity=".78"><rect x="{CUR}" y="{y0-14}" width="{gx1-CUR+12}" height="{y1-y0+20}" fill="#FFFDF6"/></g>{folds}
{mull}
<rect x="{gx0}" y="{y0}" width="{gx1-gx0}" height="{y1-y0}" fill="none" stroke="{I}" stroke-width="9" stroke-linejoin="round"/>
<path d="M{gx0-20} {y0-16}H{gx1+24}" stroke="{I}" stroke-width="6" stroke-linecap="round"/>
<path d="M{gx0-16} {y1}H{gx1+16}V{y1+16}H{gx0-16}Z" fill="#FFFDF6" stroke="{I}" stroke-width="5"/>
<!-- rustige hoek -->
<path d="M{gx1+40} 0H{ROOM_W}V560H{gx1+40}Z" fill="{I}" opacity=".13"/>
<path d="M{gx1+40} 0V560" stroke="{I}" stroke-width="2" stroke-dasharray="6 10" opacity=".35"/>
<circle class="lampglow" cx="3410" cy="250" r="120" fill="url(#glow)" opacity="0"/>
<path d="M3410 210V160H3450" stroke="{I}" stroke-width="5" fill="none"/><path d="M3382 250L3394 210H3426L3438 250Z" fill="#FFFDF6" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>
<!-- vloer -->
<rect x="1200" y="560" width="{ROOM_W-1200}" height="140" fill="{OAK}"/>{boards}
<path d="M{gx1+40} 560H{ROOM_W}V700H{gx1-20}Z" fill="{I}" opacity=".13"/>
<g class="beamwrap"><path class="beam" d="M{gx0} 560H{CUR}L{CUR+80} 700H{gx0+40}Z" fill="#FFE24A" opacity=".42"/></g>
<path d="M1200 560H{ROOM_W}" stroke="{I}" stroke-width="6"/>
<!-- dressoir -->
<path d="M2990 470H3250V560H2990Z" fill="#C98B5E" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>
<path d="M3120 478V552M3098 515H3110M3130 515H3142" stroke="{I}" stroke-width="4" stroke-linecap="round"/>
<path d="M3006 560V580M3234 560V580" stroke="{I}" stroke-width="8" stroke-linecap="round"/>
{plantentrap()}
{tag(1350, 160, 'volle zon', '#9A7400')}
{tag(2760, 290, 'fel, geen felle zon', I)}
{tag(3280, 190, 'halfschaduw', I)}
{kattenbak_achter()}
'''

# ---------- vintage plantentrap (smeedijzer, houten planken) ----------
def _spiral(cx, cy, r, turns=1.25, flip=1, start=0.0):
    pts = []
    n = 40
    for k in range(n + 1):
        u = k / n
        a = start + flip * u * turns * 2 * _m.pi
        rr = r * (1 - .78 * u)
        pts.append((cx + _m.cos(a) * rr, cy + _m.sin(a) * rr))
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def plantentrap():
    I, IRON, WOOD, BRASS = INK, '#2E3A30', '#B9824F', '#C9A23E'
    shelves = [(1474, 1608, 610), (1610, 1746, 545), (1748, 1886, 480)]
    posts = [(1480, 610), (1606, 610), (1614, 545), (1742, 545), (1752, 480), (1880, 480)]
    out = ''
    for x, y in posts:
        out += f'<path d="M{x} {y}V686" stroke="{I}" stroke-width="10" stroke-linecap="round"/><path d="M{x} {y}V686" stroke="{IRON}" stroke-width="5" stroke-linecap="round"/>'
    # krullen onder elke plank
    for (x0, x1, y) in shelves:
        mid = (x0 + x1) / 2
        for d, cx in ((1, x0 + 34), (-1, x1 - 34)):
            sp = _spiral(cx, y + 34, 22, 1.2, -d, _m.pi / 2 * (1 if d > 0 else 1))
            out += f'<path d="{sp}" stroke="{I}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="{sp}" stroke="{IRON}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        out += f'<path d="M{x0+8} {y+12}Q{mid} {y+30} {x1-8} {y+12}" stroke="{I}" stroke-width="8" fill="none"/><path d="M{x0+8} {y+12}Q{mid} {y+30} {x1-8} {y+12}" stroke="{IRON}" stroke-width="4" fill="none"/>'
    # onderste dwarsligger met ringen
    out += f'<path d="M1480 664H1880" stroke="{I}" stroke-width="9"/><path d="M1480 664H1880" stroke="{IRON}" stroke-width="4"/>'
    out += ''.join(f'<circle cx="{x}" cy="664" r="9" fill="none" stroke="{I}" stroke-width="6"/><circle cx="{x}" cy="664" r="9" fill="none" stroke="{BRASS}" stroke-width="2.5"/>' for x in (1543, 1678, 1814))
    # houten planken met een randje
    for (x0, x1, y) in shelves:
        out += (f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="13" rx="3" fill="{WOOD}" stroke="{I}" stroke-width="4"/>'
                f'<path d="M{x0+6} {y+4}H{x1-6}" stroke="#E2B988" stroke-width="2" opacity=".8"/>')
    # koperen bolvoetjes en knopjes
    out += ''.join(f'<circle cx="{x}" cy="688" r="7" fill="{BRASS}" stroke="{I}" stroke-width="3"/>' for x, _ in posts)
    out += ''.join(f'<circle cx="{x}" cy="{y-4}" r="5" fill="{BRASS}" stroke="{I}" stroke-width="2.5"/>' for x, y in ((1480, 610), (1880, 480)))
    return out

# ---------- kattenbak, helemaal achteraan ----------
KB = 3610
def kattenbak_achter():
    I = INK
    paws = ''.join(f'<g transform="translate({x} {y}) rotate(-80)" fill="{I}" opacity=".18"><ellipse rx="6" ry="5"/><circle cx="-7" cy="-7" r="2.4"/><circle cx="0" cy="-10" r="2.4"/><circle cx="7" cy="-7" r="2.4"/></g>' for x, y in [(3460, 652), (3496, 640), (3532, 656)])
    return (f'<rect x="{KB-96}" y="628" width="200" height="40" rx="12" fill="#9FC7B4" opacity=".55"/>{paws}'
            f'<path d="M{KB-70} 572H{KB+70}L{KB+64} 590H{KB-64}Z" fill="#7FA8C9" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="{KB}" cy="592" rx="64" ry="9" fill="#E8D9B8" stroke="{I}" stroke-width="3"/>'
            f'<g transform="translate({KB+86} 560) rotate(18)"><rect x="-10" y="-46" width="20" height="40" rx="4" fill="#F5C400" stroke="{I}" stroke-width="4"/><path d="M-16 -6h32l-4 34h-24Z" fill="#F5C400" stroke="{I}" stroke-width="4" stroke-linejoin="round"/><path d="M-8 2v18M0 2v18M8 2v18" stroke="{I}" stroke-width="2.5"/></g>')

def kattenbak_voor():
    I = INK
    sand = ''.join(f'<path d="M{KB+dx} 598l{2*sg} -4l{2*sg} 4Z" fill="#D8C79F" stroke="{I}" stroke-width="1.5" style="--dx:{sg*(16+k*9)}px"/>'
                   for k, (dx, sg) in enumerate([(-30, -1), (-16, -1), (-4, -1), (10, 1), (24, 1), (36, 1)]))
    stink = ''.join(f'<path d="M{KB-24+k*22} 520q-8-10 0-20t0-20" stroke="#8BAA4E" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(3))
    return (f'<g class="kbak" aria-hidden="true"><g class="sand">{sand}</g><g class="stink">{stink}</g>'
            f'<path d="M{KB-74} 596H{KB+74}L{KB+66} 634H{KB-66}Z" fill="#9CC0DD" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{KB-60} 610H{KB+60}" stroke="#FFFDF6" stroke-width="4" opacity=".6" stroke-linecap="round"/></g>')

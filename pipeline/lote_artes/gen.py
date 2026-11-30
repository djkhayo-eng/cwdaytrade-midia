"""Lote de 14 artes CW Trader (1080x1350): 7 de mentalidade/fé + 7 aulas no quadro branco.
Uso: python3 gen.py [@handle] [filtro]"""
import os, sys, math, random
from playwright.sync_api import sync_playwright
from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
HANDLE = sys.argv[1] if len(sys.argv) > 1 else "@cwdaytrade"
ONLY = sys.argv[2] if len(sys.argv) > 2 else ""
OUT = os.path.join(D, "out", HANDLE.strip("@")); os.makedirs(OUT, exist_ok=True)
FS = "file://" + D + "/node_modules/@fontsource"
PIPE = "file:///home/claude/cwdaytrade-midia/pipeline/fonts"

FONTS = f"""
@font-face{{font-family:Bebas;src:url({FS}/bebas-neue/files/bebas-neue-latin-400-normal.woff2)}}
@font-face{{font-family:Marker;src:url({FS}/permanent-marker/files/permanent-marker-latin-400-normal.woff2)}}
@font-face{{font-family:Hand;src:url({FS}/patrick-hand/files/patrick-hand-latin-400-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({FS}/caveat/files/caveat-latin-700-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:400;src:url({FS}/caveat/files/caveat-latin-400-normal.woff2)}}
@font-face{{font-family:Playfair;font-style:italic;src:url({FS}/playfair-display/files/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Playfair;font-style:normal;src:url({FS}/playfair-display/files/playfair-display-latin-400-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:600;src:url({PIPE}/montserrat-600.ttf)}}
@font-face{{font-family:Mont;font-weight:500;src:url({PIPE}/montserrat-500.ttf)}}
@font-face{{font-family:Mont;font-weight:800;src:url({PIPE}/montserrat-latin-800-normal.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:#000}}
.pg{{position:relative;width:1080px;height:1350px;overflow:hidden}}
"""


def page(css, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}{css}</style></head><body><div class='pg'>{body}</div></body></html>"


def bgurl(n): return f"file://{D}/bg/{n}.jpg"


# ------------------------------------------------------------------ mentalidade
def prahoje(bg, lines, y=44, size=86, shade=.34, hy=83):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:radial-gradient(ellipse 78% 34% at 50% {y}%,rgba(0,0,0,{shade + .22}),rgba(0,0,0,{shade}) 60%,rgba(0,0,0,{shade - .1}))}}
    .t{{position:absolute;left:110px;right:110px;top:{y}%;transform:translateY(-50%);text-align:center;font-family:Bebas;font-size:{size}px;line-height:1.06;color:#fff;letter-spacing:.6px;text-shadow:0 3px 22px rgba(0,0,0,.65)}}
    .h{{position:absolute;left:0;right:0;top:{hy}%;text-align:center;font-family:Mont;font-weight:600;font-size:23px;color:#fff;letter-spacing:.5px;opacity:.95;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
    """
    return page(css, f"<div class='sh'></div><div class='t'>{'<br>'.join(lines)}</div><div class='h'>{HANDLE}</div>")


def serif(bg):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.50),rgba(0,0,0,.30) 45%,rgba(0,0,0,.42))}}
    .t{{position:absolute;left:96px;right:96px;top:41%;transform:translateY(-50%);text-align:center;font-family:Playfair;color:#fff;font-size:74px;line-height:1.2;text-shadow:0 3px 26px rgba(0,0,0,.7)}}
    .t i{{display:block;margin-top:34px;font-size:88px;line-height:1.12;color:#ffe2a8}}
      .ln{{position:absolute;left:50%;top:64%;width:84px;height:2px;margin-left:-42px;background:rgba(255,255,255,.55)}}
    .h{{position:absolute;left:0;right:0;top:67%;text-align:center;font-family:Playfair;font-style:italic;font-size:30px;color:#fff;opacity:.95;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
    """
    return page(css, f"<div class='sh'></div><div class='t'>O processo é silencioso.<i>O resultado<br>fala por você.</i></div><div class='ln'></div><div class='h'>{HANDLE}</div>")


def caderno():
    rnd = random.Random(4)
    holes = "".join(f"<div class='ho' style='top:{58 + i * 56}px'></div><div class='ri' style='top:{50 + i * 56}px'></div>" for i in range(18))
    css = f"""
    .pg{{background:radial-gradient(ellipse 90% 70% at 22% 8%,#6b4526 0%,#3a2414 38%,#160d07 100%)}}
    .wood{{position:absolute;inset:0;background:repeating-linear-gradient(94deg,rgba(0,0,0,0) 0 22px,rgba(0,0,0,.13) 22px 24px,rgba(255,200,140,.03) 24px 60px);mix-blend-mode:multiply}}
    .lamp{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 44% at 20% 6%,rgba(255,186,96,.34),rgba(255,160,70,0) 70%)}}
    .paper{{position:absolute;left:120px;top:128px;width:850px;height:1060px;transform:rotate(-3.2deg);border-radius:10px 22px 22px 10px;
      background:linear-gradient(100deg,#e9dcc0 0%,#f3e8cf 18%,#f1e5ca 70%,#e2d3b3 100%);box-shadow:0 40px 70px rgba(0,0,0,.6),0 6px 14px rgba(0,0,0,.4),inset 0 0 90px rgba(140,100,50,.20)}}
    .rule{{position:absolute;left:92px;right:0;top:0;bottom:0;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 94px,rgba(70,90,130,.20) 94px 96px);border-radius:inherit}}
    .ho{{position:absolute;left:30px;width:26px;height:26px;border-radius:50%;background:#1a0f08;box-shadow:inset 0 3px 5px rgba(0,0,0,.9)}}
    .ri{{position:absolute;left:-26px;width:76px;height:20px;border-radius:12px;border:6px solid #9a9a9e;border-bottom-color:#55555a;border-right-color:transparent;box-shadow:0 3px 3px rgba(0,0,0,.35)}}
    .tx{{position:absolute;left:138px;right:54px;top:112px;font-family:Caveat;font-weight:700;font-size:86px;line-height:96px;color:#22242c;text-align:center;transform:rotate(-.4deg)}}
    .tx u{{text-decoration:none;background:linear-gradient(transparent 80%,rgba(200,40,40,.85) 80%,rgba(200,40,40,.85) 87%,transparent 87%)}}
    svg.dd{{position:absolute;left:130px;top:640px;width:660px;height:320px}}
    .h{{position:absolute;left:92px;right:0;bottom:36px;text-align:center;font-family:Caveat;font-weight:700;font-size:44px;color:#5a5348}}
    .pen{{position:absolute;left:900px;top:650px;width:34px;height:620px;transform:rotate(14deg);border-radius:16px 16px 6px 6px;background:linear-gradient(90deg,#0b0b0d,#3a3a40 45%,#0b0b0d);box-shadow:18px 22px 26px rgba(0,0,0,.55)}}
    .pen:before{{content:'';position:absolute;left:0;right:0;top:96px;height:16px;background:linear-gradient(90deg,#8a6a2a,#f0d48a,#8a6a2a)}}
    .pen:after{{content:'';position:absolute;left:5px;bottom:-46px;border-left:12px solid transparent;border-right:12px solid transparent;border-top:48px solid #c9a44c}}
    """
    # degraus: você de ontem -> hoje
    st = "M40,280 L160,280 L160,225 L290,225 L290,165 L420,165 L420,105 L560,105"
    body = f"""<div class='wood'></div><div class='lamp'></div>
    <div class='paper'><div class='rule'></div>{holes}
      <div class='tx'>Não é sobre ser<br>o melhor da sala.<br>É sobre ser melhor<br>que o <u>você de ontem</u>.</div>
      <svg class='dd' viewBox='0 0 660 320'><defs><filter id='w'><feTurbulence type='fractalNoise' baseFrequency='0.03' numOctaves='2' seed='5'/><feDisplacementMap in='SourceGraphic' scale='5'/></filter></defs>
        <g filter='url(#w)' fill='none' stroke='#2a2c36' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'>
          <path d='{st}'/><path d='M560,105 L560,32'/><path d='M560,34 L628,52 L560,74' fill='rgba(200,40,40,.85)' stroke='rgba(170,30,30,.95)'/>
          <circle cx='100' cy='222' r='15'/><path d='M100,238 L100,262 M100,262 L88,279 M100,262 L112,279 M100,246 L84,256 M100,246 L116,256'/>
          <circle cx='486' cy='46' r='15'/><path d='M486,62 L486,86 M486,86 L474,104 M486,86 L498,104 M486,70 L468,56 M486,70 L506,58'/>
        </g>
        <text x='100' y='314' font-family='Caveat' font-size='40' fill='#6a6258' text-anchor='middle'>ontem</text>
        <text x='486' y='142' font-family='Caveat' font-weight='700' font-size='42' fill='#b02a2a' text-anchor='middle'>hoje</text>
      </svg>
      <div class='h'>{HANDLE}</div>
    </div><div class='pen'></div>"""
    return page(css, body)


def notificacao(bg):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18),rgba(0,0,0,.05) 50%,rgba(0,0,0,.35))}}
    .hr{{position:absolute;left:0;right:0;top:150px;text-align:center;font-family:Mont;font-weight:500;font-size:248px;line-height:1;color:#fff;letter-spacing:-6px;text-shadow:0 6px 40px rgba(0,0,0,.45)}}
    .sub{{position:absolute;left:0;right:0;top:118px;text-align:center;font-family:Mont;font-weight:600;font-size:30px;color:rgba(255,255,255,.9);letter-spacing:1px}}
    .n{{position:absolute;left:70px;right:70px;top:560px;padding:36px 40px 40px 40px;border-radius:44px;background:rgba(236,240,250,.20);border:1.5px solid rgba(255,255,255,.34);box-shadow:0 24px 70px rgba(0,0,0,.5);backdrop-filter:blur(28px) saturate(1.3)}}
    .top{{display:flex;align-items:center;gap:22px;margin-bottom:20px}}
    .av{{width:84px;height:84px;border-radius:22px;background:linear-gradient(150deg,#fff6d8,#f2c659);display:flex;align-items:center;justify-content:center;font-family:Playfair;font-size:54px;color:#3a2a08}}
    .nm{{font-family:Mont;font-weight:800;font-size:40px;color:#fff;flex:1}}
    .ag{{font-family:Mont;font-weight:500;font-size:28px;color:rgba(255,255,255,.75)}}
    .ms{{font-family:Mont;font-weight:500;font-size:46px;line-height:1.32;color:#fff}}
    .ms b{{font-weight:800}}
    .h{{position:absolute;left:0;right:0;top:1218px;text-align:center;font-family:Mont;font-weight:600;font-size:23px;color:#fff;opacity:.92;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
    """
    body = f"""<div class='sh'></div><div class='sub'>BOM DIA</div><div class='hr'>05:00</div>
    <div class='n'><div class='top'><div class='av'>D</div><div class='nm'>Deus</div><div class='ag'>agora</div></div>
    <div class='ms'>Do que você não controla, cuido Eu.<br><b>Faça a sua parte.</b></div></div><div class='h'>{HANDLE}</div>"""
    return page(css, body)


def lista(bg):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.50),rgba(0,0,0,.18) 60%,rgba(0,0,0,.05))}}
    .t{{position:absolute;left:104px;top:392px;font-family:Bebas;font-size:92px;line-height:1.04;color:#fff;letter-spacing:.6px;text-shadow:0 3px 22px rgba(0,0,0,.7)}}
    .t .m{{color:rgba(255,255,255,.62)}}
    .t .gap{{height:26px}}
    .f{{position:absolute;left:104px;top:1062px;font-family:Bebas;font-size:56px;color:#fff;letter-spacing:.8px;text-shadow:0 3px 18px rgba(0,0,0,.7)}}
    .h{{position:absolute;left:104px;top:1172px;font-family:Mont;font-weight:600;font-size:23px;color:#fff;opacity:.95;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
    """
    body = f"""<div class='sh'></div><div class='t'><div class='m'>− PRESSA</div><div class='m'>− COMPARAÇÃO</div><div class='m'>− RECLAMAÇÃO</div><div class='gap'></div>
    <div>+ ORAÇÃO</div><div>+ PROCESSO</div><div>+ GRATIDÃO</div></div><div class='f'>BOM DIA. DEUS NO COMANDO.</div><div class='h'>{HANDLE}</div>"""
    return page(css, body)


# ------------------------------------------------------------------ quadro branco
INK, RED, GRN, BLU = "#1c1d22", "#d42a2a", "#17964a", "#1c4fd6"


def T(x, y, s, size=40, color=INK, anchor="start", font="Hand", rot=0, bold=1.1, ls=1.2):
    tr = f" transform='rotate({rot} {x} {y})'" if rot else ""
    return (f"<text x='{x}' y='{y}' font-family='{font}' font-size='{size}' fill='{color}' stroke='{color}' stroke-width='{bold}' "
            f"text-anchor='{anchor}' letter-spacing='{ls}'{tr}>{s}</text>")


def L(x1, y1, x2, y2, color=INK, w=4, dash=""):
    da = f" stroke-dasharray='{dash}'" if dash else ""
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{w}' stroke-linecap='round'{da}/>"


def P(d, color=INK, w=4, fill="none"):
    return f"<path d='{d}' stroke='{color}' stroke-width='{w}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round'/>"


def A(x1, y1, x2, y2, color=INK, w=3.5, head=16):
    ang = math.atan2(y2 - y1, x2 - x1)
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    return (L(x1, y1, x2, y2, color, w) + L(x2, y2, round(x2 + head * math.cos(a1), 1), round(y2 + head * math.sin(a1), 1), color, w)
            + L(x2, y2, round(x2 + head * math.cos(a2), 1), round(y2 + head * math.sin(a2), 1), color, w))


def O(cx, cy, rx, ry, color=RED, w=4, rot=-6):
    return f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' stroke='{color}' stroke-width='{w}' fill='none' transform='rotate({rot} {cx} {cy})'/>"


def NUM(x, y, n, color=RED, r=27):
    return O(x, y, r, r - 2, color, 4) + T(x, y + 14, str(n), 42, color, "middle", bold=1.4, ls=0)


class Chart:
    def __init__(self, x0, y0, w, h, pmin, pmax, n):
        self.x0, self.y0, self.w, self.h, self.pmin, self.pmax, self.n = x0, y0, w, h, pmin, pmax, n
        self.step = w / n; self.bw = self.step * 0.58

    def X(self, i): return round(self.x0 + self.step * (i + 0.5), 1)
    def Y(self, p): return round(self.y0 + self.h * (1 - (p - self.pmin) / (self.pmax - self.pmin)), 1)

    def candle(self, i, o, h, l, c):
        x = self.X(i); up = c >= o; col = "#22a85c" if up else "#e23a3a"
        yt, yb = self.Y(max(o, c)), self.Y(min(o, c))
        return (L(x, self.Y(h), x, self.Y(l), INK, 3.2)
                + f"<rect x='{round(x - self.bw / 2, 1)}' y='{yt}' width='{round(self.bw, 1)}' height='{max(4, round(yb - yt, 1))}' rx='2' fill='{col}' stroke='{INK}' stroke-width='2.6'/>")

    def series(self, closes, start, seed=1, wick=1.0, special=None):
        rnd = random.Random(seed); out = []; self.ohlc = []
        prev = start
        for i, c in enumerate(closes):
            o = prev
            if special and i in special: o, h, l, c = special[i]
            else:
                h = max(o, c) + rnd.uniform(0.3, 1.5) * wick; l = min(o, c) - rnd.uniform(0.3, 1.5) * wick
            self.ohlc.append((o, h, l, c)); out.append(self.candle(i, o, h, l, c)); prev = c
        return "".join(out)


def board(title_svg, draw_svg, text_svg, seed=3):
    css = """
    .pg{background:linear-gradient(135deg,#c4c8ce,#eef0f2 30%,#aeb3ba 60%,#d9dce0)}
    .bd{position:absolute;left:22px;top:22px;right:22px;bottom:84px;border-radius:6px;overflow:hidden;
      background:linear-gradient(118deg,#fdfdfc 0%,#f3f5f4 34%,#fafbfa 52%,#eef0ef 100%);box-shadow:inset 0 0 0 2px rgba(120,126,134,.5),inset 0 10px 40px rgba(60,70,80,.10)}
    .gl{position:absolute;inset:0;background:radial-gradient(ellipse 50% 22% at 76% 4%,rgba(255,255,255,.95),rgba(255,255,255,0) 70%),
      radial-gradient(ellipse 30% 18% at 12% 62%,rgba(120,135,150,.06),rgba(0,0,0,0) 70%),radial-gradient(ellipse 34% 12% at 70% 88%,rgba(120,135,150,.07),rgba(0,0,0,0) 70%),
      radial-gradient(ellipse 22% 10% at 40% 30%,rgba(130,140,150,.045),rgba(0,0,0,0) 70%)}
    .sc{position:absolute;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#8d939b 70%);box-shadow:0 1px 2px rgba(0,0,0,.5)}
    .tray{position:absolute;left:22px;right:22px;bottom:22px;height:62px;border-radius:0 0 8px 8px;background:linear-gradient(180deg,#8f959d,#c9cdd2 22%,#a3a8b0 70%,#70767e);box-shadow:inset 0 6px 8px rgba(0,0,0,.28)}
    .mk{position:absolute;bottom:14px;height:24px;width:150px;border-radius:5px;background:linear-gradient(180deg,#fafafa,#cfd2d6);box-shadow:0 5px 6px rgba(0,0,0,.4)}
    .mk i{position:absolute;right:-2px;top:-2px;bottom:-2px;width:46px;border-radius:5px}
    .mk b{position:absolute;left:14px;top:3px;bottom:3px;width:56px;border-radius:3px;opacity:.9}
    .er{position:absolute;bottom:13px;right:70px;width:170px;height:36px;border-radius:5px;background:linear-gradient(180deg,#2e3138 0 55%,#d8d8d2 55%);box-shadow:0 5px 6px rgba(0,0,0,.4)}
    svg{position:absolute;left:0;top:0}
    """
    mk = "".join(f"<div class='mk' style='left:{x}px'><b style='background:{c}'></b><i style='background:{c}'></i></div>" for x, c in ((90, "#1c1d22"), (270, "#d42a2a"), (450, "#17964a"), (630, "#1c4fd6")))
    sc = "".join(f"<div class='sc' style='left:{x}px;top:{y}px'></div>" for x, y in ((32, 32), (1032, 32), (32, 1244), (1032, 1244)))
    body = f"""<div class='bd'><div class='gl'></div></div>{sc}<div class='tray'>{mk}<div class='er'></div></div>
    <svg width='1080' height='1350' viewBox='0 0 1080 1350'><defs>
      <filter id='wob' x='-5%' y='-5%' width='110%' height='110%'><feTurbulence type='fractalNoise' baseFrequency='0.018' numOctaves='2' seed='{seed}'/><feDisplacementMap in='SourceGraphic' scale='6'/></filter>
      <filter id='wt' x='-5%' y='-5%' width='110%' height='110%'><feTurbulence type='fractalNoise' baseFrequency='0.03' numOctaves='1' seed='{seed + 4}'/><feDisplacementMap in='SourceGraphic' scale='2.2'/></filter>
    </defs><g opacity='.96'><g filter='url(#wob)'>{draw_svg}</g><g filter='url(#wt)'>{title_svg}{text_svg}</g></g></svg>"""
    return page(css, body)


def title(main, y=150, size=80, under=True, sub=None, color=INK):
    s = T(540, y, main, size, color, "middle", bold=2.4, ls=2.5)
    if sub: s += T(540, y + 62, sub, 40, RED, "middle", bold=1.0)
    return s


def sig(y=1218):
    return f"<text x='540' y='{y}' font-family='Caveat' font-weight='700' font-size='62' fill='{RED}' text-anchor='middle'>{HANDLE}</text>"


def sig_line(y=1234): return P(f"M380,{y} C460,{y + 9} 620,{y - 8} 706,{y + 3}", RED, 4)


def a1():
    ch = Chart(96, 290, 890, 520, 92, 128, 22)
    closes = [104, 110, 116, 119.4, 115, 109, 103.5, 100.8, 105, 111, 117, 119.8, 116, 110, 104, 100.6, 106, 112, 117.5, 119.5, 114, 108]
    sp = {3: (116, 121.2, 115.4, 119.4), 11: (117, 121.4, 116.3, 119.8), 19: (117.5, 121.0, 116.8, 119.5),
          7: (103.5, 104.2, 98.8, 100.8), 15: (104, 104.6, 98.7, 100.6)}
    d = ch.series(closes, 100.5, seed=2, wick=0.9, special=sp)
    yr, ys = ch.Y(121), ch.Y(99)
    d += f"<rect x='80' y='{yr - 13}' width='920' height='26' fill='{BLU}' opacity='.13'/><rect x='80' y='{ys - 13}' width='920' height='26' fill='{BLU}' opacity='.13'/>"
    d += L(80, yr, 1000, yr, BLU, 5) + L(80, ys, 1000, ys, BLU, 5)
    for i in (3, 11, 19): d += O(ch.X(i), ch.Y(120.6), 30, 26, RED)
    for i in (7, 15): d += O(ch.X(i), ch.Y(99.4), 30, 26, GRN)
    d += A(300, 262, ch.X(3) + 22, ch.Y(121.6) - 20, RED) + A(430, 884, ch.X(7) + 14, ch.Y(98.4) + 24, GRN)
    d += L(70, 938, 1010, 938, INK, 3)
    t = T(992, yr - 26, "RESISTÊNCIA", 44, RED, "end", bold=1.8) + T(992, ys + 58, "SUPORTE", 44, GRN, "end", bold=1.8)
    t += T(84, 256, "VENDEDORES APARECEM", 34, RED) + T(446, 902, "COMPRADORES APARECEM", 34, GRN)
    rows = ["É UMA REGIÃO, NÃO UMA LINHA EXATA.", "QUANTO MAIS TOQUES, MAIS RELEVANTE.", "ROMPEU? ESPERE O CANDLE FECHAR."]
    for k, r in enumerate(rows):
        y = 1008 + k * 66; d += NUM(112, y - 13, k + 1, BLU); t += T(160, y, r, 42, INK, bold=1.3)
    return board(title("SUPORTE E RESISTÊNCIA", 150, 80) , d + P("M150,176 C360,186 720,168 932,180", INK, 5) + sig_line(), t + sig(), seed=3)


def a2():
    ch = Chart(96, 300, 890, 520, 96, 130, 21)
    closes = [101, 104.5, 108, 109.4, 106, 103, 105.5, 108.4, 109.5, 107, 109, 113.2, 117.4, 115, 112.6, 110.9, 113, 117, 120.5, 123.5, 126.5]
    sp = {3: (108, 110.6, 107.4, 109.4), 8: (108.4, 110.5, 107.8, 109.5), 15: (112.6, 113.0, 109.6, 110.9)}
    d = ch.series(closes, 99, seed=5, wick=0.8, special=sp)
    yl = ch.Y(110.3)
    d += f"<rect x='80' y='{yl - 12}' width='920' height='24' fill='{BLU}' opacity='.13'/>" + L(80, yl, 1000, yl, BLU, 5)
    d += NUM(ch.X(11) - 6, ch.Y(118.5), 1) + NUM(ch.X(13) + 4, ch.Y(106.2), 2) + NUM(ch.X(18) - 44, ch.Y(126), 3)
    d += O(ch.X(15), ch.Y(110.6), 34, 30, GRN)
    d += A(ch.X(17) + 16, ch.Y(111.6), ch.X(20) + 14, ch.Y(120.4), GRN, 5, 20)
    d += L(70, 880, 1010, 880, INK, 3)
    t = T(90, yl - 24, "RESISTÊNCIA", 40, RED, bold=1.6) + T(1004, yl + 76, "VIROU SUPORTE", 36, GRN, "end", bold=1.5)
    rows = [("ROMPEU A RESISTÊNCIA.", INK), ("VOLTOU PARA TESTAR: É O PULLBACK.", INK), ("SEGUROU E SEGUIU A TENDÊNCIA.", INK)]
    for k, (r, c) in enumerate(rows):
        y = 950 + k * 66; d += NUM(112, y - 13, k + 1); t += T(160, y, r, 42, c, bold=1.3)
    t += T(540, 1150, "NÃO CORRA ATRÁS DO PREÇO. ESPERE O TESTE.", 40, RED, "middle", bold=1.5)
    return board(title("PULLBACK", 142, 96, sub="ROMPEU, VOLTOU, SEGUIU"), d + P("M330,222 C440,230 640,216 752,226", INK, 4) + sig_line(1238), t + sig(1222), seed=7)


def a3():
    d = ""; t = ""
    gx, rx_, bw = 304, 786, 124
    # alta
    d += L(gx, 420, gx, 990, INK, 6) + f"<rect x='{gx - bw / 2}' y='540' width='{bw}' height='310' rx='4' fill='#22a85c' stroke='{INK}' stroke-width='4.5'/>"
    # baixa
    d += L(rx_, 470, rx_, 1020, INK, 6) + f"<rect x='{rx_ - bw / 2}' y='610' width='{bw}' height='300' rx='4' fill='#e23a3a' stroke='{INK}' stroke-width='4.5'/>"
    t += T(gx, 356, "CANDLE DE ALTA", 46, GRN, "middle", bold=1.9) + T(rx_, 356, "CANDLE DE BAIXA", 46, RED, "middle", bold=1.9)
    # centro
    t += T(540, 440, "MÁXIMA", 42, INK, "middle", bold=1.5); d += A(462, 428, gx + 14, 422, INK) + A(620, 434, rx_ - 14, 468, INK)
    t += T(540, 1040, "MÍNIMA", 42, INK, "middle", bold=1.5); d += A(462, 1024, gx + 14, 992, INK) + A(620, 1028, rx_ - 14, 1022, INK)
    t += T(gx + 96, 553, "FECHAMENTO", 38, GRN, bold=1.4); d += A(gx + 90, 541, gx + bw / 2 + 6, 541, GRN)
    t += T(gx + 96, 863, "ABERTURA", 38, GRN, bold=1.4); d += A(gx + 90, 851, gx + bw / 2 + 6, 851, GRN)
    t += T(rx_ - 96, 623, "ABERTURA", 38, RED, "end", bold=1.4); d += A(rx_ - 90, 611, rx_ - bw / 2 - 6, 611, RED)
    t += T(rx_ - 96, 923, "FECHAMENTO", 38, RED, "end", bold=1.4); d += A(rx_ - 90, 911, rx_ - bw / 2 - 6, 911, RED)
    # corpo / pavio (lados de fora)
    d += P(f"M{gx - bw / 2 - 22},548 C{gx - bw / 2 - 44},560 {gx - bw / 2 - 44},680 {gx - bw / 2 - 58},695 C{gx - bw / 2 - 44},710 {gx - bw / 2 - 44},830 {gx - bw / 2 - 22},842", INK, 3.5)
    t += T(gx - bw / 2 - 70, 708, "CORPO", 38, INK, "end", bold=1.4)
    t += T(gx - bw / 2 - 30, 478, "PAVIO", 38, INK, "end", bold=1.4); d += A(gx - bw / 2 - 22, 468, gx - 12, 480, INK)
    d += P(f"M{rx_ + bw / 2 + 22},618 C{rx_ + bw / 2 + 44},630 {rx_ + bw / 2 + 44},745 {rx_ + bw / 2 + 58},760 C{rx_ + bw / 2 + 44},775 {rx_ + bw / 2 + 44},890 {rx_ + bw / 2 + 22},902", INK, 3.5)
    t += T(rx_ + bw / 2 + 68, 773, "CORPO", 38, INK, bold=1.4)
    t += T(rx_ + bw / 2 + 30, 978, "PAVIO", 38, INK, bold=1.4); d += A(rx_ + bw / 2 + 22, 968, rx_ + 12, 965, INK)
    d += L(70, 1076, 1010, 1076, INK, 3)
    t += T(540, 1128, "O PAVIO MOSTRA ATÉ ONDE O PREÇO FOI... E NÃO FICOU.", 37, INK, "middle", bold=1.3)
    return board(title("ANATOMIA DE UM CANDLE", 150, 80), d + P("M150,176 C360,186 720,168 932,180", INK, 5) + sig_line(1236), t + sig(1220), seed=11)


def a4():
    d = ""; t = ""
    rows = [("10%", "11%"), ("20%", "25%"), ("30%", "43%"), ("50%", "100%"), ("70%", "233%"), ("90%", "900%")]
    t += T(540, 268, "QUANTO VOCÊ PRECISA GANHAR", 44, INK, "middle", bold=1.4) + T(540, 320, "PARA VOLTAR AO ZERO?", 44, INK, "middle", bold=1.4)
    t += T(290, 420, "SE PERDER", 46, RED, "middle", bold=1.9) + T(790, 420, "PRECISA GANHAR", 46, GRN, "middle", bold=1.9)
    d += L(120, 444, 460, 444, RED, 4) + L(600, 444, 980, 444, GRN, 4)
    for k, (a, b) in enumerate(rows):
        y = 520 + k * 86
        t += T(290, y, "−" + a, 76, RED, "middle", bold=2.2, ls=1) + T(790, y, "+" + b, 76, GRN, "middle", bold=2.2, ls=1)
        d += A(430, y - 24, 640, y - 24, INK, 4, 20)
        if k < 5: d += L(110, y + 30, 970, y + 30, "#9aa0a8", 2, "3 14")
    d += O(540, 754, 440, 44, BLU, 5, rot=-1)
    d += L(70, 1012, 1010, 1012, INK, 3)
    t += T(540, 1072, "PROTEGER A BANCA VEM ANTES", 44, INK, "middle", bold=1.6) + T(540, 1122, "DE FAZER ELA CRESCER.", 44, INK, "middle", bold=1.6)
    return board(title("A MATEMÁTICA DO LOSS", 150, 84), d + P("M170,176 C360,186 720,168 912,180", INK, 5) + sig_line(1230), t + sig(1214), seed=13)


def a5():
    ch = Chart(96, 250, 470, 470, 94, 121, 11)
    closes = [100, 98.5, 101, 103.5, 102, 104.5, 104, 107, 110.5, 109.5, 113.5]
    d = ch.series(closes, 98, seed=9, wick=0.7)
    ye, ys_, ya = ch.Y(104), ch.Y(98), ch.Y(116)
    x0, x1 = ch.X(5) + 4, 800
    d = (f"<rect x='{x0}' y='{ya}' width='{x1 - x0}' height='{ye - ya}' fill='#22a85c' opacity='.20'/><rect x='{x0}' y='{ye}' width='{x1 - x0}' height='{ys_ - ye}' fill='#e23a3a' opacity='.22'/>" + d)
    d += L(x0, ye, x1, ye, INK, 4.5) + L(x0, ya, x1, ya, GRN, 4.5) + L(x0, ys_, x1, ys_, RED, 4.5)
    # chaves
    d += P(f"M{x1 + 14},{ya + 4} C{x1 + 34},{ya + 10} {x1 + 22},{(ya + ye) / 2 - 12} {x1 + 44},{(ya + ye) / 2} C{x1 + 22},{(ya + ye) / 2 + 12} {x1 + 34},{ye - 10} {x1 + 14},{ye - 4}", GRN, 4)
    d += P(f"M{x1 + 14},{ye + 4} C{x1 + 30},{ye + 8} {x1 + 22},{(ys_ + ye) / 2 - 8} {x1 + 40},{(ys_ + ye) / 2} C{x1 + 22},{(ys_ + ye) / 2 + 8} {x1 + 30},{ys_ - 8} {x1 + 14},{ys_ - 4}", RED, 4)
    t = T(x1 - 10, ya - 16, "ALVO", 40, GRN, "end", bold=1.6) + T(x1 - 10, ye - 14, "ENTRADA", 36, INK, "end", bold=1.4) + T(x1 - 10, ys_ + 46, "STOP", 40, RED, "end", bold=1.6)
    t += T(x1 + 56, (ya + ye) / 2 + 2, "BUSCO", 36, GRN, bold=1.4) + T(x1 + 56, (ya + ye) / 2 + 52, "2", 64, GRN, bold=2.2)
    t += T(x1 + 56, (ys_ + ye) / 2 + 0, "ARRISCO", 36, RED, bold=1.4) + T(x1 + 56, (ys_ + ye) / 2 + 52, "1", 64, RED, bold=2.2)
    d += L(70, 790, 1010, 790, INK, 3)
    t += T(540, 848, "EM 10 OPERAÇÕES, ACERTANDO SÓ 4:", 42, INK, "middle", bold=1.5)
    seq = [1, 0, 0, 1, 0, 1, 0, 0, 1, 0]
    for i, s in enumerate(seq):
        x = 128 + i * 84; c = GRN if s else RED
        d += f"<rect x='{x}' y='878' width='66' height='66' rx='8' fill='none' stroke='{c}' stroke-width='4'/>"
        d += (P(f"M{x + 14},{914} L{x + 28},{930} L{x + 54},{892}", GRN, 6) if s else P(f"M{x + 16},{894} L{x + 50},{928} M{x + 50},{894} L{x + 16},{928}", RED, 6))
    t += T(300, 1012, "4 GAINS × 2 = +8", 44, GRN, "middle", bold=1.6) + T(780, 1012, "6 STOPS × 1 = −6", 44, RED, "middle", bold=1.6)
    t += T(540, 1090, "SALDO: +2", 72, INK, "middle", bold=2.4)
    d += O(540, 1066, 190, 46, BLU, 5)
    t += T(540, 1150, "EXEMPLO MATEMÁTICO, SEM CUSTOS. NÃO É PROMESSA DE RESULTADO.", 25, "#5b6068", "middle", bold=.5, ls=.8)
    return board(title("RISCO x RETORNO", 138, 84, sub="A CONTA DO 1 PARA 2"), d + sig_line(1242), t + sig(1228), seed=17)


def a6():
    ch = Chart(96, 300, 890, 520, 96, 120, 20)
    closes = [102, 105, 108.4, 106, 103.5, 105.5, 108.2, 108.9, 106.5, 104.8, 107, 108.6, 109, 106.4, 104, 102.2, 103, 100.8, 99.6, 98.4]
    sp = {2: (105, 109.6, 104.6, 108.4), 7: (108.2, 109.7, 107.6, 108.9), 12: (108.6, 115.4, 108.0, 109.0)}
    d = ch.series(closes, 100, seed=4, wick=0.6, special=sp)
    yl = ch.Y(110)
    d = f"<rect x='80' y='{yl - 12}' width='920' height='24' fill='{BLU}' opacity='.13'/>" + d + L(80, yl, 1000, yl, BLU, 5)
    xk = ch.X(12)
    d += O(xk, ch.Y(112.6), 34, 78, RED, 5)
    d += A(xk - 170, ch.Y(117.6), xk - 32, ch.Y(115.2), RED) + A(xk + 170, ch.Y(113.6), xk + 30, ch.Y(109.4), INK)
    d += A(ch.X(14) + 10, ch.Y(109), ch.X(19), ch.Y(103), RED, 5, 20)
    d += L(70, 892, 1010, 892, INK, 3)
    t = T(90, yl - 24, "RESISTÊNCIA", 40, RED, bold=1.6)
    t += T(xk - 176, ch.Y(117.6) + 12, "O PAVIO PASSOU...", 36, RED, "end", bold=1.3)
    t += T(996, ch.Y(117.2), "...MAS O CANDLE", 34, INK, "end", bold=1.3) + T(996, ch.Y(117.2) + 40, "FECHOU ABAIXO", 34, INK, "end", bold=1.3)
    t += T(100, 812, "QUEM COMPROU NO IMPULSO", 32, RED, bold=1.2) + T(100, 850, "FICOU PRESO.", 32, RED, bold=1.2)
    t += T(540, 960, "ROMPIMENTO SE CONFIRMA", 46, INK, "middle", bold=1.7) + T(540, 1016, "NO FECHAMENTO, NÃO NO PAVIO.", 46, INK, "middle", bold=1.7)
    t += T(540, 1100, "CANDLE AINDA ABERTO NÃO É SINAL.", 40, RED, "middle", bold=1.5)
    return board(title("FALSO ROMPIMENTO", 142, 86, sub="A ARMADILHA DO PAVIO"), d + sig_line(1232), t + sig(1216), seed=19)


def a7():
    d = ""; t = ""
    items = ["QUAL É A TENDÊNCIA?", "ESTOU EM UMA REGIÃO DE PREÇO?", "ONDE FICA O MEU STOP?", "ONDE FICA O MEU ALVO?", "QUANTO ARRISCO NESSA OPERAÇÃO?", "TEM NOTÍCIA FORTE SAINDO AGORA?"]
    for k, it in enumerate(items):
        y = 372 + k * 104
        d += f"<rect x='104' y='{y - 46}' width='60' height='60' rx='6' fill='none' stroke='{INK}' stroke-width='4.5'/>"
        if k < 5: d += P(f"M114,{y - 18} L130,{y + 2} L174,{y - 58}", GRN, 8)
        t += T(196, y, it, 46, INK, bold=1.6)
        d += L(196, y + 26, 980, y + 26, "#9aa0a8", 2, "3 14")
    t += T(132, 372 + 5 * 104 - 2, "?", 50, RED, "middle", bold=2)
    d += f"<rect x='92' y='1000' width='896' height='150' rx='14' fill='rgba(212,42,42,.07)' stroke='{RED}' stroke-width='5'/>"
    t += T(540, 1058, "FALTOU UM ITEM?", 46, RED, "middle", bold=1.8) + T(540, 1118, "NÃO OPERAR TAMBÉM É OPERAR.", 52, INK, "middle", bold=2.1)
    return board(title("ANTES DE CLICAR", 146, 96, sub="CHECKLIST DO TRADE"), d + P("M270,224 C420,232 660,218 812,228", INK, 4) + sig_line(1236), t + sig(1220), seed=23)


ARTS = [
    ("01-pra-hoje-menos-pressa", lambda: prahoje("montanhas", ["PRA HOJE: MENOS PRESSA,", "MAIS DIREÇÃO.", "DEUS NÃO ATRASA,", "ELE PREPARA."], y=33, size=92, shade=.30, hy=47.5)),
    ("02-aula-suporte-resistencia", a1),
    ("03-pra-hoje-agradeca", lambda: prahoje("floresta", ["PRA HOJE: AGRADEÇA", "ANTES DE PEDIR.", "QUEM É GRATO NO POUCO", "ESTÁ PRONTO PARA O MUITO."], y=42, size=84, shade=.26, hy=80)),
    ("04-aula-pullback", a2),
    ("05-processo-silencioso", lambda: serif("bokeh")),
    ("06-aula-anatomia-candle", a3),
    ("07-caderno-voce-de-ontem", caderno),
    ("08-aula-matematica-do-loss", a4),
    ("09-notificacao-deus", lambda: notificacao("estrelas")),
    ("10-aula-risco-retorno", a5),
    ("11-menos-mais", lambda: lista("lua")),
    ("12-aula-falso-rompimento", a6),
    ("13-pra-hoje-faca", lambda: prahoje("estrada", ["PRA HOJE: FAÇA O QUE", "PRECISA SER FEITO.", "A VONTADE APARECE", "NO CAMINHO."], y=30, size=92, shade=.22, hy=44.5)),
    ("14-aula-checklist", a7),
]

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in ARTS:
            if ONLY and ONLY not in name: continue
            hp = os.path.join(D, "tmp.html"); open(hp, "w").write(fn())
            pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            png = os.path.join(OUT, name + ".png"); pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(os.path.join(OUT, name + ".jpg"), quality=93, optimize=True); os.remove(png)
            print(name)
        b.close()

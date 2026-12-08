"""Lote 2 de 14 artes CW Trader (1080x1350): 7 de mentalidade/fé + 7 aulas no quadro branco.
Usa os mesmos componentes do gen.py. Antes: python3 bg2.py
Uso: python3 gen2.py [@handle] [filtro]"""
import os, random
from playwright.sync_api import sync_playwright
from PIL import Image
import gen as g
from gen import page, bgurl, prahoje, T, L, P, A, O, NUM, Chart, board, title, sig, sig_line, INK, RED, GRN, BLU, HANDLE, ONLY, D

OUT = os.path.join(D, "out2", HANDLE.strip("@")); os.makedirs(OUT, exist_ok=True)
ORG = "#d9831a"
GRY = "#5b6068"


# ------------------------------------------------------------------ mentalidade
def serif2(bg, top, em, y=41, hy=67):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.40),rgba(0,0,0,.30) 45%,rgba(0,0,0,.45))}}
    .t{{position:absolute;left:90px;right:90px;top:{y}%;transform:translateY(-50%);text-align:center;font-family:Playfair;color:#fff;font-size:76px;line-height:1.2;text-shadow:0 3px 26px rgba(0,0,0,.75)}}
    .t i{{display:block;margin-top:30px;font-size:92px;line-height:1.12;color:#ffe2a8}}
    .ln{{position:absolute;left:50%;top:{hy - 3}%;width:84px;height:2px;margin-left:-42px;background:rgba(255,255,255,.55)}}
    .h{{position:absolute;left:0;right:0;top:{hy}%;text-align:center;font-family:Playfair;font-style:italic;font-size:30px;color:#fff;opacity:.95;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
    """
    return page(css, f"<div class='sh'></div><div class='t'>{top}<i>{em}</i></div><div class='ln'></div><div class='h'>{HANDLE}</div>")


def lembretes(bg):
    items = ["Agradecer", "Estudar o gráfico", "Respeitar o stop", "Descansar sem culpa"]
    rows = "".join(f"<div class='it'><span class='ck'></span>{x}</div>" for x in items)
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.22),rgba(0,0,0,.08) 45%,rgba(0,0,0,.40))}}
    .hr{{position:absolute;left:0;right:0;top:140px;text-align:center;font-family:Mont;font-weight:500;font-size:236px;line-height:1;color:#fff;letter-spacing:-6px;text-shadow:0 6px 40px rgba(0,0,0,.45)}}
    .sub{{position:absolute;left:0;right:0;top:108px;text-align:center;font-family:Mont;font-weight:600;font-size:30px;color:rgba(255,255,255,.92);letter-spacing:1px}}
    .n{{position:absolute;left:70px;right:70px;top:486px;padding:34px 40px 30px 40px;border-radius:44px;background:rgba(28,22,40,.42);border:1.5px solid rgba(255,255,255,.30);box-shadow:0 24px 70px rgba(0,0,0,.5);backdrop-filter:blur(28px) saturate(1.3)}}
    .top{{display:flex;align-items:center;gap:22px;margin-bottom:18px}}
    .av{{width:84px;height:84px;border-radius:22px;background:linear-gradient(150deg,#ffb25c,#ef6a2a);position:relative}}
    .av:before{{content:'';position:absolute;left:19px;top:22px;width:46px;height:8px;border-radius:4px;background:#fff;box-shadow:0 16px 0 #fff,0 32px 0 #fff}}
    .nm{{font-family:Mont;font-weight:800;font-size:40px;color:#fff;flex:1}}
    .ag{{font-family:Mont;font-weight:500;font-size:28px;color:rgba(255,255,255,.75)}}
    .it{{display:flex;align-items:center;gap:26px;font-family:Mont;font-weight:500;font-size:46px;color:#fff;padding:21px 0;border-top:1.5px solid rgba(255,255,255,.18)}}
    .ck{{width:44px;height:44px;border-radius:50%;border:3.5px solid rgba(255,255,255,.85);flex:none}}
    .h{{position:absolute;left:0;right:0;top:1218px;text-align:center;font-family:Mont;font-weight:600;font-size:23px;color:#fff;opacity:.92;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
    """
    body = f"""<div class='sh'></div><div class='sub'>BOM DIA</div><div class='hr'>06:00</div>
    <div class='n'><div class='top'><div class='av'></div><div class='nm'>Lembretes de hoje</div><div class='ag'>agora</div></div>{rows}</div><div class='h'>{HANDLE}</div>"""
    return page(css, body)


def caderno2():
    holes = "".join(f"<div class='ho' style='top:{58 + i * 56}px'></div><div class='ri' style='top:{50 + i * 56}px'></div>" for i in range(18))
    css = """
    .pg{background:radial-gradient(ellipse 90% 70% at 78% 6%,#3e4a5a 0%,#232b36 40%,#0c1016 100%)}
    .wood{position:absolute;inset:0;background:repeating-linear-gradient(86deg,rgba(0,0,0,0) 0 26px,rgba(0,0,0,.16) 26px 28px,rgba(180,210,255,.025) 28px 70px);mix-blend-mode:multiply}
    .lamp{position:absolute;inset:0;background:radial-gradient(ellipse 60% 44% at 80% 4%,rgba(255,214,150,.30),rgba(255,190,110,0) 70%)}
    .paper{position:absolute;left:112px;top:128px;width:850px;height:1060px;transform:rotate(2.6deg);border-radius:10px 22px 22px 10px;
      background:linear-gradient(100deg,#e6e2d6 0%,#f4f1e6 18%,#f2efe3 70%,#dfdacb 100%);box-shadow:0 40px 70px rgba(0,0,0,.65),0 6px 14px rgba(0,0,0,.4),inset 0 0 90px rgba(90,90,70,.16)}
    .rule{position:absolute;left:92px;right:0;top:0;bottom:0;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 94px,rgba(70,90,130,.20) 94px 96px);border-radius:inherit}
    .ho{position:absolute;left:30px;width:26px;height:26px;border-radius:50%;background:#0d1117;box-shadow:inset 0 3px 5px rgba(0,0,0,.9)}
    .ri{position:absolute;left:-26px;width:76px;height:20px;border-radius:12px;border:6px solid #9a9a9e;border-bottom-color:#55555a;border-right-color:transparent;box-shadow:0 3px 3px rgba(0,0,0,.35)}
    .tx{position:absolute;left:138px;right:54px;top:112px;font-family:Caveat;font-weight:700;font-size:92px;line-height:96px;color:#22242c;text-align:center;transform:rotate(-.4deg)}
    .tx u{text-decoration:none;background:linear-gradient(transparent 80%,rgba(28,79,214,.80) 80%,rgba(28,79,214,.80) 87%,transparent 87%)}
    svg.dd{position:absolute;left:120px;top:560px;width:700px;height:400px}
    .h{position:absolute;left:92px;right:0;bottom:36px;text-align:center;font-family:Caveat;font-weight:700;font-size:44px;color:#5a5348}
    .pen{position:absolute;left:66px;top:700px;width:34px;height:600px;transform:rotate(-13deg);border-radius:16px 16px 6px 6px;background:linear-gradient(90deg,#10254e,#3c63b8 45%,#10254e);box-shadow:-18px 22px 26px rgba(0,0,0,.55)}
    .pen:before{content:'';position:absolute;left:0;right:0;top:96px;height:16px;background:linear-gradient(90deg,#8a8a90,#f0f0f4,#8a8a90)}
    .pen:after{content:'';position:absolute;left:5px;bottom:-46px;border-left:12px solid transparent;border-right:12px solid transparent;border-top:48px solid #c9ccd4}
    """
    days = ["S", "T", "Q", "Q", "S", "S", "D"]
    cells = ""
    for r in range(3):
        for c in range(7):
            x, y = 40 + c * 90, 70 + r * 96
            cells += f"<rect x='{x}' y='{y}' width='66' height='66' rx='6'/>"
            if not (r == 2 and c >= 4):
                cells += f"<path d='M{x + 12},{y + 34} L{x + 28},{y + 52} L{x + 62},{y - 4}' stroke='#1c4fd6' stroke-width='7'/>"
    heads = "".join(f"<text x='{73 + c * 90}' y='52' font-family='Caveat' font-weight='700' font-size='42' fill='#6a6258' text-anchor='middle'>{dname}</text>" for c, dname in enumerate(days))
    body = f"""<div class='wood'></div><div class='lamp'></div>
    <div class='paper'><div class='rule'></div>{holes}
      <div class='tx'>Não precisa<br>ser perfeito.<br>Precisa ser<br><u>todo dia</u>.</div>
      <svg class='dd' viewBox='0 0 700 400'><defs><filter id='w'><feTurbulence type='fractalNoise' baseFrequency='0.03' numOctaves='2' seed='8'/><feDisplacementMap in='SourceGraphic' scale='4'/></filter></defs>
        {heads}
        <g filter='url(#w)' fill='none' stroke='#2a2c36' stroke-width='4.5' stroke-linecap='round' stroke-linejoin='round'>{cells}</g>
        <text x='350' y='392' font-family='Caveat' font-weight='700' font-size='46' fill='#1c4fd6' text-anchor='middle'>um dia de cada vez</text>
      </svg>
      <div class='h'>{HANDLE}</div>
    </div><div class='pen'></div>"""
    return page(css, body)


def lista2(bg):
    css = f"""
    .pg{{background:url({bgurl(bg)}) center/cover}}
    .sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.30) 55%,rgba(0,0,0,.40))}}
    .k{{position:absolute;left:104px;top:132px;font-family:Bebas;font-size:68px;line-height:1.06;color:rgba(255,255,255,.72);letter-spacing:.6px;text-shadow:0 3px 22px rgba(0,0,0,.7)}}
    .t{{position:absolute;left:104px;top:312px;font-family:Bebas;font-size:106px;line-height:1.1;color:#fff;letter-spacing:.8px;text-shadow:0 3px 22px rgba(0,0,0,.8)}}
    .t b{{font-weight:400;color:#ffcf7a;margin-right:26px}}
    .f{{position:absolute;left:104px;top:688px;font-family:Bebas;font-size:54px;color:#fff;letter-spacing:.8px;text-shadow:0 3px 18px rgba(0,0,0,.8)}}
    .h{{position:absolute;left:104px;top:772px;font-family:Mont;font-weight:600;font-size:23px;color:#fff;opacity:.95;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
    """
    body = f"""<div class='sh'></div><div class='k'>3 COISAS QUE NÃO<br>DEPENDEM DO MERCADO</div>
    <div class='t'><div><b>1</b>SUA DISCIPLINA</div><div><b>2</b>SUA PACIÊNCIA</div><div><b>3</b>SUA FÉ</div></div>
    <div class='f'>CUIDE DELAS PRIMEIRO.</div><div class='h'>{HANDLE}</div>"""
    return page(css, body)


# ------------------------------------------------------------------ quadro branco
def rules(rows, y0, d, t, color=RED, size=42, step=66):
    for k, r in enumerate(rows):
        y = y0 + k * step; d += NUM(112, y - 13, k + 1, color); t += T(160, y, r, size, INK, bold=1.3)
    return d, t


def zig(ch, piv, color=BLU):
    pts = []
    for i, kind in piv:
        o, h, l, c = ch.ohlc[i]
        pts.append((ch.X(i), ch.Y(h) - 6 if kind == "T" else ch.Y(l) + 6))
    return P("M" + " L".join(f"{x},{y}" for x, y in pts), color, 4)


def b1():
    d = ""; t = ""
    # alta
    ch = Chart(90, 300, 600, 250, 97, 123, 15)
    cl = [101, 104, 107.5, 105.5, 103.6, 106.5, 110, 113, 110.6, 108.6, 111.5, 115, 118.4, 116.6, 119.6]
    d += ch.series(cl, 99.4, seed=3, wick=0.45)
    piv = [(0, "F"), (2, "T"), (4, "F"), (7, "T"), (9, "F"), (12, "T")]
    d += zig(ch, piv)
    for n, i in enumerate((2, 7, 12)): t += T(ch.X(i), ch.Y(ch.ohlc[i][1]) - 18, f"T{n + 1}", 34, INK, "middle", bold=1.4)
    for n, i in enumerate((4, 9)): t += T(ch.X(i), ch.Y(ch.ohlc[i][2]) + 42, f"F{n + 1}", 34, GRN, "middle", bold=1.4)
    t += T(90, 268, "TENDÊNCIA DE ALTA", 44, GRN, bold=1.8)
    t += T(724, 400, "TOPOS E FUNDOS", 38, INK, bold=1.4) + T(724, 448, "CADA VEZ", 38, INK, bold=1.4) + T(724, 500, "MAIS ALTOS", 46, GRN, bold=1.9)
    d += A(952, 502, 998, 452, GRN, 5, 20)
    d += L(70, 596, 1010, 596, "#9aa0a8", 2, "3 14")
    # baixa
    ch2 = Chart(90, 680, 600, 250, 97, 123, 15)
    cl2 = [119, 116, 112.5, 114.5, 116.4, 113.5, 110, 107, 109.4, 111.4, 108.5, 105, 101.6, 103.4, 100.4]
    d += ch2.series(cl2, 120.6, seed=6, wick=0.45)
    piv2 = [(0, "T"), (2, "F"), (4, "T"), (7, "F"), (9, "T"), (12, "F")]
    d += zig(ch2, piv2)
    for n, i in enumerate((4, 9)): t += T(ch2.X(i), ch2.Y(ch2.ohlc[i][1]) - 18, f"T{n + 1}", 34, RED, "middle", bold=1.4)
    for n, i in enumerate((2, 7, 12)): t += T(ch2.X(i), ch2.Y(ch2.ohlc[i][2]) + 42, f"F{n + 1}", 34, INK, "middle", bold=1.4)
    t += T(90, 648, "TENDÊNCIA DE BAIXA", 44, RED, bold=1.8)
    t += T(724, 780, "TOPOS E FUNDOS", 38, INK, bold=1.4) + T(724, 828, "CADA VEZ", 38, INK, bold=1.4) + T(724, 880, "MAIS BAIXOS", 46, RED, bold=1.9)
    d += A(902, 788, 962, 826, RED, 5, 20)
    d += L(70, 980, 1010, 980, INK, 3)
    t += T(540, 1046, "SEM TOPO E FUNDO NOVOS?", 46, INK, "middle", bold=1.7) + T(540, 1104, "O MERCADO ESTÁ LATERAL. ESPERE.", 46, BLU, "middle", bold=1.7)
    return board(title("TENDÊNCIA", 146, 96, sub="LEIA OS TOPOS E OS FUNDOS"), d + P("M330,224 C440,232 640,218 752,228", INK, 4) + sig_line(1236), t + sig(1220), seed=29)


def b2():
    ch = Chart(96, 290, 890, 520, 95, 125, 24)
    cl = [101, 103, 102, 105, 107.5, 106.5, 109, 112, 111, 114, 116.5, 115.5, 118, 120, 118.5, 116, 117, 113.5, 110.5, 111.5, 108, 105.5, 106.5, 103]
    d = ch.series(cl, 99, seed=12, wick=0.6)
    n = 6; hist = [99] * n + cl
    ma = [sum(hist[i + 1:i + 1 + n]) / n for i in range(len(cl))]
    pts = [(ch.X(i), ch.Y(m)) for i, m in enumerate(ma)]
    d += P("M" + " L".join(f"{x},{y}" for x, y in pts), BLU, 6.5)
    cross = next(i for i in range(8, len(cl)) if cl[i] < ma[i])
    d += O(ch.X(cross) - 6, ch.Y(ma[cross]) + 2, 46, 40, RED, 4.5)
    t = T(96, 282, "PREÇO ACIMA DA MÉDIA", 36, GRN, bold=1.4) + T(96, 326, "FORÇA COMPRADORA", 36, GRN, bold=1.4)
    t += T(990, 730, "PREÇO ABAIXO DA MÉDIA", 36, RED, "end", bold=1.4) + T(990, 774, "FORÇA VENDEDORA", 36, RED, "end", bold=1.4)
    xl, yl = ch.X(8), ch.Y(ma[8])
    t += T(xl + 30, yl + 150, "MÉDIA MÓVEL", 40, BLU, "middle", bold=1.6)
    d += A(xl + 20, yl + 112, xl + 6, yl + 18, BLU)
    t += T(ch.X(cross) + 60, ch.Y(ma[cross]) - 20, "CRUZOU", 34, RED, bold=1.4)
    d += L(70, 880, 1010, 880, INK, 3)
    d, t = rules(["É A MÉDIA DOS ÚLTIMOS FECHAMENTOS.", "INCLINADA PRA CIMA: TENDÊNCIA DE ALTA.", "ELA ATRASA: CONFIRMA, NÃO PREVÊ."], 950, d, t, BLU)
    t += T(540, 1150, "É UM FILTRO DE DIREÇÃO, NÃO UM SINAL MÁGICO.", 40, RED, "middle", bold=1.5)
    return board(title("MÉDIA MÓVEL", 142, 96, sub="A TENDÊNCIA EM UMA LINHA"), d + P("M330,222 C440,230 640,216 752,226", INK, 4) + sig_line(1238), t + sig(1222), seed=31)


def b3():
    d = ""; t = ""
    t += T(540, 268, "10 STOPS SEGUIDOS ACONTECEM.", 44, INK, "middle", bold=1.4) + T(540, 320, "QUANTO SOBRA DA BANCA?", 44, INK, "middle", bold=1.4)
    t += T(206, 416, "RISCO POR", 34, INK, "middle", bold=1.3) + T(206, 452, "OPERAÇÃO", 34, INK, "middle", bold=1.3)
    t += T(620, 440, "O QUE SOBRA DEPOIS DE 10 STOPS", 34, INK, "middle", bold=1.3)
    d += L(110, 474, 300, 474, INK, 4) + L(350, 474, 980, 474, INK, 4)
    rows = [("1%", 0.99, GRN), ("2%", 0.98, GRN), ("5%", 0.95, ORG), ("10%", 0.90, RED)]
    for k, (r, f, c) in enumerate(rows):
        y = 566 + k * 104; rem = f ** 10; wfull = 440
        t += T(206, y, r, 80, INK, "middle", bold=2.3, ls=1)
        d += f"<rect x='350' y='{y - 58}' width='{wfull}' height='66' rx='6' fill='none' stroke='{INK}' stroke-width='4'/>"
        d += f"<rect x='350' y='{y - 58}' width='{round(wfull * rem, 1)}' height='66' rx='6' fill='{c}' opacity='.55' stroke='{INK}' stroke-width='4'/>"
        t += T(986, y, f"{round(rem * 100)}%", 76, c, "end", bold=2.2, ls=1)
        if k < 3: d += L(110, y + 32, 980, y + 32, "#9aa0a8", 2, "3 14")
    d += L(70, 940, 1010, 940, INK, 3)
    t += T(540, 1004, "BANCA DE R$ 1.000: 1% = R$ 10 POR OPERAÇÃO.", 40, BLU, "middle", bold=1.4)
    t += T(540, 1076, "RISCO PEQUENO MANTÉM VOCÊ NO JOGO.", 50, INK, "middle", bold=2.0)
    d += P("M150,1098 C360,1108 720,1090 932,1102", RED, 5)
    t += T(540, 1150, "EXEMPLO MATEMÁTICO. NÃO É PROMESSA DE RESULTADO.", 25, GRY, "middle", bold=.5, ls=.8)
    return board(title("A REGRA DO 1%", 150, 88), d + P("M250,176 C400,186 680,168 832,180", INK, 5) + sig_line(1236), t + sig(1222), seed=37)


def b4():
    ch = Chart(96, 262, 890, 520, 96, 124, 20)
    cl = [106.4, 109, 111.5, 113.4, 112, 110, 108, 106, 104.9, 106.8, 108.6, 109.4, 109, 110.8, 113.2, 115.6, 114.6, 117, 119.4, 121.2]
    sp = {8: (106, 106.5, 103.5, 104.9), 12: (109.4, 109.9, 105.2, 109)}
    d = ch.series(cl, 104.4, seed=14, wick=0.5, special=sp)
    ye, yc, yt = ch.Y(108.6), ch.Y(106.1), ch.Y(102.6)
    x10 = ch.X(10) - 26
    d += L(x10, ye, ch.X(14), ye, INK, 4.5) + L(x10, yc, ch.X(14), yc, RED, 4.5, "14 12") + L(90, yt, 1000, yt, GRN, 5)
    d += O(ch.X(8), ch.Y(104.2), 34, 34, GRN, 4.5)
    xw, yw = ch.X(12), ch.Y(105.7)
    d += P(f"M{xw - 15},{yw - 13} L{xw + 15},{yw + 13} M{xw + 15},{yw - 13} L{xw - 15},{yw + 13}", RED, 7)
    t = T(96, 268, "A MESMA ENTRADA, DOIS STOPS:", 40, INK, bold=1.4)
    t += T(ch.X(14) + 16, ye + 10, "ENTRADA", 36, INK, bold=1.4) + T(ch.X(14) + 16, yc + 16, "STOP CURTO", 36, RED, bold=1.4)
    t += T(96, yt + 50, "STOP TÉCNICO", 42, GRN, bold=1.7) + T(96, yt + 92, "ABAIXO DO ÚLTIMO FUNDO", 34, GRN, bold=1.3)
    t += T(996, yt + 50, "O PAVIO PEGOU O STOP CURTO", 32, RED, "end", bold=1.2) + T(996, yt + 90, "E O PREÇO SEGUIU SEM VOCÊ.", 32, RED, "end", bold=1.2)
    d += A(xw + 28, yt + 16, xw + 10, yw + 24, RED)
    d += L(70, 880, 1010, 880, INK, 3)
    d, t = rules(["O STOP FICA ONDE A IDEIA DEIXA DE VALER.", "ABAIXO DO FUNDO, NÃO NO MEIO DO RUÍDO.", "STOP LONGE? DIMINUA A MÃO, NÃO O STOP."], 950, d, t, RED, 41)
    t += T(540, 1150, "SEM STOP DEFINIDO, NÃO TEM ENTRADA.", 40, RED, "middle", bold=1.5)
    return board(title("ONDE COLOCAR O STOP", 150, 82), d + P("M150,176 C360,186 720,168 932,180", INK, 5) + sig_line(1238), t + sig(1222), seed=41)


def b5():
    d = ""; t = ""
    specs = [
        ("DIÁRIO", "A DIREÇÃO", "PRA ONDE O MERCADO VAI?", [101, 103.5, 102.5, 105.5, 108, 107, 110, 112.5, 111.5, 114.5, 113.2, 112], 99.5, (97, 118), 21),
        ("60 MINUTOS", "A REGIÃO", "ONDE VALE A PENA OLHAR?", [117.4, 116.2, 116.8, 115, 113.6, 114.2, 112.4, 111, 111.6, 110.4, 111, 111.8], 118.2, (108, 120), 22),
        ("5 MINUTOS", "A ENTRADA", "QUAL É O GATILHO?", [110.9, 110.5, 110.8, 110.4, 110.7, 110.5, 110.9, 110.7, 111.1, 111.7, 112.5, 112.8], 111.2, (109.6, 113.4), 23),
    ]
    for k, (nm, role, q, cl, st, rng_, seed) in enumerate(specs):
        y0 = 268 + k * 250
        ch = Chart(96, y0, 420, 190, rng_[0], rng_[1], 12)
        d += f"<rect x='84' y='{y0 - 14}' width='444' height='218' rx='10' fill='none' stroke='{INK}' stroke-width='3.5'/>"
        w = (rng_[1] - rng_[0]) / 26
        if k == 1:
            ys_ = ch.Y(110.1); d += f"<rect x='90' y='{ys_ - 9}' width='432' height='18' fill='{BLU}' opacity='.14'/>" + L(90, ys_, 522, ys_, BLU, 4)
        if k == 2:
            ys_ = ch.Y(110.95); d += L(90, ys_, 522, ys_, BLU, 3.5, "10 10")
        d += ch.series(cl, st, seed=seed, wick=0.45 * w * 1.6)
        if k < 2:
            xa, xb = ch.X(9) - 16, ch.X(11) + 18
            lo = min(x[2] for x in ch.ohlc[9:]); hi = max(x[1] for x in ch.ohlc[9:])
            d += f"<rect x='{xa}' y='{ch.Y(hi) - 10}' width='{xb - xa}' height='{ch.Y(lo) - ch.Y(hi) + 20}' rx='6' fill='none' stroke='{BLU}' stroke-width='4' stroke-dasharray='10 8'/>"
            xc = round((xa + xb) / 2)
            d += A(xc, y0 + 207, xc, y0 + 233, BLU, 4.5, 13)
            t += T(xc - 18, y0 + 231, "ZOOM", 27, BLU, "end", bold=1.0)
        if k == 2:
            d += O(ch.X(10), ch.Y(112.0), 30, 44, GRN, 4.5)
        t += T(570, y0 + 46, nm, 58, BLU, bold=2.2, ls=1.5) + T(570, y0 + 106, role, 50, INK, bold=1.9) + T(570, y0 + 160, q, 33, GRY, bold=1.0)
        t += T(980, y0 + 46, str(k + 1), 62, RED, "end", bold=2.2)
    d += L(70, 1010, 1010, 1010, INK, 3)
    t += T(540, 1072, "COMECE PELO TEMPO MAIOR.", 48, INK, "middle", bold=1.9) + T(540, 1130, "É ELE QUE MOSTRA O CONTEXTO.", 44, RED, "middle", bold=1.6)
    return board(title("TEMPOS GRÁFICOS", 146, 92, sub="DO MAIOR PARA O MENOR"), d + P("M330,224 C440,232 640,218 752,228", INK, 4) + sig_line(1240), t + sig(1224), seed=43)


def b6():
    ch = Chart(96, 300, 890, 500, 96, 132, 22)
    cl = [100.5, 101.5, 101, 102.5, 104, 103.5, 106, 108.5, 111, 110, 113.5, 117, 120.5, 124, 126.6, 125.4, 121, 117.5, 119, 114.5, 111, 108]
    sp = {14: (124, 128.6, 123.4, 126.6)}
    d = ch.series(cl, 100, seed=16, wick=0.6, special=sp)
    q = lambda s: "“" + s + "”"
    t = T(ch.X(1) - 20, ch.Y(96.6), q("VOU ESPERAR..."), 36, INK, bold=1.3)
    t += T(ch.X(5) - 20, ch.Y(113.4), q("TÁ SUBINDO..."), 36, INK, bold=1.3)
    t += T(96, ch.Y(127.6), "“NÃO POSSO FICAR", 38, RED, bold=1.5) + T(96, ch.Y(127.6) + 46, "DE FORA!”", 38, RED, bold=1.5)
    d += A(ch.X(8) + 20, ch.Y(128.4), ch.X(13) + 18, ch.Y(128.2), RED, 4)
    d += O(ch.X(14), ch.Y(126), 36, 52, RED, 5)
    t += T(ch.X(14), ch.Y(131.4), "ENTROU AQUI", 34, RED, "middle", bold=1.4)
    t += T(996, ch.Y(104.6), "“POR QUE", 36, INK, "end", bold=1.3) + T(996, ch.Y(104.6) + 42, "EU ENTREI?”", 36, INK, "end", bold=1.3)
    d += A(ch.X(20) + 30, ch.Y(122), ch.X(21) + 32, ch.Y(111.6), RED, 5, 20)
    d += L(70, 868, 1010, 868, INK, 3)
    t += T(540, 934, "FOMO = MEDO DE FICAR DE FORA", 52, RED, "middle", bold=2.1)
    d, t = rules(["SEM PLANO ANTES DA ALTA? NÃO ENTRE NO TOPO.", "PERDEU O MOVIMENTO? ESPERE A PRÓXIMA REGIÃO."], 1010, d, t, BLU, 38)
    t += T(540, 1150, "O MERCADO ABRE DE NOVO AMANHÃ.", 42, INK, "middle", bold=1.6)
    return board(title("FOMO", 150, 110, sub="A ENTRADA QUE NASCE DA PRESSA"), d + sig_line(1240), t + sig(1224), seed=47)


def b7():
    d = ""; t = ""
    X = lambda i: 170 + i * 100
    Y = lambda v: 326 - v * 50
    d += L(120, Y(0), 990, Y(0), INK, 4) + L(120, Y(-3), 990, Y(-3), BLU, 4, "14 12")
    t += T(126, Y(0) - 14, "ZERO", 32, INK, bold=1.2)
    t += T(986, Y(-3) - 14, "LIMITE DO DIA: 3 STOPS", 36, BLU, "end", bold=1.5)
    base = [(0, 0), (1, -1), (2, -2), (3, -3)]
    d += P("M" + " L".join(f"{X(i)},{Y(v)}" for i, v in base), INK, 6)
    red = [(3, -3), (4, -4), (5, -3.4), (6, -5.4), (7, -7.4), (8, -9.4)]
    d += P("M" + " L".join(f"{X(i)},{Y(v)}" for i, v in red), RED, 6)
    for i, v in base[1:] + red[1:]:
        c = INK if i <= 3 else RED
        d += f"<circle cx='{X(i)}' cy='{Y(v)}' r='10' fill='{c}'/>"
    d += L(X(3), Y(-3) + 0, X(3), Y(-3), GRN, 6)
    d += O(X(3), Y(-3), 30, 30, GRN, 5)
    t += T(X(3) - 30, Y(-3) + 74, "PAROU AQUI:", 38, GRN, "end", bold=1.6) + T(X(3) - 30, Y(-3) + 116, "DIA ENCERRADO", 38, GRN, "end", bold=1.6)
    t += T(X(8) - 36, Y(-9.4) + 8, "CONTINUOU PRA RECUPERAR", 34, RED, "end", bold=1.3)
    t += T(996, Y(-4.3), "“SÓ MAIS UMA...”", 36, RED, "end", bold=1.3)
    for i in range(1, 9): t += T(X(i), Y(0) - 16, str(i), 30, GRY, "middle", bold=.8)
    t += T(X(8) + 10, Y(0) + 40, "OPERAÇÕES", 28, GRY, "end", bold=.8)
    d += L(70, 880, 1010, 880, INK, 3)
    d, t = rules(["DEFINA O LIMITE ANTES DE ABRIR O GRÁFICO.", "BATEU O LIMITE? FECHA A PLATAFORMA.", "AMANHÃ TEM MERCADO DE NOVO."], 950, d, t, BLU, 41)
    t += T(540, 1150, "O DIA RUIM ACABA. A BANCA CONTINUA.", 42, RED, "middle", bold=1.6)
    return board(title("STOP DO DIA", 142, 96, sub="O LIMITE QUE PROTEGE A SEMANA"), d + P("M330,222 C440,230 640,216 752,226", INK, 4) + sig_line(1240), t + sig(1224), seed=53)


ARTS = [
    ("01-pra-hoje-simples-bem-feito", lambda: prahoje("mar", ["PRA HOJE: FAÇA O SIMPLES", "BEM FEITO.", "CONSTÂNCIA VALE MAIS", "QUE INTENSIDADE."], y=30, size=92, shade=.26, hy=45)),
    ("02-aula-tendencia", b1),
    ("03-pra-hoje-cuide-do-que-planta", lambda: prahoje("colinas", ["PRA HOJE: CUIDE", "DO QUE VOCÊ PLANTA.", "A COLHEITA TEM", "O TEMPO DELA."], y=26, size=96, shade=.30, hy=41.5)),
    ("04-aula-media-movel", b2),
    ("05-pra-hoje-descanse", lambda: prahoje("lago", ["PRA HOJE: DESCANSE", "SEM CULPA.", "ATÉ DEUS DESCANSOU", "NO SÉTIMO DIA."], y=27, size=96, shade=.20, hy=42.5)),
    ("06-aula-regra-do-1", b3),
    ("07-paciencia-forma-de-fe", lambda: serif2("raios", "A paciência também é", "uma forma de fé.", y=50, hy=66)),
    ("08-aula-onde-colocar-o-stop", b4),
    ("09-lembretes-de-hoje", lambda: lembretes("dunas")),
    ("10-aula-tempos-graficos", b5),
    ("11-caderno-todo-dia", caderno2),
    ("12-aula-fomo", b6),
    ("13-tres-coisas", lambda: lista2("cidade")),
    ("14-aula-stop-do-dia", b7),
]

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, fn in ARTS:
            if ONLY and ONLY not in name: continue
            hp = os.path.join(D, "tmp2.html"); open(hp, "w").write(fn())
            pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            png = os.path.join(OUT, name + ".png"); pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(os.path.join(OUT, name + ".jpg"), quality=93, optimize=True); os.remove(png)
            print(name)
        b.close()

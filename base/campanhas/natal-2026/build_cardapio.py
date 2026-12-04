import random
from playwright.sync_api import sync_playwright

FONTS = "/usr/share/fonts/truetype/google-fonts/ofl"

MENU = [
    ("Porco", "🐖", [
        ("Paleta e Pernil c/ couro", "89,90", "kg"),
        ("Paleta e Pernil s/ couro", "89,90", "kg"),
        ("Costela", "89,90", "kg"),
        ("Lombo", "89,90", "kg"),
        ("Lombo com Abacaxi", "99,90", "kg"),
        ("Copa Lombo", "89,90", "kg"),
    ]),
    ("Leitão", "🍖", [
        ("Pernil", "99,90", "kg"),
        ("Paleta", "99,90", "kg"),
        ("Leitão inteiro", "99,90", "kg"),
        ("½ e ¼ Leitão", "99,90", "kg"),
        ("Costela c/ carré", "99,90", "kg"),
        ("Costela", "99,90", "kg"),
    ]),
    ("Bovino", "🥩", [
        ("Costela", "84,90", "kg"),
        ("Cupim", "120,00", "kg"),
        ("Maminha", "98,00", "kg"),
    ]),
    ("Ave Natalina", "🍗", [
        ("Ave Natalina", "250,00", "pç"),
        ("Chester", "320,00", "pç"),
        ("Peru", "350,00", "pç"),
    ]),
    ("Carneiro", "🐑", [
        ("Paleta e Pernil", "129,00", "kg"),
    ]),
    ("Acompanhamentos", "🥗", [
        ("Maionese c/ ou s/ cheiro", "39,90", "kg"),
        ("Farofa Especial", "15,00", "un"),
        ("Lasanha Bolonhesa", "65,00", "kg"),
    ]),
]


def sparkles(w, h, n, seed):
    random.seed(seed)
    out = []
    for _ in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h)
        r = random.uniform(1, 3.2)
        o = random.uniform(.25, .9)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#F2A93C" opacity="{o:.2f}"/>')
    return "".join(out)


def lights(w, y0, sag, n):
    # string of Christmas lights across the top
    pts, bulbs = [], []
    cols = ["#C81522", "#F2A93C", "#E8631C", "#FFFFFF"]
    for i in range(n + 1):
        t = i / n
        x = t * w
        y = y0 + sag * 4 * t * (1 - t)
        pts.append(f"{x:.0f},{y:.0f}")
        if 0 < i < n:
            c = cols[i % 4]
            bulbs.append(
                f'<circle cx="{x:.0f}" cy="{y+14:.0f}" r="22" fill="{c}" opacity=".25" filter="url(#blur)"/>'
                f'<ellipse cx="{x:.0f}" cy="{y+14:.0f}" rx="7" ry="10" fill="{c}"/>')
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="#3a2a1a" stroke-width="3"/>'
            + "".join(bulbs))


def card(name, icon, items, big):
    rows = "".join(
        f'<div class="row"><span class="item">{it}</span><span class="dots"></span>'
        f'<span class="price"><small>R$</small>{p}<em>/{u}</em></span></div>'
        for it, p, u in items)
    return (f'<div class="card {"big" if big else ""}"><div class="tag"><span class="ic">{icon}</span>{name}</div>'
            + (f'<div class="rows">{rows}</div>' + ('<div class="note">🔥 Peça já o seu pelo WhatsApp!</div>' if len(items)==1 else '') + '</div>'))


def html(w, h, mode):
    story = mode == "story"
    s = 0.92 if story else 0.66  # type scale
    cards = "".join(card(n, i, it, len(it) > 3) for n, i, it in MENU)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;background:#121212;font-family:Montserrat,sans-serif;color:#fff;position:relative}}
.bg{{position:absolute;inset:0;
 background:
  radial-gradient(ellipse 70% 30% at 50% 6%, rgba(200,21,34,.55), transparent 70%),
  radial-gradient(ellipse 60% 25% at 100% 100%, rgba(232,99,28,.35), transparent 70%),
  radial-gradient(ellipse 60% 25% at 0% 100%, rgba(200,21,34,.40), transparent 70%),
  linear-gradient(#170d0d,#121212 30%,#121212 75%,#1a0c0c)}}
svg.deco{{position:absolute;inset:0}}
.wrap{{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;
 padding:{120 if story else 66}px {54*s if story else 48}px {50*s}px}}
.kicker{{font-family:'Archivo Black';letter-spacing:{8*s}px;font-size:{24*s}px;color:#F2A93C;
 border:2px solid #F2A93C;padding:{8*s}px {22*s}px;border-radius:40px}}
h1{{font-family:Anton;text-transform:uppercase;line-height:1.02;text-align:center;
 font-size:{150*s}px;margin-top:{18*s}px;
 background:linear-gradient(#FFE2A6,#F2A93C 45%,#E8631C);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 6px 0 #7a0c14) drop-shadow(0 10px 24px rgba(0,0,0,.6))}}
h1 span{{display:block;font-size:{190*s}px}}
.sub{{font-family:Montserrat;font-style:italic;font-weight:600;font-size:{34*s}px;color:#fff;margin-top:{10*s}px}}
.sub b{{color:#F2A93C}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:{24*s}px;width:100%;margin-top:{40*s}px}}
.card{{background:linear-gradient(#211616,#191212);border:2px solid rgba(242,169,60,.55);border-radius:{20*s}px;
 padding:{50*s}px {22*s}px {18*s}px;position:relative;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
.tag{{position:absolute;top:{-26*s}px;left:{18*s}px;background:#C81522;color:#fff;font-family:'Archivo Black';
 text-transform:uppercase;font-size:{26*s}px;padding:{9*s}px {20*s}px {9*s}px {14*s}px;border-radius:{12*s}px;
 border:2px solid #F2A93C;box-shadow:0 4px 0 #7a0c14;white-space:nowrap}}
.ic{{margin-right:{8*s}px}}
.row{{display:flex;align-items:baseline;padding:{7*s}px 0}}
.row+.row{{border-top:1px solid rgba(255,255,255,.06)}}
.item{{font-weight:600;font-size:{25*s}px;white-space:nowrap}}
.dots{{flex:1;border-bottom:2px dotted rgba(242,169,60,.45);margin:0 {8*s}px;transform:translateY(-{6*s}px)}}
.price{{font-family:Anton;font-size:{36*s}px;color:#F2A93C;white-space:nowrap;letter-spacing:.5px}}
.price small{{font-size:.55em;margin-right:3px;color:#fff}}
.price em{{font-style:normal;font-family:Montserrat;font-weight:700;font-size:.5em;color:#E8631C;margin-left:2px}}
.note{{margin-top:{18*s}px;text-align:center;font-weight:800;font-style:italic;font-size:{24*s}px;color:#FFE2A6;background:rgba(200,21,34,.25);border:1px dashed rgba(242,169,60,.6);border-radius:{14*s}px;padding:{14*s}px}}
.res{{margin-top:auto;width:100%;background:linear-gradient(90deg,#C81522,#E8631C);border-radius:{24*s}px;
 padding:{24*s}px {30*s}px;display:flex;align-items:center;justify-content:space-between;
 border:3px solid #F2A93C;box-shadow:0 8px 0 #7a0c14}}
.res .l{{font-family:Anton;text-transform:uppercase;font-size:{58*s}px;line-height:1}}
.res .l small{{display:block;font-family:Montserrat;font-weight:700;font-size:{22*s}px;letter-spacing:2px;color:#FFE2A6;margin-bottom:{10*s}px}}
.res .r{{text-align:right;font-family:'Archivo Black';font-size:{34*s}px;line-height:1.35}}
.res .r span{{font-family:Montserrat;font-weight:700;font-size:{19*s}px;color:#FFE2A6;margin-right:8px}}
.foot{{margin-top:{26*s}px;text-align:center}}
.foot .msg{{font-style:italic;font-weight:700;font-size:{30*s}px}}
.foot .msg b{{color:#F2A93C}}
.foot .brand{{margin-top:{14*s}px;font-family:Anton;font-size:{40*s}px;letter-spacing:2px;text-transform:uppercase}}
.foot .brand i{{font-style:normal;color:#C81522}}
.foot .addr{{font-size:{19*s}px;font-weight:600;color:#bbb;margin-top:4px}}
</style></head><body>
<div class="bg"></div>
<svg class="deco" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
 <defs><filter id="blur"><feGaussianBlur stdDeviation="8"/></filter></defs>
 {sparkles(w, h, 140 if story else 100, 7)}
 {lights(w, -10, 70 if story else 50, 14)}
</svg>
<div class="wrap">
 <div class="kicker">★ MERCADÃO DE CARNES ★</div>
 <h1>Cardápio<span>de Natal</span></h1>
 <div class="sub">Sabor e tradição <b>na sua ceia</b> 🎄</div>
 <div class="grid">{cards}</div>
 <div class="res">
  <div class="l"><small>FAÇA SUA RESERVA</small>Até 23/12</div>
  <div class="r"><div><span>WHATS</span>(41) 99527-1572</div><div><span>LOJA</span>(41) 3335-5489</div></div>
 </div>
 <div class="foot">
  <div class="msg">Garanta já o seu para um <b>Natal ainda mais especial!</b> ❤️</div>
  <div class="brand"><i>●</i> Mercadão de Carnes <i>●</i></div>
  <div class="addr">Al. Princesa Izabel, 2883 · Bigorrilho · Curitiba · @mercadaodecarnes83</div>
 </div>
</div></body></html>"""


with sync_playwright() as p:
    b = p.chromium.launch()
    for mode, w, h in [("story", 1080, 1920), ("feed", 1080, 1350)]:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        pg.set_content(html(w, h, mode))
        pg.wait_for_timeout(600)
        pg.screenshot(path=f"/home/claude/natal/Cardapio_Natal_{mode}.png")
        pg.close()
    b.close()
print("ok")

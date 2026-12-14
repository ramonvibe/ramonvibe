"""Gera assets/banner-dark.svg e assets/banner-light.svg. Uso: python3 tools/banner.py tools/fonts assets
Fontes: Inter recortada pelo Google Fonts (parâmetro text=) só com as letras do banner; ao mudar o texto, baixe de novo."""
import base64, math, pathlib, sys

fonts = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

def face(weight, name):
    b64 = base64.b64encode((fonts / name).read_bytes()).decode()
    return f"@font-face{{font-family:'Inter';font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"

FACES = face(700, "bold.woff2") + face(500, "med.woff2") + face(400, "reg.woff2")

W, H = 1200, 320
CX, CY = 1010, 190

def contour(level):
    # isobata: raio com harmônicos fixos; cada nível encolhe e gira um pouco
    R = 300 - level * 26
    pts = []
    for i in range(240):
        t = 2 * math.pi * i / 240
        r = R * (1 + 0.09 * math.sin(2 * t + 0.6 + level * 0.18)
                   + 0.06 * math.sin(3 * t + 1.9 - level * 0.11)
                   + 0.035 * math.sin(5 * t + 0.4 + level * 0.07))
        pts.append(f"{CX + r * math.cos(t):.1f},{CY + 0.62 * r * math.sin(t):.1f}")
    return "M" + " L".join(pts) + "Z"

THEMES = {
    "dark":  dict(bg="#0d1117", line="#30363d", fg="#e6edf3", muted="#9198a1", accent="#f2735f"),
    "light": dict(bg="#ffffff", line="#d1d9e0", fg="#1f2328", muted="#59636e", accent="#c4442f"),
}

for name, c in THEMES.items():
    paths = "".join(
        f'<path d="{contour(i)}" stroke-opacity="{0.14 + i * 0.075:.2f}"/>' for i in range(10)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ramon Monteiro. Dev na CDS Sistemas, Recife. Desktop apps, SaaS and AI agents in production.">
<style>{FACES}
text{{font-family:'Inter',system-ui,sans-serif}}
.sea{{animation:drift 14s ease-in-out infinite alternate}}
@keyframes drift{{from{{transform:translate(0,0)}}to{{transform:translate(-14px,6px)}}}}
@media (prefers-reduced-motion:reduce){{.sea{{animation:none}}}}
</style>
<defs>
<clipPath id="c"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14"/></clipPath>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0.48" stop-color="{c['bg']}"/><stop offset="0.72" stop-color="{c['bg']}" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{c['bg']}"/>
<g class="sea" fill="none" stroke="{c['accent']}" stroke-width="1.3">{paths}</g>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{c['line']}"/>
<text x="64" y="148" font-size="76" font-weight="700" letter-spacing="-2.4" fill="{c['fg']}">Ramon Monteiro<tspan fill="{c['accent']}">.</tspan></text>
<text x="66" y="200" font-size="26" font-weight="500" fill="{c['fg']}">Dev na CDS Sistemas · Recife, PE</text>
<text x="66" y="238" font-size="22" font-weight="400" fill="{c['muted']}">Desktop apps, SaaS and AI agents in production</text>
<text x="{W-40}" y="{H-32}" text-anchor="end" font-size="14" font-weight="500" letter-spacing="0.6" fill="{c['muted']}">08°03′S 34°52′W</text>
</svg>
'''
    (out / f"banner-{name}.svg").write_text(svg)
    print(name, len(svg))

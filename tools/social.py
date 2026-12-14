"""Gera as imagens de prévia (1280x640) dos repositórios, no visual do banner.
Uso: python3 tools/social.py tools/fonts saida/   → um SVG por repositório; converta para PNG com o Chrome headless.
Upload manual: Settings → General → Social preview de cada repositório (o GitHub não tem API para isso)."""
import base64, math, pathlib, sys

fonts, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

REPOS = {
    "psico-skills": ("psico-skills", ["5 Claude Code skills that answer product", "questions with evidence from 197 papers"]),
    "Issue-Tracker": ("Motion", ["Real-time issue tracker for small teams.", "Kanban, versions and metrics. Self-hosted."]),
    "feira-vizinha": ("Feira Vizinha", ["A feira do bairro no celular: produtores", "locais e clientes por perto."]),
    "git-trainer": ("GitQuest", ["Learn Git by typing real commands", "in a simulated terminal. In the browser."]),
    "The-Differentiator": ("The Differentiator", ["AI-powered changelog generator", "from your Git history."]),
    "NassauTickets": ("NassauTickets", ["Queue ticket system for a clinical lab:", "kiosk, calls, TV panel and reports."]),
    "boccaccio": ("Boccaccio", ["Book editor in the browser.", "Nothing to install, PDF export."]),
}

def face(weight, name):
    b64 = base64.b64encode((fonts / name).read_bytes()).decode()
    return f"@font-face{{font-family:'Inter';font-weight:{weight};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"

FACES = face(400, "full-400.woff2") + face(700, "full-700.woff2")
W, H, CX, CY = 1280, 640, 1090, 330
BG, LINE, FG, MUTED, ACCENT = "#0d1117", "#30363d", "#e6edf3", "#9198a1", "#f2735f"

def contour(level):
    # mesma isobata do banner, maior
    R = 520 - level * 42
    pts = []
    for i in range(240):
        t = 2 * math.pi * i / 240
        r = R * (1 + 0.09 * math.sin(2 * t + 0.6 + level * 0.18) + 0.06 * math.sin(3 * t + 1.9 - level * 0.11)
                 + 0.035 * math.sin(5 * t + 0.4 + level * 0.07))
        pts.append(f"{CX + r * math.cos(t):.1f},{CY + 0.62 * r * math.sin(t):.1f}")
    return "M" + " L".join(pts) + "Z"

PATHS = "".join(f'<path d="{contour(i)}" stroke-opacity="{0.12 + i * 0.07:.2f}"/>' for i in range(11))

for repo, (title, lines) in REPOS.items():
    desc = "".join(f'<text x="80" y="{332 + i * 46}" font-size="34" fill="{MUTED}">{l}</text>' for i, l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>{FACES} text{{font-family:'Inter',sans-serif}}</style>
<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0.5" stop-color="{BG}"/><stop offset="0.78" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<g fill="none" stroke="{ACCENT}" stroke-width="1.6">{PATHS}</g>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
<text x="76" y="250" font-size="96" font-weight="700" letter-spacing="-3" fill="{FG}">{title}<tspan fill="{ACCENT}">.</tspan></text>
{desc}
<text x="80" y="{H-72}" font-size="24" fill="{MUTED}">github.com/ramonvibe/{repo}</text>
</svg>'''
    (out / f"{repo}.svg").write_text(svg)
    print(repo)

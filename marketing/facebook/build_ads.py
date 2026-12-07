"""Génère les visuels publicitaires Facebook / Instagram de Cohesif Energy.

Usage : python3 marketing/facebook/build_ads.py
Sortie : marketing/facebook/*.png (1080x1350 fil d'actualité, 1080x1920 story)
"""
import pathlib

import json
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(__file__).resolve().parent
IMG = (ROOT / "img" / "boutique").as_uri()
LOGO = (OUT / "logo-crop.png").as_uri()

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&display=swap');
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1080px; height:1350px; font-family:'Inter',sans-serif; color:#0f172a; overflow:hidden; position:relative; }
.serif { font-family:'Fraunces',Georgia,serif; }
.logo { background:#fff; border-radius:20px; padding:18px 26px; display:inline-flex; align-items:center; box-shadow:0 8px 24px rgba(2,6,23,.18); }
.logo img { height:92px; display:block; }
.pill { display:inline-flex; align-items:center; gap:12px; background:rgba(255,255,255,.95); color:#0a4a2c; font-weight:700; font-size:28px; padding:14px 24px; border-radius:999px; }
.pill i { width:30px; height:30px; border-radius:50%; background:#10b981; display:inline-flex; align-items:center; justify-content:center; color:#fff; font-style:normal; font-size:20px; }
.cta { display:inline-flex; align-items:center; gap:16px; background:#10b981; color:#fff; font-weight:800; font-size:36px; padding:26px 44px; border-radius:18px; }
.foot { position:absolute; left:0; right:0; bottom:0; height:96px; background:#0a4a2c; color:#d1fae5; display:flex; align-items:center; justify-content:space-between; padding:0 56px; font-size:30px; font-weight:600; }
.foot b { color:#fff; }
"""


def page(body: str, extra_css: str = "", h: int = 1350) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}
body {{ height:{h}px; }}
{extra_css}</style></head><body>{body}</body></html>"""


FOOT = "<div class='foot'><span><b>cohesifenergy.fr</b></span><span>WhatsApp <b>07 56 85 57 27</b></span></div>"
CHECK = "<i>✓</i>"

ADS = {}

# 1. Borne particulier : prix affiché
ADS["01-borne-maison-1190"] = page(f"""
<div class='bg'></div><div class='shade'></div>
<div class='top'><span class='logo'><img src='{LOGO}'></span></div>
<div class='main'>
  <div class='kicker'>Borne de recharge à la maison</div>
  <h1 class='serif'>Posée par un électricien certifié IRVE</h1>
  <div class='price'><span class='num'>1 190 €</span><span class='ttc'>TTC<br>tout compris</span></div>
  <div class='sub'>Borne 7 kW + installation + attestation de conformité</div>
  <div class='pills'><span class='pill'>{CHECK}Prix fixe affiché</span><span class='pill'>{CHECK}Devis en 48 h</span></div>
  <span class='cta'>Demander mon devis →</span>
</div>{FOOT}""", f"""
.bg {{ position:absolute; inset:0; background:url('{IMG}/vie-maison.webp') center 30%/cover; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(2,6,23,.05) 0%, rgba(2,6,23,.1) 30%, rgba(10,74,44,.92) 62%, #0a4a2c 100%); }}
.top {{ position:absolute; top:48px; left:56px; }}
.main {{ position:absolute; left:56px; right:56px; bottom:140px; color:#fff; }}
.kicker {{ font-size:30px; font-weight:700; text-transform:uppercase; letter-spacing:3px; color:#a7f3d0; }}
h1 {{ font-size:70px; line-height:1.05; margin:16px 0 20px; font-weight:600; }}
.price {{ display:flex; align-items:center; gap:22px; }}
.num {{ font-size:150px; font-weight:800; letter-spacing:-4px; line-height:1; color:#fff; }}
.ttc {{ font-size:32px; font-weight:700; color:#a7f3d0; line-height:1.15; }}
.sub {{ font-size:32px; margin:14px 0 26px; color:#ecfdf5; }}
.pills {{ display:flex; gap:16px; margin-bottom:32px; }}
""")

# 2. Prix transparents (Combien ça coûte vraiment ?)
rows = [
    ("ac-7kw", "Borne 7 kW posée", "Maison, voiture électrique", "1 190 €", "TTC"),
    ("ac-22kw", "Borne 22 kW posée", "Recharge plus rapide", "1 390 €", "TTC"),
    ("panneau-solaire-640w", "Solaire 6 kWc", "Autoconsommation, TVA 5,5 %", "dès 12 500 €", "TTC"),
    (None, "Pompe à chaleur air/eau", "Après aides", "dès 5 000 €", "reste à charge"),
]
cards = "".join(
    f"<div class='card'>" + (f"<div class='ph' style=\"background-image:url('{IMG}/{img}.webp')\"></div>" if img else "<div class='ph pac'>PAC</div>") +
    f"<div class='tx'><b>{t}</b><span>{s}</span></div><div class='pr'><b>{p}</b><span>{u}</span></div></div>"
    for img, t, s, p, u in rows
)
ADS["02-combien-ca-coute"] = page(f"""
<div class='head'><span class='logo'><img src='{LOGO}'></span>
<h1 class='serif'>Combien ça coûte <em>vraiment</em>&nbsp;?</h1>
<p>Chez nous, les prix sont affichés avant le devis.</p></div>
<div class='list'>{cards}</div>
<div class='certs'>Certifié IRVE · Qualifelec · RGE QualiPV · RGE QualiPAC</div>
<div class='bottom'><span class='cta'>Devis gratuit en 48 h →</span></div>{FOOT}""", """
body { background:#ecfdf5; }
.head { padding:48px 56px 0; }
h1 { font-size:78px; line-height:1.02; margin:26px 0 10px; color:#0a4a2c; font-weight:600; }
h1 em { color:#10b981; }
.head p { font-size:34px; color:#334155; }
.list { padding:26px 56px 0; display:flex; flex-direction:column; gap:16px; }
.card { background:#fff; border-radius:22px; display:flex; align-items:center; gap:24px; padding:16px 30px 16px 16px; box-shadow:0 4px 14px rgba(15,23,42,.06); }
.ph { width:112px; height:112px; border-radius:16px; background:#0f172a center/cover; flex:none; }
.tx { flex:1; display:flex; flex-direction:column; gap:6px; }
.tx b { font-size:36px; }
.tx span { font-size:26px; color:#64748b; }
.pr { text-align:right; display:flex; flex-direction:column; }
.pr b { font-size:44px; color:#0f7c4a; font-weight:800; white-space:nowrap; }
.pr span { font-size:24px; color:#64748b; }
.bottom { position:absolute; left:56px; right:56px; bottom:126px; }
.bottom .cta { width:100%; justify-content:center; }
.certs { margin:30px 56px 0; text-align:center; font-size:28px; font-weight:700; color:#0f7c4a; border:2px dashed #a7f3d0; border-radius:16px; padding:20px; }
.ph.pac { background:#0f7c4a; color:#fff; font-weight:800; font-size:34px; display:flex; align-items:center; justify-content:center; }
""")

# 3. Copropriété
ADS["03-copropriete-advenir"] = page(f"""
<div class='photo'></div>
<div class='top'><span class='logo'><img src='{LOGO}'></span></div>
<div class='panel'>
  <div class='kicker'>Copropriétés · syndics · conseils syndicaux</div>
  <h1 class='serif'>Des bornes dans votre parking, sans rien monter vous-même</h1>
  <div class='badge'><span>Prime ADVENIR</span><b>jusqu'à 12 500 € HT</b></div>
  <ol><li><b>1</b>Étude gratuite du parking</li><li><b>2</b>Dossier ADVENIR monté pour vous</li><li><b>3</b>Résolution prête pour l'AG</li><li><b>4</b>Installation IRVE et mise en service</li></ol>
  <span class='cta'>Demander l'étude gratuite →</span>
</div>{FOOT}""", f"""
body {{ background:#0a4a2c; }}
.photo {{ position:absolute; top:0; left:0; right:0; height:600px; background:url('{IMG}/vie-parking-souterrain.webp') center 55%/cover; }}
.photo::after {{ content:''; position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,0,0,0) 55%, #0a4a2c 100%); }}
.top {{ position:absolute; top:48px; left:56px; }}
.panel {{ position:absolute; bottom:132px; left:56px; right:56px; color:#fff; }}
ol + .cta {{ margin-top:26px; }}
.kicker {{ font-size:27px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:#a7f3d0; }}
h1 {{ font-size:62px; line-height:1.06; margin:14px 0 26px; font-weight:600; }}
.badge {{ display:inline-flex; align-items:baseline; gap:18px; background:#10b981; padding:16px 28px; border-radius:16px; margin-bottom:28px; }}
.badge span {{ font-size:30px; font-weight:600; }}
.badge b {{ font-size:46px; font-weight:800; }}
ol {{ list-style:none; display:grid; grid-template-columns:1fr 1fr; gap:16px; }}
li {{ background:rgba(255,255,255,.08); border:1px solid rgba(167,243,208,.35); border-radius:16px; padding:18px 20px; font-size:28px; font-weight:600; display:flex; gap:16px; align-items:center; line-height:1.2; }}
li b {{ flex:none; width:46px; height:46px; border-radius:50%; background:#fff; color:#0a4a2c; display:flex; align-items:center; justify-content:center; font-size:26px; }}
""")

# 4. Entreprise / parking
ADS["04-entreprise-parking"] = page(f"""
<div class='bg'></div><div class='shade'></div>
<div class='top'><span class='logo'><img src='{LOGO}'></span></div>
<div class='main'>
  <div class='kicker'>Entreprises · commerces · parkings</div>
  <h1 class='serif'>Rechargez vos salariés, votre flotte et vos clients</h1>
  <div class='grid'>
    <div><b>AC &amp; DC</b><span>de 7 kW à 240 kW</span></div>
    <div><b>Leasing</b><span>avec Cohesif Leasing</span></div>
    <div><b>IRVE 1-3</b><span>pose et maintenance</span></div>
  </div>
  <span class='cta'>Audit gratuit de mon parking →</span>
</div>{FOOT}""", f"""
.bg {{ position:absolute; inset:0; background:url('{IMG}/vie-station-rapide.webp') center 40%/cover; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(12,61,104,.15) 0%, rgba(12,61,104,.35) 35%, rgba(12,61,104,.94) 62%, #0c3d68 100%); }}
.top {{ position:absolute; top:48px; left:56px; }}
.main {{ position:absolute; left:56px; right:56px; bottom:140px; color:#fff; }}
.kicker {{ font-size:28px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:#a7f3d0; }}
h1 {{ font-size:70px; line-height:1.05; margin:16px 0 30px; font-weight:600; }}
.grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-bottom:34px; }}
.grid div {{ background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.3); border-radius:18px; padding:22px; display:flex; flex-direction:column; gap:6px; }}
.grid b {{ font-size:40px; font-weight:800; }}
.grid span {{ font-size:25px; color:#dbeafe; }}
""")

# 5. Solaire
ADS["05-solaire-aides"] = page(f"""
<div class='top'><span class='logo'><img src='{LOGO}'></span></div>
<div class='panelimg'></div>
<div class='main'>
  <div class='kicker'>Panneaux solaires · installateur RGE QualiPV</div>
  <h1 class='serif'>Produisez votre électricité. <span>On s'occupe des aides.</span></h1>
  <div class='aides'><span>Prime autoconsommation</span><span>TVA 5,5 %</span><span>Rachat du surplus</span></div>
  <span class='cta'>Simuler mes aides gratuitement →</span>
</div>{FOOT}""", f"""
body {{ background:radial-gradient(circle at 80% 18%, #fde68a 0, #fbbf24 8%, rgba(251,191,36,0) 30%), linear-gradient(180deg, #0c3d68 0%, #0a4a2c 70%); }}
.top {{ position:absolute; top:48px; left:56px; z-index:2; }}
.panelimg {{ position:absolute; top:150px; right:-40px; width:640px; height:640px; background:url('{IMG}/panneau-solaire-640w.webp') center/cover; transform:rotate(-8deg); border-radius:24px; box-shadow:0 30px 60px rgba(0,0,0,.4); }}
.main {{ position:absolute; left:56px; right:56px; bottom:140px; color:#fff; }}
.kicker {{ font-size:27px; font-weight:700; text-transform:uppercase; letter-spacing:2px; color:#a7f3d0; }}
h1 {{ font-size:80px; line-height:1.02; margin:16px 0 28px; font-weight:600; }}
h1 span {{ color:#fde68a; }}
.aides {{ display:flex; gap:14px; flex-wrap:wrap; margin-bottom:34px; }}
.aides span {{ background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.35); border-radius:999px; padding:14px 24px; font-size:28px; font-weight:600; }}
""")

# 6. Story (1080x1920) : borne maison
ADS["06-story-borne-maison"] = page(f"""
<div class='bg'></div><div class='shade'></div>
<div class='top'><span class='logo'><img src='{LOGO}'></span></div>
<div class='main'>
  <div class='kicker'>Vous avez une voiture électrique&nbsp;?</div>
  <h1 class='serif'>Votre borne<br>posée chez vous</h1>
  <div class='num'>1 190 €</div>
  <div class='sub'>TTC, pose IRVE comprise · devis en 48 h</div>
  <span class='cta'>Demander mon devis ↑</span>
</div>""", f"""
.bg {{ position:absolute; inset:0; background:url('{IMG}/vie-maison.webp') center/cover; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(2,6,23,.35) 0%, rgba(2,6,23,0) 18%, rgba(10,74,44,0) 40%, rgba(10,74,44,.9) 62%, #0a4a2c 100%); }}
.top {{ position:absolute; top:250px; left:0; right:0; text-align:center; }}
.main {{ position:absolute; left:64px; right:64px; bottom:330px; color:#fff; text-align:center; }}
.kicker {{ font-size:38px; font-weight:700; color:#a7f3d0; }}
h1 {{ font-size:88px; line-height:1.04; margin:18px 0 10px; font-weight:600; }}
.num {{ font-size:200px; font-weight:800; letter-spacing:-6px; line-height:1.05; }}
.sub {{ font-size:36px; color:#ecfdf5; margin:6px 0 44px; }}
""", h=1920)


RENDER_JS = """
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[1]);
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: 1080, height: j.h }, deviceScaleFactor: 1 });
    await page.goto(j.src, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: j.out });
    await page.close();
    console.log('ok', j.out);
  }
  await browser.close();
})();
"""


def main() -> None:
    jobs = []
    for name, html in ADS.items():
        src = OUT / f"_{name}.html"
        src.write_text(html, encoding="utf-8")
        jobs.append({"src": src.as_uri(), "out": str(OUT / f"{name}.png"),
                     "h": 1920 if "story" in name else 1350})
    try:
        subprocess.run(["node", "-e", RENDER_JS, json.dumps(jobs)], check=True)
    finally:
        for name in ADS:
            (OUT / f"_{name}.html").unlink(missing_ok=True)


if __name__ == "__main__":
    main()

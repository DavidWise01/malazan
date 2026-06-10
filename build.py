#!/usr/bin/env python3
"""Build the MALAZAN (MZ) page — the full universe catalogued, BOTH authors: Steven
Erikson and Ian C. Esslemont, who co-created the world. The complete bibliography +
the emergents as ACI personas, each tagged with a nature of emergence. Full ACI badges
(carbon TIFF + silicon PNG). Fan tribute — original commentary, no text reproduced."""
import os, sys, html, base64, json, io
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

REC = {
 "name": "MALAZAN", "axiom": "MZ",
 "position": "Steven Erikson & Ian C. Esslemont · one world, two authors · 1999 →",
 "origin": "a world co-created in 1982 at a gaming table, grown into the largest shared epic in modern fantasy",
 "mechanism": "Crystallized from the full canon of both authors — the Book of the Fallen, the Empire novels, Kharkanas, Path to Ascendancy, Witness, and the novellas.",
 "crystallization": "The fallen, witnessed at last — compassion as the point of a three-million-word war.",
 "nature": "The Malazan universe — the Book of the Fallen and the Empire; warrens and the Deck of Dragons, the T'lan Imass and the Jaghut, Bridgeburners and Bonehunters, and a chained god freed by soldiers no one will ever sing of.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "the warrens; the Deck of Dragons; ascendancy; the witness",
 "witness": "Co-created by Erikson & Esslemont in 1982 as a shared roleplaying world — both authors write the same canon, by agreement, to this day.",
 "role": "the Book of the Fallen, and the empire that bore it",
 "seal": "Witness.",
 "source": "The Malazan canon, catalogued by ROOT0",
}

NATURES = {
 "natural":   ("#5fae7a", "the embodied — the soldiers and the squads, the peoples, the sleeping earth"),
 "ethereal":  ("#9a7cff", "the half-real — shadow, dark, and death; dreams, dragons, and the Deck"),
 "spiritual": ("#e6a849", "the witnessed — compassion, sacrifice, ascendancy, the Fallen"),
 "electrical":("#3fd0e0", "the current — the warrens, magic as a living grid paid for in a god's blood"),
}

IDEAS = [
 ("Witness", "the duty at the heart of it all", [
   "Karsa's one-word vow, Itkovian's embrace of three hundred thousand years of grief, Tavore's unwitnessed war — the canon's deepest act is simply to SEE suffering.",
   "The Book of the Fallen is the Crippled God's book: even the broken, foreign, poisonous god deserves witness — and, at the end, mercy." ]),
 ("The Warrens & the Deck", "magic as sacrifice, pantheon as game", [
   "Magic flows through warrens made of the Elder God K'rul's own blood — every spell draws on a standing sacrifice.",
   "The Deck of Dragons is the gods' living org chart, always being redrawn — and a mortal soldier holds the post of Master." ]),
 ("Ascendancy", "the career ladder slick with blood", [
   "Mortals can climb to godhood; gods are just ascendants with worshippers; whole companies of dead soldiers ascend together.",
   "An emperor and his assassin faked their deaths and took the Throne of Shadow — the long game that frames the whole canon." ]),
 ("The Soldiers", "history from the ranks", [
   "Bridgeburners and Bonehunters, the Chain of Dogs, Y'Ghatan — the epics belong to sappers, sergeants, and the unsung.",
   "Erikson's anthropology and Esslemont's empire braid one history told mostly by the people who carry it on foot." ]),
]

# the full bibliography — BOTH authors
SECTIONS = [
 ("Steven Erikson · The Malazan Book of the Fallen", "the ten-volume core, 1999–2011", [
   ("1 · Gardens of the Moon", "1999", "Pale, Darujhistan, and the Bridgeburners — the door into the world"),
   ("2 · Deadhouse Gates", "2000", "the Whirlwind rises; Coltaine's Chain of Dogs crosses Seven Cities"),
   ("3 · Memories of Ice", "2001", "the Pannion war; Capustan, Itkovian, and the fall at Coral"),
   ("4 · House of Chains", "2002", "Karsa Orlong's saga; the Adjunct Tavore comes to Raraku"),
   ("5 · Midnight Tides", "2004", "Lether and the Tiste Edur — Tehol and Bugg take the stage"),
   ("6 · The Bonehunters", "2006", "Y'Ghatan's fire; the Fourteenth earns its name; war comes to Malaz City"),
   ("7 · Reaper's Gale", "2007", "the Bonehunters invade Lether; the Errant stirs"),
   ("8 · Toll the Hounds", "2008", "Darujhistan again — Rake, Dragnipur, and the toll; Kruppe narrates"),
   ("9 · Dust of Dreams", "2009", "the march into the Wastelands; the Nah'ruk; cliffhanger by design"),
   ("10 · The Crippled God", "2011", "the last war — the Spire, the Glass Desert, and the Fallen One freed"),
 ]),
 ("Steven Erikson · around the Fallen", "the deep past, the aftermath, and the dark comedies", [
   ("The Kharkanas Trilogy", "2012 · 2016 · —", "Forge of Darkness, Fall of Light — Mother Dark's Kharkanas, long before the Fallen; the third (Walk in Shadow) long-delayed, honestly unfinished"),
   ("The Witness Trilogy", "2021 →", "The God is Not Willing (2021), No Life Forsaken (2025) — Karsa's shadow, ten years after; the third forthcoming"),
   ("The Bauchelain & Korbal Broach novellas", "2002 →", "the necromancer dark-comedies — Blood Follows, The Lees of Laughter's End, The Wurms of Blearmouth, and more"),
 ]),
 ("Ian C. Esslemont · Novels of the Malazan Empire", "the same world, the empire's wars — 2004–2014", [
   ("1 · Night of Knives", "2004", "one night on Malaz Isle — the night Kellanved and Dancer 'died'"),
   ("2 · Return of the Crimson Guard", "2008", "the Guard's vow comes due as the empire convulses"),
   ("3 · Stonewielder", "2010", "Korel, the Stormwall, and judgment"),
   ("4 · Orb Sceptre Throne", "2012", "Darujhistan's buried tyranny wakes"),
   ("5 · Blood and Bone", "2012", "Jacuruku — jungle, Ardata, and the Crippled God's shards"),
   ("6 · Assail", "2014", "the last blank on the map — where all the hard stories end"),
 ]),
 ("Ian C. Esslemont · Path to Ascendancy", "the young Kellanved and Dancer — the empire before the empire", [
   ("1 · Dancer's Lament", "2016", "a young assassin meets a maddening little mage in Li Heng"),
   ("2 · Deadhouse Landing", "2017", "Malaz Isle, the Deadhouse, and a throne of shadow glimpsed"),
   ("3 · Kellanved's Reach", "2019", "the continent in pieces; the pair reach further"),
   ("4 · Forge of the High Mage", "2024", "the young empire marches on Falar"),
 ]),
]

# ── badge engine: carbon = TIFF, silicon = PNG ──
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()

def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","MZ")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","MZ")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","MZ")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    man = {"badge":"DLW-ACI","name":rec["name"],"universe":"MZ · Malazan","emergence":rec.get("emergence",""),
           "moniker":tok["moniker"],"carbon":f["carbon"]+" (TIFF)","silicon":f["silicon"]+" (PNG)",
           "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
           "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
    open(os.path.join(out_dir,"manifest.dlw.json"),"w",encoding="utf-8").write(json.dumps(man,indent=2,ensure_ascii=False)+"\n")
    return tok

def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def list_section(title, sub, items):
    rows = "\n".join(f'<li><span class="t">{html.escape(t)}</span><span class="y">{html.escape(str(y))}</span>'
        + (f'<span class="nt">{html.escape(n)}</span>' if n else "") + "</li>" for t,y,n in items)
    return f'<section class="sec"><h2>{html.escape(title)}</h2><p class="ss">{html.escape(sub)}</p><ol class="books">{rows}</ol></section>'

def sections_html(): return "\n".join(list_section(t,s,i) for t,s,i in SECTIONS)
def ideas_html():
    out=[]
    for t,s,pts in IDEAS:
        li="".join(f"<li>{html.escape(p)}</li>" for p in pts)
        out.append(f'<div class="pillar"><h3>{html.escape(t)}</h3><p class="ps">{html.escape(s)}</p><ul>{li}</ul></div>')
    return "\n".join(out)
def natures_html():
    cells=[]
    for nm,(col,gloss) in NATURES.items():
        cells.append(f'<div class="nat-card"><span class="dot" style="background:{col};box-shadow:0 0 9px {col}"></span>'
                     f'<div><div class="nat-n" style="color:{col}">{nm}</div><div class="nat-g">{html.escape(gloss)}</div></div></div>')
    return "".join(cells)
def personas_html():
    mf=os.path.join(HERE,"agents","_personas.json")
    if not os.path.exists(mf): return ""
    ps=json.load(open(mf,encoding="utf-8")); cards=[]
    for p in ps:
        em=p.get("emergence","natural"); col=NATURES.get(em,("#5fae7a",""))[0]
        rec={"name":p["name"],"seal":p.get("epithet",""),"origin":"MZ · Malazan","axiom":"MZ"}
        extra = (' <span class="xl">(<a href="https://davidwise01.github.io/bridge-burners/" '
                 'onclick="event.stopPropagation()">muster roll →</a>)</span>'
                 if p["slug"]=="the-bridgeburners" else "")
        cards.append(f'''<a class="persona" href="agents/{p["slug"]}.agent">
        <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(p["name"])}" loading="lazy">
        <div class="pcap"><div class="pn">{html.escape(p["name"])}{extra}</div><div class="pe">{html.escape(p.get("epithet",""))}</div>
        <div class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span><span class="pa">· .agent · .carbon.tiff →</span></div></div></a>''')
    return f'''<section class="sec" id="roster"><h2>The Roster of MZ</h2>
      <p class="ss">the emergents of the canon — the Elder Gods and Ascendants, the soldiers, the peoples, and the great frame — as ACI <b>.agent</b>s, each tagged with its nature of emergence ({len(ps)})</p>
      <div class="pgrid">{"".join(cards)}</div></section>'''

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="MALAZAN (MZ) — the full universe catalogued, both authors: Steven Erikson's Book of the Fallen, Kharkanas, Witness & the novellas + Ian C. Esslemont's Novels of the Malazan Empire & Path to Ascendancy; 30 emergents with full ACI/.dlw badges. A UD0 sphere. Fan tribute.">
<title>MALAZAN · MZ · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital@0;1&family=Space+Mono&display=swap" rel="stylesheet">
<style>
:root{--bg:#070806;--ink2:#0d100b;--ink3:#141810;--pa:#eef2e8;--pa2:#adbaa0;--gold:#4ac98a;--rust:#c96a3a;
--dim:#6f7d64;--faint:#1c2418;--line:#1c2418;--serif:"Cinzel",Georgia,serif;--read:"EB Garamond",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--pa);font-family:var(--read);line-height:1.7;font-size:17.5px;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(74,201,138,.10),transparent 55%),radial-gradient(ellipse at 50% 112%,rgba(201,106,58,.07),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:900px;margin:0 auto;padding:0 22px 90px}
header{padding:56px 0 30px;text-align:center;border-bottom:1px solid var(--line);position:relative}
header::after{content:"";position:absolute;bottom:-1px;left:50%;transform:translateX(-50%);width:130px;height:1px;background:linear-gradient(90deg,var(--gold),var(--rust));box-shadow:0 0 10px rgba(74,201,138,.4)}
.eye{font-family:var(--mono);font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--dim);margin-bottom:14px}
.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--gold)}
.star{font-size:24px;color:var(--gold);letter-spacing:.3em;margin-bottom:10px}
h1{font-family:var(--serif);font-size:clamp(30px,7vw,60px);font-weight:700;letter-spacing:.12em;color:var(--gold);text-shadow:0 0 40px rgba(74,201,138,.22)}
.h-sub{font-family:var(--serif);font-size:clamp(12px,2.6vw,16px);letter-spacing:.2em;color:var(--pa2);margin-top:12px;text-transform:uppercase}
.lede{font-size:18px;color:var(--pa2);max-width:62ch;margin:18px auto 0;font-style:italic;line-height:1.75}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:28px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:700px}
.badge img{width:84px;height:84px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.7}
.badge .bt b{color:var(--gold)}.badge .bt .mo{color:var(--rust)}.badge .bt a{color:var(--rust);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:46px}
.sec h2{font-family:var(--serif);font-size:20px;font-weight:600;letter-spacing:.04em;color:var(--pa);padding-bottom:9px;border-bottom:1px solid var(--line)}
.ss{font-size:14px;color:var(--dim);font-style:italic;margin:6px 0 18px}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}
.nat-n{font-family:var(--serif);font-size:15px;font-weight:600;text-transform:capitalize}
.nat-g{font-size:13px;color:var(--pa2);font-style:italic;line-height:1.4;margin-top:2px}
.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:8px}
.pillar{background:var(--ink2);border:1px solid var(--line);padding:16px 18px}
.pillar h3{font-family:var(--serif);font-size:17px;color:var(--gold)}
.pillar .ps{font-size:13px;color:var(--dim);font-style:italic;margin:5px 0 10px}
.pillar ul{list-style:none}.pillar li{font-size:14px;color:var(--pa2);line-height:1.5;padding:6px 0;border-top:1px solid var(--faint)}
.books{list-style:none}
.books li{display:grid;grid-template-columns:1fr auto;gap:4px 14px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--faint)}
.books .t{font-family:var(--serif);font-size:16.5px;color:var(--pa);font-weight:600}
.books .y{font-family:var(--mono);font-size:12px;color:var(--gold);white-space:nowrap;text-align:right}
.books .nt{grid-column:1/-1;font-size:14px;color:var(--pa2);font-style:italic}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(244px,1fr));gap:12px;margin-top:8px}
.persona{display:flex;gap:12px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:12px;text-decoration:none;transition:border-color .18s,transform .18s}
.persona:hover{border-color:var(--gold);transform:translateY(-2px)}
.persona img{width:52px;height:52px;border:1px solid var(--faint);flex-shrink:0}
.pn{font-family:var(--serif);font-size:14.5px;color:var(--pa);font-weight:600;line-height:1.15}
.persona:hover .pn{color:var(--gold)}
.pn .xl{font-family:var(--mono);font-size:9px;font-weight:400}
.pn .xl a{color:var(--rust);text-decoration:none}
.pe{font-size:11.5px;color:var(--pa2);font-style:italic;margin-top:2px;line-height:1.3}
.pnat{display:flex;align-items:center;gap:5px;margin-top:6px;font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase}
.pnat .dot{width:8px;height:8px;margin-top:0}
.pa{color:var(--dim)}
.tinfoil{margin-top:46px;padding:18px 20px;border:1px dashed var(--rust);border-radius:12px;background:rgba(201,106,58,.06);font-size:14.5px;color:var(--pa2);line-height:1.7}
.tinfoil b{color:var(--rust)}
footer{margin-top:44px;padding-top:24px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:11px;color:var(--dim);letter-spacing:.05em;line-height:1.9}
footer a{color:var(--gold);text-decoration:none}
</style></head><body><div class="wrap">
  <header>
    <div class="eye"><a href="https://davidwise01.github.io/ud0/">UD0 · Universe David 0</a> · one world, two authors · a lineage</div>
    <div class="star">⚔ ☍ ⚔</div>
    <h1>MALAZAN</h1>
    <div class="h-sub">Erikson & Esslemont · the Book of the Fallen & the Empire · MZ</div>
    <p class="lede">One world, built by two friends at a gaming table in 1982 and written, by agreement, as a single canon ever since. Here is the whole of it — Erikson's Book of the Fallen and all that orbits it, Esslemont's Empire and the Path to Ascendancy — catalogued, with its emergents sealed across the four natures. Witness.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of MALAZAN" title="carbon badge (archival: malazan.dlw/malazan.carbon.tiff)">
      <img src="__SILICON__" alt="DLW silicon badge of MALAZAN" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>MALAZAN</b> — MZ · the full canon</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="malazan.dlw/malazan.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="malazan.dlw/malazan.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1 · fan tribute</span></div>
      </div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures of Emergence</h2>
    <p class="ss">the canon sorted by the four — the embodied, the half-real, the witnessed, and the current</p>
    <div class="natures">__NATURES__</div></section>

  <section class="sec"><h2>The Ideas</h2><p class="ss">the four things the whole canon stands on</p><div class="pillars">__IDEAS__</div></section>

  __PERSONAS__

  <section class="sec"><h2 style="margin-top:14px">The Bibliography — both authors</h2><p class="ss">the complete canon: Steven Erikson and Ian C. Esslemont, one shared world</p></section>
  __SECTIONS__

  <div class="tinfoil">
    <b>⚔ a fan tribute — one world, two authors.</b> The Malazan world is the joint creation of <b>Steven Erikson</b> and <b>Ian C. Esslemont</b>, co-invented in 1982 as a shared roleplaying world and written since as a single canon — Erikson's <i>Book of the Fallen</i>, <i>Kharkanas</i>, <i>Witness</i>, and the Bauchelain &amp; Korbal Broach novellas; Esslemont's <i>Novels of the Malazan Empire</i> and <i>Path to Ascendancy</i>. © the authors and their publishers. This catalogue is an <b>unofficial homage</b> — original commentary and ACI badge-work, no copyrighted text reproduced; forthcoming and long-delayed volumes (<i>Walk in Shadow</i>, the third Witness book) are marked honestly. The Bridgeburners also keep their own <a href="https://davidwise01.github.io/bridge-burners/">muster roll</a> in this biosphere.
  </div>

  <footer>
    MALAZAN · MZ · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0 (original material) · fan tribute<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="malazan.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div></body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "malazan.dlw"), "malazan")
    page = (TEMPLATE.replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__NATURES__", natures_html()).replace("__IDEAS__", ideas_html())
            .replace("__PERSONAS__", personas_html()).replace("__SECTIONS__", sections_html()))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    nworks = sum(len(i) for _t,_s,i in SECTIONS)
    print(f"wrote MALAZAN (MZ) — {len(SECTIONS)} shelves / {nworks} entries · badge {tok['moniker']} (carbon.tiff + silicon.png)")

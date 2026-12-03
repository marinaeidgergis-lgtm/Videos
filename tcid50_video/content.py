# -*- coding: utf-8 -*-
"""Scene definitions for the TCID50 educational video.
Each scene = narration (fed to TTS) + an HTML body (rendered to a 1080p frame).
"""
import json, os, html

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- design system
CSS = r"""
:root{
  --bg0:#0a1020; --bg1:#0f1a30; --panel:#16233d; --panel2:#1b2b48;
  --line:#2b3f63; --ink:#eaf2ff; --mut:#9fb3d1; --dim:#6f85a8;
  --teal:#2dd4bf; --blue:#5aa9ff; --green:#3ad29f; --amber:#fcc24d;
  --red:#ff6b6b; --violet:#b69bff; --pink:#ff86c8;
}
*{margin:0;padding:0;box-sizing:border-box;}
html,body{width:1920px;height:1080px;overflow:hidden;}
body{
  font-family:"Inter","Inter Display",sans-serif;
  background:
     radial-gradient(1200px 700px at 82% -8%, rgba(45,212,191,.12), transparent 60%),
     radial-gradient(1100px 760px at 8% 108%, rgba(90,169,255,.12), transparent 60%),
     linear-gradient(160deg,var(--bg1),var(--bg0));
  color:var(--ink); -webkit-font-smoothing:antialiased; letter-spacing:.1px;
}
.frame{position:absolute;inset:0;display:flex;flex-direction:column;}
/* header */
.top{display:flex;align-items:center;gap:18px;padding:30px 64px 0;}
.brand{display:flex;align-items:center;gap:14px;font-weight:800;font-size:22px;letter-spacing:2px;color:var(--teal);}
.brand .dot{width:14px;height:14px;border-radius:50%;background:var(--teal);box-shadow:0 0 18px var(--teal);}
.chapter{margin-left:8px;color:var(--mut);font-weight:600;font-size:19px;letter-spacing:3px;text-transform:uppercase;}
.counter{margin-left:auto;color:var(--dim);font-weight:700;font-size:19px;letter-spacing:2px;}
/* stage */
.stage{flex:1;display:flex;flex-direction:column;justify-content:center;padding:28px 72px 20px;}
.kicker{color:var(--teal);font-weight:800;font-size:22px;letter-spacing:4px;text-transform:uppercase;margin-bottom:14px;}
h1.big{font-family:"Inter Display";font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-1px;}
h1.big .sub{display:block;font-size:34px;font-weight:600;color:var(--mut);letter-spacing:.5px;margin-top:26px;max-width:1300px;}
h2{font-family:"Inter Display";font-weight:800;font-size:58px;line-height:1.05;letter-spacing:-.5px;margin-bottom:26px;}
h2 .accent{color:var(--teal);}
.lead{font-size:30px;line-height:1.5;color:var(--mut);max-width:1180px;}
.lead b{color:var(--ink);font-weight:700;}
sub{font-size:.62em;}
/* footer progress */
.pbar{height:7px;background:rgba(255,255,255,.06);}
.pbar>i{display:block;height:100%;background:linear-gradient(90deg,var(--teal),var(--blue));box-shadow:0 0 16px rgba(45,212,191,.6);}
/* layout helpers */
.row{display:flex;gap:28px;}
.col{flex:1;}
.cards{display:flex;gap:24px;flex-wrap:wrap;}
.card{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line);
  border-radius:20px;padding:30px 32px;position:relative;}
.card h3{font-size:28px;font-weight:800;margin-bottom:12px;display:flex;align-items:center;gap:14px;}
.card p{font-size:23px;line-height:1.45;color:var(--mut);}
.icon{width:54px;height:54px;border-radius:14px;display:flex;align-items:center;justify-content:center;
  font-size:28px;flex:none;background:rgba(45,212,191,.16);border:1px solid var(--line);}
.badge{display:inline-flex;align-items:center;gap:10px;padding:10px 20px;border-radius:999px;
  font-weight:700;font-size:22px;border:1px solid var(--line);background:var(--panel);}
ul.ticks{list-style:none;display:flex;flex-direction:column;gap:20px;}
ul.ticks li{font-size:27px;line-height:1.4;color:var(--ink);display:flex;gap:18px;align-items:flex-start;}
ul.ticks li .m{flex:none;width:40px;height:40px;border-radius:11px;display:flex;align-items:center;justify-content:center;
  font-weight:800;font-size:22px;background:rgba(90,169,255,.18);color:var(--blue);border:1px solid var(--line);margin-top:2px;}
ul.ticks li b{font-weight:700;}
ul.ticks li small{display:block;color:var(--mut);font-size:22px;font-weight:400;margin-top:3px;}
.note{color:var(--mut);font-size:24px;line-height:1.45;}
/* do / dont */
.dd{flex:1;border-radius:20px;padding:28px 30px;border:1px solid var(--line);}
.dd.do{background:linear-gradient(180deg,rgba(58,210,159,.14),rgba(58,210,159,.05));border-color:rgba(58,210,159,.45);}
.dd.no{background:linear-gradient(180deg,rgba(255,107,107,.14),rgba(255,107,107,.05));border-color:rgba(255,107,107,.45);}
.dd h3{font-size:30px;font-weight:800;margin-bottom:18px;display:flex;align-items:center;gap:14px;}
.dd.do h3{color:var(--green);} .dd.no h3{color:var(--red);}
.dd li{list-style:none;font-size:24px;line-height:1.4;color:var(--ink);margin-bottom:14px;padding-left:36px;position:relative;}
.dd li:before{position:absolute;left:0;top:-1px;font-size:26px;}
.dd.do li:before{content:"\2713";color:var(--green);}
.dd.no li:before{content:"\2715";color:var(--red);}
/* table */
table.data{border-collapse:collapse;font-size:24px;width:100%;}
table.data th,table.data td{border:1px solid var(--line);padding:12px 16px;text-align:center;}
table.data th{background:var(--panel2);color:var(--mut);font-weight:700;letter-spacing:.5px;font-size:22px;text-transform:uppercase;}
table.data td{background:rgba(255,255,255,.015);font-variant-numeric:tabular-nums;}
table.data td.lab{background:var(--panel);font-weight:800;color:var(--ink);text-align:left;}
table.data tr.hl td{background:rgba(252,194,77,.16);}
table.data td.pos{color:var(--red);font-weight:700;}
table.data td.neg{color:var(--teal);font-weight:700;}
.cap{color:var(--dim);font-size:21px;margin-top:14px;}
/* 96-well plate */
.plate{background:#0c1526;border:2px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:inline-block;}
.plate .grid{display:grid;grid-template-columns:38px repeat(12,1fr);grid-auto-rows:46px;gap:7px;}
.plate .hd{display:flex;align-items:center;justify-content:center;color:var(--dim);font-size:18px;font-weight:700;}
.well{border-radius:50%;width:46px;height:46px;border:1px solid rgba(255,255,255,.12);}
.w-pos{background:radial-gradient(circle at 35% 30%,#ff9a8b,#e23b3b);}
.w-neg{background:radial-gradient(circle at 35% 30%,#8ff0df,#1fa390);}
.w-ctrl{background:radial-gradient(circle at 35% 30%,#9fb3d1,#44608f);}
.w-empty{background:#121d33;border-style:dashed;}
.legend{display:flex;gap:30px;margin-top:20px;font-size:23px;color:var(--mut);align-items:center;flex-wrap:wrap;}
.legend .k{display:flex;align-items:center;gap:12px;}
.legend .sw{width:28px;height:28px;border-radius:50%;border:1px solid rgba(255,255,255,.15);}
/* dilution chain */
.chain{display:flex;align-items:center;gap:0;margin-top:10px;flex-wrap:nowrap;}
.tube{width:86px;text-align:center;}
.tube .glass{height:150px;width:56px;margin:0 auto;border:3px solid var(--line);border-top:none;
  border-radius:0 0 26px 26px;position:relative;overflow:hidden;background:rgba(255,255,255,.03);}
.tube .liq{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,#2dd4bf,#1b9c8c);}
.tube .lbl{margin-top:12px;font-size:20px;font-weight:700;color:var(--mut);}
.arrow{color:var(--teal);font-size:30px;font-weight:800;padding:0 2px;margin-bottom:46px;}
.eq{display:flex;align-items:center;gap:22px;flex-wrap:wrap;margin-top:8px;}
.chip{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 22px;font-size:26px;}
.chip b{color:var(--teal);}
.formula{font-family:"Inter";background:linear-gradient(180deg,var(--panel2),var(--panel));
  border:1px solid var(--line);border-radius:18px;padding:30px 36px;font-size:30px;line-height:1.7;color:var(--ink);}
.formula .big{font-size:40px;}
.frac{display:inline-flex;flex-direction:column;text-align:center;vertical-align:middle;margin:0 10px;}
.frac .n{border-bottom:3px solid var(--mut);padding:0 14px 6px;}
.frac .d{padding:6px 14px 0;}
.hi{color:var(--amber);font-weight:800;}
.hb{color:var(--blue);font-weight:800;} .hg{color:var(--green);font-weight:800;} .hr{color:var(--red);font-weight:800;}
.resultbox{margin-top:26px;background:linear-gradient(90deg,rgba(45,212,191,.16),rgba(90,169,255,.12));
  border:1px solid rgba(45,212,191,.5);border-radius:18px;padding:26px 34px;font-size:34px;font-weight:800;display:flex;align-items:center;gap:20px;}
.resultbox .tag{font-size:22px;font-weight:700;color:var(--teal);letter-spacing:2px;text-transform:uppercase;}
.steps{display:flex;gap:18px;margin-top:8px;}
.steps .s{flex:1;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:22px 22px;}
.steps .s .no{width:44px;height:44px;border-radius:12px;background:rgba(45,212,191,.18);color:var(--teal);
  display:flex;align-items:center;justify-content:center;font-weight:800;font-size:24px;border:1px solid var(--line);margin-bottom:14px;}
.steps .s h4{font-size:24px;font-weight:800;margin-bottom:8px;}
.steps .s p{font-size:21px;color:var(--mut);line-height:1.38;}
.micro{display:flex;gap:28px;align-items:center;}
.scope{width:320px;height:320px;border-radius:50%;flex:none;position:relative;overflow:hidden;
  border:10px solid #0c1526;box-shadow:0 0 0 3px var(--line),inset 0 0 60px rgba(0,0,0,.6);background:#0b1322;}
.cellmono{position:absolute;inset:0;}
.cellmono .c{position:absolute;width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#8ff0df,#1aa08f);opacity:.92;}
.cellmono .c.r{background:radial-gradient(circle at 40% 35%,#ffb0a0,#d93b3b);border-radius:48% 52% 55% 45%;}
"""

def frame(scene_no, total, chapter, body, prog):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="frame">
  <div class="top">
     <div class="brand"><span class="dot"></span>TCID<sub>50</sub>&nbsp;ASSAY</div>
     <div class="chapter">{chapter}</div>
     <div class="counter">{scene_no:02d}&nbsp;/&nbsp;{total:02d}</div>
  </div>
  <div class="stage">{body}</div>
  <div class="pbar"><i style="width:{prog:.1f}%"></i></div>
</div></body></html>"""

# ---------------------------------------------------------------- scene bodies
def plate_html(pattern, show_labels=True):
    cols = "".join(f'<div class="hd">{c}</div>' for c in range(1,13))
    rows = ""
    for ri,row in enumerate("ABCDEFGH"):
        rows += f'<div class="hd">{row}</div>'
        for ci in range(12):
            cls = pattern[ri][ci]
            rows += f'<div class="well w-{cls}"></div>'
    return f'<div class="plate"><div class="grid"><div class="hd"></div>{cols}{rows}</div></div>'

SC = []
def scene(chapter, body, narration):
    SC.append(dict(chapter=chapter, body=body, narration=narration))

# S1 ---------------------------------------------------------------- title
scene("Introduction", """
<div class="kicker">Educational bench guide</div>
<h1 class="big">The TCID<sub>50</sub> Assay
<span class="sub">Measuring infectious virus titer by endpoint dilution &mdash; from principle to a fully worked Reed&ndash;Muench calculation.</span></h1>
<div style="margin-top:40px" class="cards">
  <span class="badge" style="color:var(--teal)">&#9679; Median Tissue Culture Infectious Dose</span>
  <span class="badge" style="color:var(--blue)">&#9679; 96-well format</span>
  <span class="badge" style="color:var(--amber)">&#9679; Reed&ndash;Muench method</span>
</div>""",
"Welcome. In this guide, we'll walk through the T C I D fifty assay, the fifty percent tissue culture infectious dose, from first principles all the way to a fully worked titer calculation using the Reed and Muench method. This is a practical, bench level walkthrough aimed at anyone quantifying infectious virus in cell culture.")

# S2 ---------------------------------------------------------------- what & why
scene("Introduction", """
<h2>What it is, and <span class="accent">why</span> you'd use it</h2>
<div class="row" style="gap:40px;align-items:flex-start">
  <div class="col"><p class="lead">TCID<sub>50</sub> is an <b>endpoint dilution assay</b> that measures how much <b>infectious</b> virus is in a sample.
  <br><br>Unlike a plaque assay, it does <b>not</b> require your virus to form countable plaques &mdash; making it the method of choice for viruses that spread diffusely, lyse without discrete plaques, or simply don't plaque well.</p></div>
  <div class="col cards" style="flex-direction:column">
     <div class="card"><h3><span class="icon">&#129440;</span>Plaque assay</h3><p>Counts discrete plaques. Needs a well-behaved, plaque-forming virus and an overlay.</p></div>
     <div class="card" style="border-color:rgba(45,212,191,.5)"><h3><span class="icon">&#128137;</span>TCID<sub>50</sub></h3><p>A <b style="color:var(--teal)">statistical estimate</b>: the dilution infecting 50% of cultures. No overlay, no plaques needed.</p></div>
  </div>
</div>""",
"T C I D fifty is an endpoint dilution assay. Its job is to measure how much infectious virus is in a sample. Unlike a plaque assay, which counts individual plaques, T C I D fifty doesn't require your virus to form countable plaques under an overlay. That makes it the method of choice for viruses that spread diffusely, lyse cells without discrete plaques, or simply don't plaque well. The trade off, the result is a statistical estimate, the dilution at which half of your inoculated cultures become infected, not a direct particle count.")

# S3 ---------------------------------------------------------------- core principle
scene("Introduction", """
<h2>The core principle: <span class="accent">endpoint dilution</span></h2>
<p class="lead" style="margin-bottom:26px">Make ten-fold dilutions, add each to replicate wells, and watch where infection fades out.</p>
<div class="row" style="align-items:stretch">
  <div class="dd do" style="flex:1;border-color:var(--line);background:linear-gradient(180deg,rgba(255,107,107,.14),rgba(255,107,107,.04))">
     <h3 style="color:var(--red)">High concentration</h3><div style="font-size:24px;color:var(--ink)">Every well infected &rarr; <b>all positive</b></div></div>
  <div class="dd" style="flex:1.1;border-color:rgba(252,194,77,.5);background:linear-gradient(180deg,rgba(252,194,77,.14),rgba(252,194,77,.04))">
     <h3 style="color:var(--amber)">Transition zone</h3><div style="font-size:24px;color:var(--ink)">Some wells infected, some not. The <b style="color:var(--amber)">50% point</b> lives here.</div></div>
  <div class="dd" style="flex:1;border-color:rgba(45,212,191,.45);background:linear-gradient(180deg,rgba(45,212,191,.12),rgba(45,212,191,.04))">
     <h3 style="color:var(--teal)">Extreme dilution</h3><div style="font-size:24px;color:var(--ink)">No virus reaches cells &rarr; <b>all negative</b></div></div>
</div>
<p class="note" style="margin-top:30px">The <b style="color:var(--ink)">TCID<sub>50</sub></b> is the dilution predicted to infect exactly <b style="color:var(--amber)">50%</b> of wells. Because endpoint infection is probabilistic, we find that point with <b style="color:var(--ink)">statistics</b> &mdash; not a ruler.</p>""",
"Here's the core idea. You take your virus, make a series of ten fold dilutions, and add each dilution to replicate wells of cells. At high virus concentrations, every well gets infected. At extreme dilutions, no well does. Somewhere in between is a transition zone. The T C I D fifty is the dilution predicted to infect exactly fifty percent of the wells. Because infection at the endpoint is probabilistic, we use statistics, not a ruler, to find that fifty percent point.")

# S4 ---------------------------------------------------------------- CPE
scene("Introduction", """
<h2>What you score: <span class="accent">cytopathic effect (CPE)</span></h2>
<div class="micro">
  <div class="scope" id="sc"></div>
  <div style="flex:1">
   <p class="lead" style="margin-bottom:22px">CPE is the visible damage a virus does to the monolayer. Depending on the virus:</p>
   <div class="cards">
     <div class="card" style="flex:1 1 44%"><h3><span class="icon">&#11093;</span>Rounding &amp; detachment</h3><p>Cells shrink, round up, and lift off the surface.</p></div>
     <div class="card" style="flex:1 1 44%"><h3><span class="icon">&#128103;</span>Syncytia</h3><p>Cells fuse into giant multinucleated masses.</p></div>
     <div class="card" style="flex:1 1 44%"><h3><span class="icon">&#10024;</span>Granularity</h3><p>Refractile, granular, sick-looking cells.</p></div>
     <div class="card" style="flex:1 1 44%"><h3><span class="icon">&#128167;</span>Lysis</h3><p>Monolayer clears as cells die and burst.</p></div>
   </div>
  </div>
</div>
<p class="note" style="margin-top:24px"><b style="color:var(--ink)">Positive</b> = unmistakable CPE. &nbsp;<b style="color:var(--ink)">Negative</b> = monolayer matches your uninfected control. A healthy, even baseline makes the call obvious.</p>
<script>
var s=document.getElementById('sc');var H='';
for(var i=0;i<46;i++){var x=Math.random()*280,y=Math.random()*280,r=(i%7==0);
H+='<div class="c '+(r?'r':'')+'" style="left:'+x+'px;top:'+y+'px"></div>';}
s.innerHTML='<div class="cellmono">'+H+'</div>';
</script>""",
"What are you actually scoring in each well? Cytopathic effect, or C P E, the visible damage a virus does to the cell monolayer. Depending on the virus, that means cell rounding, shrinkage, and detachment; the formation of syncytia, where cells fuse into giant multinucleated masses; granular, refractile cells; or outright lysis that clears the monolayer. The key: you need a healthy, even monolayer as your baseline so that any departure from it is unmistakable. A well is scored positive if it shows C P E, and negative if the monolayer looks like your uninfected control.")

# S5 ---------------------------------------------------------------- materials
scene("Setup", """
<h2>Assemble your <span class="accent">materials</span></h2>
<div class="row">
 <div class="col"><ul class="ticks">
   <li><span class="m">&#129440;</span><span><b>Permissive cell line</b><small>Healthy, low-passage, susceptible to your virus</small></span></li>
   <li><span class="m">&#129514;</span><span><b>Growth &amp; maintenance media</b><small>Maintenance medium usually low- or serum-free</small></span></li>
   <li><span class="m">&#10052;</span><span><b>Virus stock on ice</b><small>Thawed once; keep cold throughout</small></span></li>
   <li><span class="m">&#9633;</span><span><b>Sterile 96-well flat-bottom plates</b><small>Plus a plate/rack for preparing dilutions</small></span></li>
 </ul></div>
 <div class="col"><ul class="ticks">
   <li><span class="m">&#128167;</span><span><b>Calibrated pipettes + filter tips</b><small>Single &amp; multichannel; plenty of sterile tips</small></span></li>
   <li><span class="m">&#128300;</span><span><b>Inverted microscope</b><small>For reading CPE across the plate</small></span></li>
   <li><span class="m">&#9851;</span><span><b>Biosafety cabinet</b><small>Work at the containment level your virus requires</small></span></li>
   <li><span class="m">&#128203;</span><span><b>Plate map &amp; scoring sheet</b><small>Plan the layout before you pipette</small></span></li>
 </ul></div>
</div>""",
"Before you start, assemble everything. You'll need a healthy, low passage cell line permissive to your virus; growth and maintenance media, the maintenance medium usually with reduced or no serum; your virus stock on ice; sterile ninety six well flat bottom plates; a separate plate or tube rack for preparing dilutions; calibrated single and multichannel pipettes with plenty of sterile filter tips; and an inverted microscope for reading. Work in a biosafety cabinet at the containment level your virus requires.")

# S6 ---------------------------------------------------------------- cell prep
scene("Setup", """
<h2>Cell preparation &mdash; your <span class="accent">foundation</span></h2>
<div class="row" style="align-items:center;gap:46px">
 <div class="col" style="flex:1.2"><p class="lead">Aim for a monolayer that is <b>80&ndash;90% confluent</b> at reading time &mdash; crowded enough to show clear CPE, but not so overgrown that the sheet detaches on its own and <b>fakes a positive</b>.
 <br><br>Use a <b>consistent cell number</b> across the whole plate. Uneven seeding is a hidden source of endpoint scatter.</p></div>
 <div class="col" style="flex:1">
   <div class="cards" style="flex-direction:column">
     <div class="dd no"><h3>Too sparse</h3><li style="margin:0">Weak, hard-to-read CPE; fragile monolayer</li></div>
     <div class="dd do"><h3>80&ndash;90% &mdash; just right</h3><li style="margin:0">Even sheet, crisp CPE, reliable scoring</li></div>
     <div class="dd no"><h3>Overgrown</h3><li style="margin:0">Spontaneous detachment mimics infection</li></div>
   </div>
 </div>
</div>
<p class="note" style="margin-top:22px">Many labs pre-seed plates the day before; others add cells and virus together on the same day &mdash; both work, depending on the virus.</p>""",
"Your cells make or break this assay. Seed them so that at the time of reading they form a healthy monolayer that is roughly eighty to ninety percent confluent, crowded enough to show clear C P E, but not so overgrown that the sheet detaches on its own and fakes a positive. Use a consistent cell number across the whole plate; uneven seeding is a hidden source of scatter in your endpoints. Many labs pre-seed plates the day before, or add cells and virus together on the same day, depending on the virus.")

# S7 ---------------------------------------------------------------- plate layout
scene("Setup", f"""
<h2>Plan the <span class="accent">plate map</span></h2>
<div class="row" style="align-items:center;gap:46px">
  <div style="flex:none">{plate_html([
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
    ['pos','pos','pos','pos','pos','neg','neg','neg','ctrl','empty','empty','empty'],
  ])}
  <div class="legend">
     <div class="k"><span class="sw w-pos"></span>CPE +</div>
     <div class="k"><span class="sw w-neg"></span>CPE &ndash;</div>
     <div class="k"><span class="sw w-ctrl"></span>Cell control</div>
     <div class="k"><span class="sw w-empty"></span>Unused</div>
  </div>
  </div>
  <div style="flex:1"><ul class="ticks">
     <li><span class="m">1</span><span><b>Dilutions down the columns</b><small>Each column = one ten-fold dilution step</small></span></li>
     <li><span class="m">2</span><span><b>Replicates across the rows</b><small>8&ndash;10 replicates per dilution is typical &mdash; more is better</small></span></li>
     <li><span class="m">3</span><span><b>Cell-only controls every run</b><small>No virus. They <b>must</b> stay healthy</small></span></li>
  </ul>
  <p class="note" style="margin-top:20px">If controls show CPE &mdash; toxicity, contamination, or sick cells &mdash; the run is <b style="color:var(--red)">invalid</b>.</p></div>
</div>""",
"Plan your plate map before you pipette. A common layout runs each ten fold dilution down the columns and uses the rows as replicates. More replicates per dilution means a tighter, more reproducible endpoint. Eight to ten replicates is typical, and more is better. Always reserve a set of wells as cell only controls that receive no virus. These controls must stay perfectly healthy; if they show C P E, something is wrong, toxicity, contamination, or a sick culture, and the run is invalid.")

# S8 ---------------------------------------------------------------- dilution concept
def tube(h, lbl):
    return f'<div class="tube"><div class="glass"><div class="liq" style="height:{h}px"></div></div><div class="lbl">{lbl}</div></div>'
chain = '<div class="chain">'
hs=[120,96,76,60,48,38,30,24]
for i,h in enumerate(hs):
    chain += tube(h, f"10<sup>-{i+1}</sup>")
    if i<len(hs)-1: chain += '<div class="arrow">&rarr;</div>'
chain += '</div>'
scene("Dilution & plating", f"""
<h2>Ten-fold <span class="accent">serial dilution</span></h2>
<div class="eq">
  <div class="chip"><b>0.5 mL</b> virus</div><div class="arrow" style="margin:0 6px 0 0">+</div>
  <div class="chip"><b>4.5 mL</b> diluent</div><div class="arrow" style="margin:0 6px 0 0">=</div>
  <div class="chip">a <b>10&times;</b> dilution, carried down the series</div>
</div>
{chain}
<p class="note" style="margin-top:16px">Label tubes <b style="color:var(--ink)">10<sup>-1</sup></b> through <b style="color:var(--ink)">10<sup>-8</sup></b>. Each step takes a fixed volume from the previous tube into nine volumes of diluent &mdash; reducing virus concentration ten-fold at every step.</p>""",
"Now the serial dilution. Label your tubes from ten to the minus one down to ten to the minus eight. To make each step, transfer a fixed volume of virus into nine times that volume of diluent. For example, zero point five milliliters of virus into four point five milliliters of medium gives a ten fold dilution. Take from that tube to make the next, and so on down the series. Each step reduces the virus concentration by a factor of ten.")

# S9 ---------------------------------------------------------------- dilution technique DO/DONT
scene("Dilution & plating", """
<h2>Dilution technique: where titers are <span class="accent">won or lost</span></h2>
<div class="row">
  <div class="dd do"><h3>&#9989; Do</h3>
     <li><b>Change the tip</b> at every single dilution step</li>
     <li><b>Mix thoroughly</b> &mdash; pipette up &amp; down several times</li>
     <li>Work <b>most concentrated &rarr; most dilute</b></li>
     <li>Keep virus &amp; diluent <b>cold</b> to preserve titer</li>
  </div>
  <div class="dd no"><h3>&#10060; Don't</h3>
     <li><b>Reuse tips</b> &mdash; carryover inflates every downstream dilution</li>
     <li>Create <b>foam</b> or splash between wells</li>
     <li>Dilute <b>dilute &rarr; concentrated</b> (reverses carryover logic)</li>
     <li>Let samples <b>warm up</b> on the bench</li>
  </div>
</div>
<p class="note" style="margin-top:26px;text-align:center">A sloppy dilution series produces a <b style="color:var(--ink)">beautiful-looking but completely wrong</b> number.</p>""",
"This is where titers are won or lost, so technique matters. Change your pipette tip at every single dilution step. Carrying virus on the outside of a tip inflates every downstream dilution. Mix each tube thoroughly by pipetting up and down several times before moving on, but avoid making foam. Work from the most concentrated tube to the most dilute, never the reverse. And keep your virus and diluent cold to preserve titer. A sloppy dilution series produces a beautiful looking but completely wrong number.")

# S10 ---------------------------------------------------------------- inoculation
scene("Dilution & plating", f"""
<h2>Inoculate the <span class="accent">replicate wells</span></h2>
<div class="row" style="align-items:center;gap:46px">
 <div style="flex:1.2"><ul class="ticks">
   <li><span class="m">&#128167;</span><span><b>Add a fixed volume per well</b><small>Commonly 0.1 mL of each dilution into its replicate wells</small></span></li>
   <li><span class="m">&#8592;</span><span><b>Inoculate most-dilute &rarr; most-concentrated</b><small>Any trace carryover biases clean&rarr;dirty, protecting high dilutions</small></span></li>
   <li><span class="m">&#9898;</span><span><b>Leave cell controls virus-free</b><small>Add medium only &mdash; never inoculum</small></span></li>
 </ul></div>
 <div style="flex:none">{plate_html([
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
    ['neg','neg','neg','pos','pos','pos','pos','pos','pos','pos','ctrl','ctrl'],
 ])}
 <div class="cap">Multichannel transfer, one dilution per column &rarr;</div></div>
</div>""",
"Transfer your dilutions onto the cells. Using a multichannel pipette, add an equal, fixed volume of each dilution, commonly zero point one milliliters per well, into its replicate wells. A good habit is to inoculate from the most dilute to the most concentrated; that way, if a tiny bit of carryover occurs, it biases from clean toward dirty rather than contaminating your clean high dilutions. Don't forget to leave your cell control wells virus free.")

# S11 ---------------------------------------------------------------- incubation
scene("Dilution & plating", """
<h2>Adsorption &amp; <span class="accent">incubation</span></h2>
<div class="steps">
  <div class="s"><div class="no">1</div><h4>Adsorb (optional)</h4><p>Let inoculum adsorb for a set period, then add maintenance medium &mdash; or simply incubate as set up, per your protocol.</p></div>
  <div class="s"><div class="no">2</div><h4>Incubate</h4><p>Hold plates at <b style="color:var(--ink)">37&deg;C</b> in <b style="color:var(--ink)">5% CO<sub>2</sub></b>. Keep humidity up to limit evaporation.</p></div>
  <div class="s"><div class="no">3</div><h4>Wait &mdash; virus-specific</h4><p>From <b style="color:var(--ink)">2&ndash;3 days</b> for fast lytic viruses to <b style="color:var(--ink)">a week+</b> for slow ones.</p></div>
  <div class="s"><div class="no">4</div><h4>Time the read</h4><p>Read when CPE is <b style="color:var(--teal)">well developed</b> &mdash; but <b style="color:var(--amber)">before</b> cell controls start to deteriorate on their own.</p></div>
</div>
<p class="note" style="margin-top:34px;text-align:center">The reading window is a balance: late enough for clear CPE, early enough that your negative baseline is still pristine.</p>""",
"Let the virus adsorb and the infection develop. Depending on your protocol, you may incubate the inoculum on the cells for an adsorption period and then add maintenance medium, or simply incubate the plates as set up. Then hold the plates at thirty seven degrees in five percent C O two and wait. The incubation time is virus specific. It can be two or three days for a fast, lytic virus, or a week or more for a slow one. Read when your C P E is well developed but before your cell controls start to deteriorate on their own.")

# S12 ---------------------------------------------------------------- reading
scene("Reading the plate", """
<h2>Reading day: <span class="accent">score every well</span></h2>
<div class="row">
 <div class="col"><ul class="ticks">
   <li><span class="m">1</span><span><b>Check controls first</b><small>Cell-only wells must be clean &amp; healthy &mdash; your negative reference</small></span></li>
   <li><span class="m">2</span><span><b>Score systematically</b><small>One dilution at a time; mark each well + or &ndash;</small></span></li>
   <li><span class="m">3</span><span><b>Fix a consistent threshold</b><small>Decide what counts as positive &mdash; e.g. any unmistakable CPE &mdash; and apply it identically</small></span></li>
   <li><span class="m">4</span><span><b>Blind a subset if you can</b><small>A second independent reader reduces scoring bias</small></span></li>
 </ul></div>
 <div class="col" style="display:flex;align-items:center;justify-content:center;gap:34px">
   <div style="text-align:center"><div class="scope" id="sa" style="width:240px;height:240px"></div><div class="badge" style="color:var(--teal);margin-top:20px">Negative &mdash; intact</div></div>
   <div style="text-align:center"><div class="scope" id="sb" style="width:240px;height:240px"></div><div class="badge" style="color:var(--red);margin-top:20px">Positive &mdash; CPE</div></div>
 </div>
</div>
<script>
function fill(id,frac){var s=document.getElementById(id);var H='';for(var i=0;i<34;i++){var x=Math.random()*200,y=Math.random()*200,r=Math.random()<frac;H+='<div class="c '+(r?'r':'')+'" style="left:'+x+'px;top:'+y+'px"></div>';}s.innerHTML='<div class="cellmono">'+H+'</div>';}
fill('sa',0.02);fill('sb',0.75);
</script>""",
"Reading day. Under the inverted microscope, examine every well and score it as positive or negative for C P E. First, confirm your cell controls are clean and healthy, that's your negative reference. Then score systematically, one dilution at a time. Be consistent about your threshold: decide what counts as a positive well, for instance, any unmistakable C P E, and apply it the same way to every well. If you can, have a second person read a subset blind to reduce bias.")

# S13 ---------------------------------------------------------------- raw data
scene("Reading the plate", """
<h2>A typical <span class="accent">result</span> &mdash; 10 replicates per dilution</h2>
<table class="data" style="font-size:25px">
 <tr><th>Dilution</th><th>10<sup>-1</sup></th><th>10<sup>-2</sup></th><th>10<sup>-3</sup></th><th>10<sup>-4</sup></th><th>10<sup>-5</sup></th><th>10<sup>-6</sup></th><th>10<sup>-7</sup></th><th>10<sup>-8</sup></th></tr>
 <tr><td class="lab">Infected wells</td><td class="pos">10</td><td class="pos">10</td><td class="pos">10</td><td class="pos">10</td><td class="pos">8</td><td class="pos">6</td><td class="pos">2</td><td class="pos">0</td></tr>
 <tr><td class="lab">Negative wells</td><td class="neg">0</td><td class="neg">0</td><td class="neg">0</td><td class="neg">0</td><td class="neg">2</td><td class="neg">4</td><td class="neg">8</td><td class="neg">10</td></tr>
 <tr><td class="lab">Ratio</td><td>10/10</td><td>10/10</td><td>10/10</td><td>10/10</td><td>8/10</td><td>6/10</td><td>2/10</td><td>0/10</td></tr>
</table>
<div class="row" style="margin-top:34px;gap:28px">
 <div class="dd" style="border-color:rgba(255,107,107,.4);background:linear-gradient(180deg,rgba(255,107,107,.1),transparent)"><h3 style="color:var(--red)">All infected</h3><li style="margin:0">Concentrated dilutions &mdash; every well positive</li></div>
 <div class="dd" style="border-color:rgba(252,194,77,.5);background:linear-gradient(180deg,rgba(252,194,77,.12),transparent)"><h3 style="color:var(--amber)">Transition zone</h3><li style="margin:0">10<sup>-5</sup> to 10<sup>-7</sup> &mdash; the endpoint is in here</li></div>
 <div class="dd" style="border-color:rgba(45,212,191,.4);background:linear-gradient(180deg,rgba(45,212,191,.1),transparent)"><h3 style="color:var(--teal)">None infected</h3><li style="margin:0">Most dilute &mdash; no well positive</li></div>
</div>
<p class="cap">These raw counts are the only numbers the Reed&ndash;Muench calculation needs.</p>""",
"Here's a typical result from a plate with ten replicates per dilution. The most concentrated dilutions infect every well. As you move to higher dilutions, the number of positive wells falls, passing through the transition zone, until the most dilute columns show no infection at all. These raw counts, positives out of total at each dilution, are the only numbers the Reed and Muench calculation needs.")

# S14 ---------------------------------------------------------------- RM intro cumulative
scene("Reed–Muench", """
<h2>Reed&ndash;Muench: the idea of <span class="accent">accumulation</span></h2>
<p class="lead" style="margin-bottom:30px">Pool information from neighboring dilutions by summing counts cumulatively &mdash; this smooths the noisy raw well counts.</p>
<div class="row">
  <div class="dd" style="border-color:rgba(255,107,107,.45);background:linear-gradient(180deg,rgba(255,107,107,.12),transparent)">
    <h3 style="color:var(--red)">&#8593; Infected &mdash; sum upward</h3>
    <li style="margin-bottom:0;font-size:25px">Accumulate from the <b>most dilute end upward</b>. A well infected at a high dilution would also have been infected at every lower dilution.</li>
  </div>
  <div class="dd" style="border-color:rgba(45,212,191,.45);background:linear-gradient(180deg,rgba(45,212,191,.12),transparent)">
    <h3 style="color:var(--teal)">&#8595; Non-infected &mdash; sum downward</h3>
    <li style="margin-bottom:0;font-size:25px">Accumulate from the <b>most concentrated end downward</b> &mdash; the same logic in reverse.</li>
  </div>
</div>
<p class="note" style="margin-top:30px;text-align:center">Accumulating in these two directions is the heart of the method.</p>""",
"Now we calculate the endpoint with the Reed and Muench method. The trick behind it is to pool information from neighboring dilutions by accumulating your counts. Infected wells are summed cumulatively from the most dilute end upward, because a well infected at a high dilution would also have been infected at every lower dilution. Non infected wells are summed cumulatively from the most concentrated end downward, by the same logic in reverse.")

# S15 ---------------------------------------------------------------- cumulative table
scene("Reed–Muench", """
<h2>Build the <span class="accent">cumulative table</span></h2>
<table class="data" style="font-size:24px">
 <tr><th>Dilution</th><th>Infected</th><th>Neg.</th><th>&#8721; Infected &#8593;</th><th>&#8721; Non-inf. &#8595;</th><th>Ratio</th><th>% Infected</th></tr>
 <tr><td class="lab">10<sup>-4</sup></td><td>10</td><td>0</td><td>26</td><td>0</td><td>26/26</td><td>100%</td></tr>
 <tr><td class="lab">10<sup>-5</sup></td><td>8</td><td>2</td><td>16</td><td>2</td><td>16/18</td><td>88.9%</td></tr>
 <tr class="hl"><td class="lab">10<sup>-6</sup></td><td>6</td><td>4</td><td>8</td><td>6</td><td>8/14</td><td><b class="hi">57.1%</b></td></tr>
 <tr class="hl"><td class="lab">10<sup>-7</sup></td><td>2</td><td>8</td><td>2</td><td>14</td><td>2/16</td><td><b class="hi">12.5%</b></td></tr>
 <tr><td class="lab">10<sup>-8</sup></td><td>0</td><td>10</td><td>0</td><td>24</td><td>0/24</td><td>0%</td></tr>
</table>
<p class="note" style="margin-top:26px">For each dilution we now have cumulative infected and non-infected totals. Their ratio &mdash; <b style="color:var(--ink)">infected &divide; total</b>, as a percentage &mdash; is a far smoother estimate of infectivity than the raw counts.</p>
<p class="cap">Dilutions 10<sup>-1</sup>&ndash;10<sup>-3</sup> are all 100% infected and omitted for clarity.</p>""",
"Applying that to our data gives the cumulative columns you see here. For each dilution, we now have a cumulative count of infected and of non infected cultures. From those two running totals, we compute the cumulative ratio, infected over the total, and express it as a percentage. This percentage is a much smoother, more stable estimate of infectivity at each dilution than the raw well counts alone.")

# S16 ---------------------------------------------------------------- find brackets
scene("Reed–Muench", """
<h2>Find where it <span class="accent">crosses 50%</span></h2>
<div class="row" style="align-items:center;gap:40px">
 <div style="flex:1">
   <div class="formula" style="font-size:34px">
     <div style="margin-bottom:22px"><span class="hb">10<sup>-6</sup></span> &rarr; <b class="hi">57.1%</b> infected &nbsp;<span style="color:var(--dim);font-size:26px">(just above 50%)</span></div>
     <div style="height:2px;background:var(--amber);margin:4px 0 22px;box-shadow:0 0 12px var(--amber)"></div>
     <div style="color:var(--amber);font-weight:800;font-size:30px;margin-bottom:22px">&mdash;&mdash; 50% endpoint lies here &mdash;&mdash;</div>
     <div style="height:2px;background:var(--amber);margin:0 0 22px;box-shadow:0 0 12px var(--amber)"></div>
     <div><span class="hb">10<sup>-7</sup></span> &rarr; <b class="hi">12.5%</b> infected &nbsp;<span style="color:var(--dim);font-size:26px">(just below 50%)</span></div>
   </div>
 </div>
 <div style="flex:1"><p class="lead">Scan the <b>% infected</b> column for the 50% crossing.
 <br><br>It falls <b>between 10<sup>-6</sup> and 10<sup>-7</sup></b>. Reed&ndash;Muench estimates exactly where, using a <b style="color:var(--amber)">proportionate distance</b>.</p></div>
</div>""",
"Scan down the percent infected column and find where it crosses fifty percent. In our example, the ten to the minus six dilution is fifty seven point one percent infected, just above fifty, while the next dilution, ten to the minus seven, drops to twelve point five percent, well below fifty. The true fifty percent endpoint therefore lies between these two dilutions. Reed and Muench lets us estimate exactly where, using a proportionate distance.")

# S17 ---------------------------------------------------------------- PD formula
scene("Reed–Muench", """
<h2>The <span class="accent">proportionate distance</span> (PD)</h2>
<div class="formula" style="font-size:33px">
 <div class="big" style="margin-bottom:28px">PD =
   <span class="frac"><span class="n">(% above 50%) &minus; 50</span><span class="d">(% above 50%) &minus; (% below 50%)</span></span>
 </div>
 <div style="margin-bottom:24px;color:var(--mut)">Substituting our bracketing values:</div>
 <div class="big">PD =
   <span class="frac"><span class="n"><span class="hb">57.1</span> &minus; 50</span><span class="d"><span class="hb">57.1</span> &minus; <span class="hb">12.5</span></span></span>
   =
   <span class="frac"><span class="n">7.1</span><span class="d">44.6</span></span>
   = <span class="hi">0.16</span>
 </div>
</div>
<p class="note" style="margin-top:30px">PD tells us how far <b style="color:var(--ink)">between the two bracketing dilutions</b> the 50% point sits &mdash; here, about 16% of the way from 10<sup>-6</sup> toward 10<sup>-7</sup>.</p>""",
"The proportionate distance, or P D, tells us how far between the two bracketing dilutions the fifty percent point falls. The formula is: the percentage just above fifty, minus fifty, divided by the percentage just above fifty minus the percentage just below fifty. Plugging in our numbers: fifty seven point one minus fifty, over fifty seven point one minus twelve point five. That's seven point one divided by forty four point six, which equals approximately zero point one six.")

# S18 ---------------------------------------------------------------- endpoint calc
scene("Reed–Muench", """
<h2>Compute the <span class="accent">endpoint titer</span></h2>
<div class="formula" style="font-size:31px">
 <div style="margin-bottom:22px">log<sub>10</sub> endpoint = <span class="hb">(index of dilution &gt; 50%)</span> + <span class="hi">PD</span> &times; <span class="hg">log(dilution factor)</span></div>
 <div style="color:var(--mut);margin-bottom:22px">Highest dilution &gt; 50% is <b class="hb">10<sup>-6</sup></b> &rarr; index <b class="hb">6</b>&nbsp;&nbsp;&bull;&nbsp;&nbsp;ten-fold steps &rarr; log factor = <b class="hg">1</b></div>
 <div class="big" style="font-size:38px">= <span class="hb">6</span> + <span class="hi">0.16</span> &times; <span class="hg">1</span> = <span style="color:var(--teal);font-weight:800">6.16</span></div>
</div>
<div class="resultbox"><span class="tag">Result</span>&nbsp; Virus diluted <b>10<sup>&minus;6.16</sup></b> reaches the 50% endpoint &nbsp;&rarr;&nbsp; TCID<sub>50</sub> = <b>10<sup>6.16</sup></b> per inoculum volume</div>""",
"Now combine. The highest dilution giving more than fifty percent infection is ten to the minus six, so its index is six. Add the proportionate distance times the log of the dilution factor, and since we used ten fold dilutions, that log is one. Six plus zero point one six times one gives six point one six. So the virus must be diluted ten to the six point one six to reach the fifty percent endpoint. That is a T C I D fifty of ten to the six point one six per inoculated volume.")

# S19 ---------------------------------------------------------------- express per mL
scene("Reed–Muench", """
<h2>Express the titer <span class="accent">per mL</span></h2>
<div class="formula" style="font-size:31px">
 <div style="margin-bottom:20px">Inoculum volume = <b class="hb">0.1 mL</b> per well &rarr; to get <b>per mL</b>, multiply by 10 &nbsp;(<span class="hg">+1 on the log</span>)</div>
 <div class="big" style="font-size:38px">TCID<sub>50</sub>/mL = 10<sup>6.16</sup> &times; 10 = <span style="color:var(--teal);font-weight:800">10<sup>7.16</sup></span> TCID<sub>50</sub>/mL</div>
</div>
<div class="resultbox" style="font-size:36px"><span class="tag">Titer</span>&nbsp; &asymp; <b>1.4 &times; 10<sup>7</sup></b> infectious doses / mL</div>
<p class="note" style="margin-top:26px">Always report the titer <b style="color:var(--ink)">with its units and the method used</b> &mdash; e.g. &ldquo;10<sup>7.16</sup> TCID<sub>50</sub>/mL, Reed&ndash;Muench.&rdquo;</p>""",
"Convert that to a titer per milliliter. We inoculated zero point one milliliters into each well, so to express the titer per milliliter we multiply by ten, that is, we add one to the log. Ten to the six point one six becomes ten to the seven point one six T C I D fifty per milliliter, which is roughly one point four times ten to the seventh infectious doses per milliliter. Always state the titer with its units and the method used.")

# S20 ---------------------------------------------------------------- to PFU
scene("Reed–Muench", """
<h2>Approximating <span class="accent">PFU</span> from TCID<sub>50</sub></h2>
<div class="row" style="align-items:center;gap:40px">
 <div style="flex:1"><p class="lead">By the <b>Poisson statistics</b> of infection, one TCID<sub>50</sub> corresponds on average to about <b style="color:var(--teal)">0.7 PFU</b>.
 <br><br>The conversion factor is <b>0.69</b> (that is, ln 2).</p></div>
 <div style="flex:1"><div class="formula" style="font-size:30px">
   <div style="margin-bottom:18px">PFU/mL &asymp; TCID<sub>50</sub>/mL &times; <span class="hg">0.69</span></div>
   <div class="big">&asymp; 10<sup>7.16</sup> &times; 0.69 &asymp; <span style="color:var(--teal);font-weight:800">1 &times; 10<sup>7</sup></span> PFU/mL</div>
 </div></div>
</div>
<p class="note" style="margin-top:30px;text-align:center">Treat this as an <b style="color:var(--amber)">estimate for comparison</b> &mdash; not a substitute for an actual plaque assay.</p>""",
"You can approximate plaque forming units from T C I D fifty. Because of the Poisson statistics of infection, one T C I D fifty corresponds on average to about zero point seven P F U. The factor is zero point six nine. So our titer of ten to the seven point one six T C I D fifty per milliliter is roughly one times ten to the seventh P F U per milliliter. Treat this as an estimate for comparison, not as a substitute for an actual plaque assay.")

# S21 ---------------------------------------------------------------- tips
scene("Best practice", """
<h2>Tips &amp; tricks that <span class="accent">tighten results</span></h2>
<div class="cards">
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#127777;</span>Pre-warm media</h3><p>Avoid cold-shocking cells when you feed or inoculate.</p></div>
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#128167;</span>Pipette calmly</h3><p>Dilution accuracy is the single largest source of error.</p></div>
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#128202;</span>More replicates</h3><p>The endpoint sharpens as replicate number increases.</p></div>
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#9989;</span>Known positive control</h3><p>A virus of established titer separates an assay problem from a sample problem.</p></div>
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#8617;</span>Back-titrate inoculum</h3><p>Confirm the dose you actually delivered when precision matters.</p></div>
  <div class="card" style="flex:1 1 30%"><h3><span class="icon">&#128203;</span>Document everything</h3><p>Plate maps + raw well scores make results defensible and repeatable.</p></div>
</div>""",
"A few habits that consistently tighten your results. Pre-warm your media to avoid cold shocking the cells. Pipette calmly and consistently, your dilution accuracy is the single largest source of error. Run enough replicates; the endpoint sharpens as replicates increase. Include a known positive control virus of established titer so you can tell an assay problem from a sample problem. And back-titrate your actual inoculum when precision matters, to confirm the dose you really delivered.")

# S22 ---------------------------------------------------------------- pitfalls
scene("Best practice", """
<h2>Common <span class="accent">pitfalls</span> that ruin runs</h2>
<table class="data" style="font-size:24px;text-align:left">
 <tr><th style="text-align:left">Pitfall</th><th style="text-align:left">Fix</th></tr>
 <tr><td class="lab" style="color:var(--red)">Reusing tips between dilutions</td><td style="text-align:left">Fresh tip every step &mdash; the classic carryover error</td></tr>
 <tr><td class="lab" style="color:var(--red)">Overgrown monolayer sloughs off</td><td style="text-align:left">Read at 80&ndash;90% confluence; time seeding to the read</td></tr>
 <tr><td class="lab" style="color:var(--red)">Media toxicity / pH drift</td><td style="text-align:left">Misread as infection &mdash; validate with cell controls</td></tr>
 <tr><td class="lab" style="color:var(--red)">Reading too late</td><td style="text-align:left">Score before cell controls deteriorate</td></tr>
 <tr><td class="lab" style="color:var(--red)">Edge-well evaporation</td><td style="text-align:left">Fill surrounding wells with sterile liquid to buffer</td></tr>
 <tr><td class="lab" style="color:var(--red)">Inconsistent CPE scoring</td><td style="text-align:left">Fix a threshold; blind-read a subset</td></tr>
</table>
<p class="note" style="margin-top:22px;text-align:center">Guard against each of these and your titers become <b style="color:var(--teal)">reproducible</b>.</p>""",
"And the pitfalls that quietly ruin runs. Reusing tips between dilutions, the classic carryover error. Confluent monolayers so overgrown that they slough off and mimic C P E. Media toxicity or p H drift misread as infection. Reading too late, after the cell controls have started dying. Edge well evaporation skewing the outer columns, fill surrounding wells with sterile liquid to buffer against it. And inconsistent C P E scoring between operators. Guard against each of these and your titers become reproducible.")

# S23 ---------------------------------------------------------------- QC
scene("Best practice", """
<h2>Quality control: <span class="accent">validate before you trust</span></h2>
<div class="steps">
  <div class="s"><div class="no">&#9898;</div><h4>Cell-only control</h4><p>Must be clean. Validates that your <b style="color:var(--ink)">cells and media</b> are healthy.</p></div>
  <div class="s"><div class="no">&#9989;</div><h4>Positive control</h4><p>Known-titer virus should land in the expected range. Validates the <b style="color:var(--ink)">assay</b> itself.</p></div>
  <div class="s"><div class="no">&#8617;</div><h4>Back-titration</h4><p>Re-titer the delivered inoculum to confirm your <b style="color:var(--ink)">dilutions</b> were accurate.</p></div>
</div>
<div class="resultbox" style="margin-top:40px;background:linear-gradient(90deg,rgba(255,107,107,.16),rgba(252,194,77,.12));border-color:rgba(255,107,107,.5);font-size:30px">
  <span class="tag" style="color:var(--red)">Rule</span>&nbsp; If any control fails, the titer is <b>not reportable</b> &mdash; no matter how clean the test wells look.</div>""",
"Before you trust any number, check your controls. Cell only wells must be clean, they validate that your cells and media are healthy. A positive control of known titer should land within an expected range, that validates the assay itself. And where possible, a back titration of the delivered inoculum confirms your dilutions were accurate. If any control fails, the titer is not reportable, no matter how clean the test wells look.")

# S24 ---------------------------------------------------------------- recap
scene("Recap", """
<h2>The <span class="accent">full workflow</span>, end to end</h2>
<div class="row">
 <div class="col"><ul class="ticks">
   <li><span class="m">1</span><span><b>Prepare a healthy, even monolayer</b></span></li>
   <li><span class="m">2</span><span><b>Careful 10-fold serial dilutions</b><small>Change tips every step</small></span></li>
   <li><span class="m">3</span><span><b>Inoculate replicates + cell controls</b></span></li>
   <li><span class="m">4</span><span><b>Incubate until CPE is well developed</b></span></li>
 </ul></div>
 <div class="col"><ul class="ticks">
   <li><span class="m">5</span><span><b>Score every well + / &ndash;</b></span></li>
   <li><span class="m">6</span><span><b>Build the cumulative Reed&ndash;Muench table</b></span></li>
   <li><span class="m">7</span><span><b>Bracket 50%, find PD, read off TCID<sub>50</sub></b></span></li>
   <li><span class="m">8</span><span><b>Express per mL with units &amp; method</b></span></li>
 </ul></div>
</div>""",
"Let's recap the whole workflow. Prepare a healthy, even monolayer. Make careful ten fold serial dilutions, changing tips every step. Inoculate replicate wells and include cell controls. Incubate until C P E is well developed. Score every well positive or negative. Build the cumulative Reed and Muench table, find the dilutions bracketing fifty percent, compute the proportionate distance, and read off the T C I D fifty. Then express it per milliliter with its units.")

# S25 ---------------------------------------------------------------- outro
scene("Recap", """
<div class="kicker">Thanks for watching</div>
<h1 class="big" style="font-size:78px">Robust, reproducible<br>infectious titers
<span class="sub">Done carefully &mdash; clean controls, disciplined pipetting, consistent scoring &mdash; the TCID<sub>50</sub> assay gives you a dependable measure of infectious virus.</span></h1>
<div class="cards" style="margin-top:38px">
  <span class="badge" style="color:var(--teal)">&#9679; Document plate maps &amp; raw scores</span>
  <span class="badge" style="color:var(--amber)">&#9679; Work at the right biosafety level</span>
  <span class="badge" style="color:var(--blue)">&#9679; Report titer with its method</span>
</div>""",
"That's the T C I D fifty assay, end to end. Done carefully, with clean controls, disciplined pipetting, and consistent scoring, it gives you a robust, reproducible measure of infectious virus titer. Document your plate maps and raw well scores alongside the final number, work at the appropriate biosafety level, and your results will stand up to scrutiny. Thanks for watching.")

# ---------------------------------------------------------------- emit
TOTAL = len(SC)
manifest = []
os.makedirs(os.path.join(OUT,"scenes"), exist_ok=True)
for i,s in enumerate(SC):
    no=i+1
    prog = 100.0*no/TOTAL
    htmldoc = frame(no, TOTAL, s["chapter"], s["body"], prog)
    p = os.path.join(OUT,"scenes",f"scene{no:02d}.html")
    with open(p,"w") as f: f.write(htmldoc)
    manifest.append(dict(no=no, html=p, narration=s["narration"], chapter=s["chapter"]))
with open(os.path.join(OUT,"manifest.json"),"w") as f:
    json.dump(manifest,f,indent=1)
print(f"Wrote {TOTAL} scenes. Total narration words: {sum(len(m['narration'].split()) for m in manifest)}")

"""Assembles index.html and compositions/*.html from tools/src.

Scene lengths follow the voiceover: each scene holds its narration line
(starting VO_IN seconds in) plus a tail. Re-run after changing the voice
files or any source scene:  python3 tools/build.py
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "src"
VO_IN = 0.7
TAIL = 1.1
EXTRA = {"s01": 1.6, "s10": 3.2}  # room for the title cards

LIB = (SRC / "_lib.js").read_text()
DEFS = (SRC / "_defs.svg").read_text()


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout
    return float(out)


scenes = []
t = 0.0
for i in range(1, 11):
    sid = f"s{i:02d}"
    vo = ROOT / "assets" / "voice" / f"vo{i:02d}.wav"
    d = round(VO_IN + dur(vo) + TAIL + EXTRA.get(sid, 0), 2)
    scenes.append({"id": sid, "start": round(t, 2), "dur": d, "vo": f"assets/voice/vo{i:02d}.wav", "vodur": dur(vo)})
    t += d
TOTAL = round(t, 2)


def fill(text, sid, d):
    text = text.replace("<!--DEFS-->", DEFS.replace('id="P-', f'id="{sid}-'))
    text = text.replace("/*LIB*/", f'const P = "{sid}";\n' + LIB)
    text = text.replace("__D__", f"{d}").replace("__VO__", f"{VO_IN}")
    return text.replace("__P__", sid)


(ROOT / "compositions").mkdir(exist_ok=True)
for s in scenes:
    src = (SRC / f"{s['id']}.html").read_text()
    (ROOT / "compositions" / f"{s['id']}.html").write_text(fill(src, s["id"], s["dur"]))

# Snow strength through the film: (scene, local time, opacity)
SNOW = [("s01", 0, 1), ("s01", 15.5, 1), ("s02", 0.5, 0), ("s03", 12, 0), ("s04", 0.0, 0), ("s04", 9.6, 0),
        ("s04", 10.4, 0.9), ("s04", 19.6, 0.9), ("s04", 20.3, 0), ("s05", 8.6, 0), ("s05", 9.4, 0.7),
        ("s06", 0.5, 0.75), ("s07", 0.5, 0.8), ("s08", 0.2, 0), ("s08", 6.4, 0), ("s08", 7.2, 0.85),
        ("s09", 0.4, 0.15), ("s10", 0.4, 1)]
starts = {s["id"]: s["start"] for s in scenes}
keys = [[round(starts[sc] + lt, 2), op] for sc, lt, op in SNOW]
for name in ("snow", "grade"):
    src = (SRC / f"_{name}.html").read_text()
    src = src.replace("__TOTAL__", f"{TOTAL}").replace("__KEYS__", json.dumps(keys))
    (ROOT / "compositions" / f"{name}.html").write_text(src)

# Sound placement, in film seconds
fire_scenes = {"s04": [(0.0, 9.8), (19.4, None)], "s08": [(0.0, 6.6)], "s05": [(0.0, 8.8)], "s03": [(0.0, None)]}
sparkle_at = [("s04", VO_IN + 15.4), ("s04", VO_IN + 17.6), ("s04", VO_IN + 21.5), ("s05", VO_IN + 10.8)]
whoosh_at = [("s08", 3.4)]

hosts, audio = [], []
for s in scenes:
    hosts.append(f'''      <div id="{s['id']}" class="clip" data-composition-id="{s['id']}" data-composition-src="compositions/{s['id']}.html"
        data-start="{s['start']}" data-duration="{s['dur']}" data-track-index="1" data-track-kind="graphics"
        data-width="1920" data-height="1080"></div>''')
    audio.append(f'''      <audio id="vo-{s['id']}" class="clip" src="{s['vo']}" data-start="{round(s['start'] + VO_IN, 2)}"
        data-duration="{round(s['vodur'], 2)}" data-track-index="5" data-volume="1"></audio>''')
n = 0
for sc, spans in fire_scenes.items():
    s = next(x for x in scenes if x["id"] == sc)
    for a, b in spans:
        b = s["dur"] if b is None else b
        n += 1
        audio.append(f'''      <audio id="fire-{n}" class="clip" src="assets/sfx/fire-bed.mp3" data-start="{round(s['start'] + a, 2)}"
        data-duration="{round(b - a, 2)}" data-media-start="{(n * 3.7) % 6:.1f}" data-track-index="{7 + (n % 2)}" data-volume="0.32" data-fade-in="0.6" data-fade-out="0.8"></audio>''')
for k, (sc, lt) in enumerate(sparkle_at):
    audio.append(f'''      <audio id="sparkle-{k + 1}" class="clip" src="assets/sfx/sparkle.mp3" data-start="{round(starts[sc] + lt, 2)}"
        data-duration="1.8" data-track-index="9" data-volume="0.22"></audio>''')
for k, (sc, lt) in enumerate(whoosh_at):
    audio.append(f'''      <audio id="whoosh-{k + 1}" class="clip" src="assets/sfx/whoosh-cinematic.mp3" data-start="{round(starts[sc] + lt, 2)}"
        data-duration="5.54" data-track-index="9" data-volume="0.3"></audio>''')

index = f'''<!doctype html>
<html lang="en"
  data-composition-variables='[
    {{"id":"color-night","type":"color","label":"Night","default":"#070b14"}},
    {{"id":"color-fire","type":"color","label":"Firelight","default":"#ffb04a"}},
    {{"id":"font-display","type":"string","label":"Display font","default":"EB Garamond"}}
  ]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>The True Story of Saint Nicholas</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --color-night: #070b14; --color-fire: #ffb04a; --font-display: "EB Garamond"; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: var(--color-night); }}
      #root {{ position: relative; width: 100%; height: 100%; background: var(--color-night); overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
      <div id="snow" class="clip" data-composition-id="snow" data-composition-src="compositions/snow.html"
        data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="graphics"
        data-width="1920" data-height="1080" style="z-index: 20"></div>
      <div id="grade" class="clip" data-composition-id="grade" data-composition-src="compositions/grade.html"
        data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="graphics"
        data-width="1920" data-height="1080" style="z-index: 30"></div>
      <audio id="wind" class="clip" src="assets/sfx/wind-bed.mp3" data-start="0" data-duration="{TOTAL}"
        data-track-index="6" data-volume="0.3" data-fade-in="2" data-fade-out="3"></audio>
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
(ROOT / "index.html").write_text(index)
print(json.dumps({"total": TOTAL, "scenes": [(s["id"], s["start"], s["dur"]) for s in scenes]}))

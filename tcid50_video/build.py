# -*- coding: utf-8 -*-
"""Build the TCID50 video: Piper TTS per scene -> per-scene clip -> concat."""
import json, os, subprocess, sys, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(ROOT, "..", "..", "..", "tmp", "x")  # placeholder, set below
VOICE_ONNX = "/tmp/claude-0/s/136644771139/scratchpad/voices/ryan/en-us-ryan-medium.onnx"
AUD = os.path.join(ROOT, "audio")
CLIP = os.path.join(ROOT, "clips")
FR = os.path.join(ROOT, "frames")
for d in (AUD, CLIP): os.makedirs(d, exist_ok=True)

LENGTH_SCALE = "1.04"      # slightly deliberate pace
SENT_SIL     = "0.38"      # pause between sentences (s)
LEAD, TAIL   = 0.35, 0.75  # silence padding around narration (s)
FADE         = 0.32        # video + audio fade (s)

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write("CMD FAIL: " + " ".join(cmd) + "\n" + r.stderr[-1500:] + "\n")
        raise SystemExit(1)
    return r

def dur(path):
    r = run(["ffprobe","-v","error","-show_entries","format=duration",
             "-of","default=noprint_wrappers=1:nokey=1", path])
    return float(r.stdout.strip())

def tts(text, out):
    # piper reads text on stdin, writes wav to -f
    p = subprocess.run(
        ["piper","-m",VOICE_ONNX,"-f",out,
         "--length_scale",LENGTH_SCALE,"--sentence_silence",SENT_SIL],
        input=text, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write("PIPER FAIL\n"+p.stderr[-1500:]+"\n"); raise SystemExit(1)

def main(subset=None):
    man = json.load(open(os.path.join(ROOT,"manifest.json")))
    if subset: man = [m for m in man if m["no"] in subset]
    concat_lines = []
    total = 0.0
    for m in man:
        no = m["no"]; tag = f"{no:02d}"
        raw = os.path.join(AUD, f"s{tag}_raw.wav")
        pad = os.path.join(AUD, f"s{tag}.wav")
        clip = os.path.join(CLIP, f"s{tag}.mp4")
        frame = os.path.join(FR, f"scene{tag}.png")
        # 1) TTS
        tts(m["narration"], raw)
        # 2) normalize loudness + pad with silence lead/tail + resample 48k stereo
        run(["ffmpeg","-y","-i",raw,
             "-af", (f"loudnorm=I=-16:TP=-1.5:LRA=11,"
                     f"adelay={int(LEAD*1000)}|{int(LEAD*1000)},"
                     f"apad=pad_dur={TAIL},aresample=48000"),
             "-ac","2","-ar","48000", pad])
        d = dur(pad)
        total += d
        # 3) build clip: still image for audio duration, crisp downscale, gentle fades
        vf = (f"scale=1920:1080:flags=lanczos,format=yuv420p,"
              f"fade=t=in:st=0:d={FADE},fade=t=out:st={d-FADE:.3f}:d={FADE}")
        af = f"afade=t=in:st=0:d=0.2,afade=t=out:st={d-0.3:.3f}:d=0.3"
        run(["ffmpeg","-y","-loop","1","-framerate","30","-t",f"{d:.3f}","-i",frame,
             "-i",pad,
             "-vf",vf,"-af",af,
             "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",
             "-c:a","aac","-b:a","192k","-r","30","-shortest", clip])
        concat_lines.append(f"file '{clip}'")
        print(f"scene {tag}: {d:5.1f}s  (running {int(total//60)}:{total%60:04.1f})")
    # 4) concat
    listf = os.path.join(CLIP, "list.txt")
    open(listf,"w").write("\n".join(concat_lines)+"\n")
    out = os.path.join(ROOT, "TCID50_assay_guide.mp4")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",listf,
         "-c","copy","-movflags","+faststart", out])
    print(f"\nTOTAL: {int(total//60)}:{total%60:04.1f}  ->  {out}")
    print("size:", round(os.path.getsize(out)/1e6,1), "MB")

if __name__ == "__main__":
    subset = None
    if len(sys.argv) > 1:
        subset = set(int(x) for x in sys.argv[1:])
    main(subset)

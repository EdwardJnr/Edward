"""Studio treatment for the avatar reels: framed talking clip, voice meter, word-synced captions,
code chips, steps and a call to action, then the logo end card. Timings come from the transcript."""
import sys, json, subprocess, shutil, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, "/home/user/katungo_bots"); sys.path.insert(0, str(Path(__file__).parent))
from playwright.sync_api import sync_playwright
from app.reels import music
from app.reels.studio import render_cover
from build_avatar import end_card

CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
D = Path("/home/user/Edward/katungo-video/december/avatar")

def timeline(cfg):
    W = cfg["words"]  # [(text, start, end)]
    def span(i, j): return W[i][1], W[j][2]
    ph = []
    for (i, j, size, acc) in cfg["phrases"]:
        acc = set(acc)
        s, e = span(i, j)
        ph.append(dict(**{"in": {int(k): v for k, v in cfg.get("phrase_in", {}).items()}.get(i, s - .05)}, out=e + .35, size=size,
                       words=[dict(t=W[k][0], s=W[k][1], a=(k in acc)) for k in range(i, j + 1)]))
    for a, b in zip(ph, ph[1:]):
        a["out"] = min(a["out"], b["in"])
    chips = [dict(n=f"0{n+1}", text=t, s=W[i][1] - .05, y=1370 + n * 92) for n, (t, i) in enumerate(cfg["chips"])]
    steps = [dict(n=str(n + 1), text=t, s=W[i][1] - .05, y=1370 + n * 150) for n, (t, i) in enumerate(cfg["steps"])]
    return dict(tag=cfg["tag"], phrases=ph, chips=chips, chipsOut=cfg["chips_out"], steps=steps, stepsOut=cfg["steps_out"],
                cta=dict(text=cfg["cta"], sub=cfg["cta_sub"], s=W[cfg["cta_i"]][1] - .05, s2=W[cfg["cta_sub_i"]][1] - .05))

def build(name, cfg, raw, mood, cover_text, label="Intelligent Advisory"):
    w = Path(tempfile.mkdtemp(prefix="st-"))
    try:
        (w / "fr").mkdir(); (w / "out").mkdir()
        subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-vf","fps=30,scale=720:1280","-q:v","3",f"{w}/fr/f%04d.jpg"],check=True)
        n = len(list((w / "fr").glob("*.jpg")))
        dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",raw]).decode())
        pcm = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",raw,"-vn","-ac","1","-ar","16000","-f","s16le","-"]), dtype="<i2").astype(float)
        hop = 16000 // 30; rms = np.array([np.sqrt(np.mean(pcm[i*hop:(i+1)*hop] ** 2) + 1e-9) for i in range(n)]); amp = np.clip(rms / np.percentile(rms, 95), 0, 1)
        tl = timeline(cfg); tl["frames"] = (w / "fr").as_uri()
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=CH, args=["--allow-file-access-from-files"])
            p = b.new_page(viewport={"width": 1080, "height": 1920})
            p.goto((D / "stage.html").as_uri()); p.evaluate("document.fonts.ready")
            p.evaluate("document.fonts.load('700 60px Poppins')")
            p.evaluate("t => window.load(t)", tl)
            for i in range(1, n + 1):
                p.evaluate("([t,i,a]) => window.seek(t,i,a)", [(i - 1) / 30, i, float(amp[i - 1])])
                p.screenshot(path=f"{w}/out/s{i:04d}.jpg", type="jpeg", quality=90)
            if name == "dec10" or True:
                p.evaluate("([t,i,a]) => window.seek(t,i,a)", [1.0, 31, 0.0])
            b.close()
        m = end_card(cfg["end_tag"], str(w))
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{w}/out/s%04d.jpg","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",f"{w}/main.mp4"],check=True)
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{w}/e%04d.jpg","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-r","30",f"{w}/end.mp4"],check=True)
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/main.mp4","-i",f"{w}/end.mp4","-filter_complex","[0:v][1:v]concat=n=2:v=1[v]","-map","[v]","-c:v","libx264","-crf","20","-pix_fmt","yuv420p",f"{w}/v.mp4"],check=True)
        total = n / 30 + 2.2
        sfx = [("pop", c["s"] + .05) for c in tl["chips"]] + [("chime", s["s"] + .05) for s in tl["steps"]] + [("chime", tl["cta"]["s"] + .05), ("tick", .35), ("riser", max(0, n / 30 - 1.0), 1.0)]
        music.score(f"{w}/bed.wav", total, n / 30, mood=mood, sfx=sfx, cuts=[tl["chipsOut"], tl["cta"]["s"]])
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/v.mp4","-i",raw,"-i",f"{w}/bed.wav","-filter_complex",
            f"[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={total},volume=1.6,asplit=2[voice][vsc];[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.3[bed];[bed][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
            "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-t",f"{total:.2f}",f"{D}/{name}_studio.mp4"],check=True)
    finally:
        shutil.rmtree(w, ignore_errors=True)
    print(name, "ok")

W10 = [("Five",.24,.46),("creative",.52,.9),("codes",.98,1.32),("turn",1.42,1.66),("one",1.78,1.94),("Claude",2.04,2.24),("conversation",2.3,2.92),("into",3.04,3.26),("promotion.",3.32,3.84),
       ("Ad",4.28,4.4),("creative,",4.48,4.98),("offer",5.28,5.48),("card,",5.58,5.84),("carousel",6.26,6.68),("cover,",6.78,7.02),("reel",7.44,7.6),("cover,",7.7,7.94),("testimonial",8.32,8.9),("card.",9,9.28),
       ("Paste",9.94,10.2),("one,",10.32,10.48),("add",10.92,11.06),("your",11.1,11.18),("photo",11.24,11.58),("and",11.86,11.96),("ask.",12.08,12.36),
       ("Book",12.76,12.9),("a",12.94,12.98),("session",13.04,13.42),("and",13.6,13.7),("we",13.76,13.84),("will",13.88,14),("train",14.06,14.4),("your",14.46,14.58),("team",14.62,14.86)]
CFG = {
 "dec10": dict(words=W10, tag="Creative codes", phrases=[(0,2,100,{1,2}),(3,8,78,{8})],
    phrase_in={"3":1.38}, chips=[("ad creative",9),("offer card",11),("carousel cover",13),("reel cover",15),("testimonial card",17)], chips_out=9.8,
    steps=[("Paste a code",19),("Add your photo",21),("Ask",25)], steps_out=12.6, cta="Book a team session", cta_i=26, cta_sub="We will train your team.", cta_sub_i=31,
    end_tag="Book a team session."),
}
if __name__ == "__main__":
    name = sys.argv[1]
    if name == "dec17":
        CFG["dec17"] = json.loads((D / "cfg17.json").read_text()); CFG["dec17"]["chips"] = [tuple(x) for x in CFG["dec17"]["chips"]]; CFG["dec17"]["steps"] = [tuple(x) for x in CFG["dec17"]["steps"]]; CFG["dec17"]["words"] = [tuple(x) for x in CFG["dec17"]["words"]]
    build(name, CFG[name], str(D / f"{name}_raw.mp4"), mood={"dec10": "piano", "dec17": "electronic"}[name], cover_text=None)

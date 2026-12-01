"""Avatar explainer: Higgsfield talking clip + Katungo logo end card + quiet bed under the voice + photo cover."""
import sys, subprocess, shutil, tempfile
from pathlib import Path
sys.path.insert(0, "/home/user/katungo_bots")
from playwright.sync_api import sync_playwright
from app.reels import music
from app.reels.studio import ASSETS, render_cover
from app.reels.spec import normalise

CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
D = Path("/home/user/Edward/katungo-video/december/avatar")

def end_card(tag, out_dir):
    spec = normalise({"scenes": [{"type": "statement", "text": "x", "dur": 15}], "end_tag": tag})
    E = spec["end_at"]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CH, args=["--allow-file-access-from-files"])
        p = b.new_page(viewport={"width": 1080, "height": 1920})
        p.goto((ASSETS / "studio.html").as_uri()); p.evaluate("document.fonts.ready")
        p.evaluate("s => window.loadReel(s)", spec)
        n = int(2.2 * 30)
        for i in range(n):
            p.evaluate("t => window.seek(t)", E + 0.05 + i / 30)
            p.screenshot(path=f"{out_dir}/e{i:04d}.jpg", type="jpeg", quality=92)
        b.close()
    return n

def build(name, raw, tag, mood, cover):
    w = Path(tempfile.mkdtemp(prefix="av-"))
    try:
        n = end_card(tag, w)
        subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{w}/e%04d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-r","30",f"{w}/end.mp4"],check=True)
        dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",raw]).decode())
        total = dur + 2.2
        music.score(f"{w}/bed.wav", total, dur, mood=mood)
        subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-vf","scale=1080:1920:flags=lanczos,fps=30,format=yuv420p","-an","-c:v","libx264","-crf","18",f"{w}/main.mp4"],check=True)
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/main.mp4","-i",f"{w}/end.mp4","-filter_complex","[0:v][1:v]concat=n=2:v=1[v]","-map","[v]","-c:v","libx264","-crf","20","-pix_fmt","yuv420p",f"{w}/v.mp4"],check=True)
        # voice from the clip, bed at low level, ducked further while he speaks
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/v.mp4","-i",raw,"-i",f"{w}/bed.wav","-filter_complex",
            f"[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={total},volume=1.6,asplit=2[voice][vsc];[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.22[bed];[bed][vsc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];[voice][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
            "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-t",f"{total:.2f}",f"{D}/{name}.mp4"],check=True)
    finally:
        shutil.rmtree(w, ignore_errors=True)
    cover = dict(cover); cover["image"] = Path(cover.pop("image_path")).resolve().as_uri()
    render_cover(cover, f"{D}/{name}.jpg", CH)
    print(name, "ok")

if __name__ == "__main__":
    name = sys.argv[1]
    cfg = {
      "dec10": dict(raw=f"{D}/dec10_raw.mp4", tag="Book a team session.", mood="piano",
                    cover=dict(label="Intelligent Advisory", text="Five codes./One conversation.", image_path=f"{D}/dec10_frame.jpg")),
      "dec17": dict(raw=f"{D}/dec17_raw.mp4", tag="Book a team session.", mood="electronic",
                    cover=dict(label="Intelligent Advisory", text="Five more codes./Your December rush.", image_path=f"{D}/dec17_frame.jpg")),
    }[name]
    build(name, **cfg)

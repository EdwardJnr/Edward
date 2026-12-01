import sys, subprocess, shutil, tempfile
from pathlib import Path
sys.path.insert(0, "/home/user/katungo_bots"); sys.path.insert(0, "/home/user/Edward/katungo-video/december/avatar")
from PIL import Image, ImageFilter
from app.reels import music
from app.reels.studio import render_cover
from build_avatar import end_card
D = Path("/home/user/Edward/katungo-video/december/film")
CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
raw = D / "dec03_raw.mp4"
w = Path(tempfile.mkdtemp(prefix="film-"))
try:
    # logo with a soft shadow: top-left, ~34% of the width, below the top 13%
    logo = Image.open("/home/user/Edward/brand/katungo-logo-white-wordmark.png").convert("RGBA")
    lw = int(1080 * .34); lh = int(logo.height * lw / logo.width); logo = logo.resize((lw, lh), Image.LANCZOS)
    pad = 40; canvas = Image.new("RGBA", (lw + 2 * pad, lh + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); a = logo.split()[3].point(lambda v: int(v * .75)); blk = Image.new("RGBA", logo.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh.paste(blk, (pad, pad), blk); sh = sh.filter(ImageFilter.GaussianBlur(10)); canvas = Image.alpha_composite(canvas, sh); canvas.alpha_composite(logo, (pad, pad)); canvas.save(w / "logo.png")
    x, y = int(1080 * .06) - pad, int(1920 * .13) + 10 - pad
    n = end_card("Story to scale.", str(w))
    subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-i",f"{w}/e%04d.jpg","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-r","30",f"{w}/end.mp4"],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(raw),"-i",f"{w}/logo.png","-t","18.2","-filter_complex",
        f"[0:v]scale=1080:1920:flags=lanczos,fps=30[v];[v][1:v]overlay={x}:{y}:format=auto,format=yuv420p[o]","-map","[o]","-an","-c:v","libx264","-crf","17",f"{w}/main.mp4"],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/main.mp4","-i",f"{w}/end.mp4","-filter_complex","[0:v][1:v]xfade=transition=fade:duration=0.4:offset=17.8[v]","-map","[v]","-c:v","libx264","-crf","19","-pix_fmt","yuv420p",f"{w}/v.mp4"],check=True)
    music.score_earthy(f"{w}/bed.wav", 20.0, 17.8)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{w}/v.mp4","-i",str(raw),"-i",f"{w}/bed.wav","-filter_complex",
        "[1:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:18.0,afade=t=out:st=17.4:d=0.6,apad=whole_dur=20,volume=0.9[nat];[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.85[bed];[nat][bed]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
        "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-t","20.0",str(D / "dec03_studio.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss","13.5","-i",str(raw),"-frames:v","1","-q:v","2",str(D / "dec03_frame.jpg")],check=True)
finally:
    shutil.rmtree(w, ignore_errors=True)
render_cover(dict(label="Photography & Film", text="Show the hands,/not just the product.", image=(D / "dec03_frame.jpg").resolve().as_uri()), str(D / "dec03.jpg"), CH)
print("film ok")

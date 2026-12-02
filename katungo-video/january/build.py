import sys
sys.path.insert(0, "/home/user/katungo_bots")
from app.reels.studio import PlaywrightStudio
D = "/home/user/Edward/katungo-video/january"
CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
P = lambda n: f"{D}/photos/{n}"
specs = {
 "jan05": dict(mood="pulse", end_tag="Find the right customers.", cover=dict(label="Intelligent Advisory", text="Who paid you/most in 2026?", image_path=P("shop.png")), scenes=[
   dict(type="hook", text="Who paid you/*most* in 2026?"),
   dict(type="statement", text="Not the/biggest invoice.", dur=2.8),
   dict(type="pills", text="Your best customers:", items=["Paid on time", "Came back twice", "Sent a friend"], dur=6),
   dict(type="statement", text="Write down/*their names.*", dur=3.2),
   dict(type="statement", text="Tell us how many/you found.", dur=3)]),
}
only = sys.argv[1:] or list(specs)
st = PlaywrightStudio(chromium_path=CH)
for k in only:
    r = st.render(specs[k], [], f"{D}/{k}.mp4"); print(k, r.duration, r.cover_path)

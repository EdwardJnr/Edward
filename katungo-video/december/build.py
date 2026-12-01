import sys, json
sys.path.insert(0, "/home/user/katungo_bots")
from app.reels.studio import PlaywrightStudio
D = "/home/user/Edward/katungo-video/december"
CH = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
P = lambda i: f"{D}/photos/p{i}.png"
specs = {
 "dec08": dict(mood="pulse", end_tag="Book a team session.", cover=dict(label="Intelligent Advisory", text="AI will not/replace your team.", image_path=P(0)), scenes=[
   dict(type="hook", text="AI will not/replace your team."),
   dict(type="statement", text="A team that/*uses it*", dur=2.5),
   dict(type="statement", text="will outpace one/that does not.", dur=3.5),
   dict(type="pills", text="One saved hour at a time.", items=["1 hour back", "2 hours back", "3 hours back"])]),
 "dec14": dict(mood="electronic", end_tag="Set up properly.", cover=dict(label="Intelligent Advisory", text="Why AI matters/in 20 seconds.", image_path=P(1)), scenes=[
   dict(type="hook", text="Why AI/*matters.*"),
   dict(type="phone", text="It answers customers/while you sleep.", clock="02:14", items=[{"from":"New enquiry","text":"Do you do weddings?"},{"from":"Katungo","text":"Yes. Here are our packages."},{"from":"New enquiry","text":"Great, booking now."}]),
   dict(type="statement", text="It turns one photograph/into a *month of content.*", dur=4),
   dict(type="steps", text="It shows which enquiries/become sales.", items=["Enquiry","Quote","Sale"]),
   dict(type="statement", text="Set up *properly.*", dur=2.5)]),
 "dec23": dict(mood="piano", end_tag="Start with the customer.", cover=dict(label="Story to Scale", text="Three questions/before 2027.", image_path=P(2)), scenes=[
   dict(type="hook", text="Three questions/before *2027.*"),
   dict(type="pills", text="", items=["1. Who are your best customers?","2. Why do they choose you?","3. How will you reach them?"], dur=8),
   dict(type="statement", text="Start with the/*customer.*", dur=3)]),
 "dec31": dict(mood="celebrate", end_tag="Ready for 2027.", cover=dict(label="Katungo", text="Thank you/for 2026.", image_path=P(3)), scenes=[
   dict(type="hook", text="2026/became *2027.*", dur=4),
   dict(type="statement", text="To the clients, partners/and friends who made/2026 *real.*", dur=4.5),
   dict(type="statement", text="Thank you.", dur=3),
   dict(type="statement", text="We are ready/for *2027.*", dur=3.5)]),
}
only = sys.argv[1:] or list(specs)
st = PlaywrightStudio(chromium_path=CH)
for k in only:
    r = st.render(specs[k], [], f"{D}/{k}.mp4")
    print(k, r.duration, r.cover_path)

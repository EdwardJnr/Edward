import sys; sys.path.insert(0, "/home/user/Edward/katungo-social/december")
from build_social import *
P = lambda n: (OUT / "photos" / n).as_uri()
render("dec21", [slide("single", 1, 1, img=P("edward.jpg"), eyebrow="Photography & Film", h="A year of/*real moments.*", size=104)])
n = 4
render("dec24", [
  slide("cover", 1, n, pill="Design & Branding", h="Thank you for *the year.*", sub="From everyone at Katungo, in Harare.", sy=860, size=108),
  slide("card", 2, n, pill="This year", kick="What we made", body="Reels with their own soundtracks, carousels, covers and captions, all made, checked and scheduled in one studio. A <b>content system built for Katungo</b>, and ready for your business too.", top=330),
  slide("card", 3, n, pill="Our dates", kick="Over the break", body="<b>We close</b> on Thursday 24 December.<br><br><b>We reopen</b> on Monday 4 January.", top=330),
  slide("cta", 4, n, pill="Before we go", h="Start 2027 *with us.*", sub="Message us before we close, and we will begin in the first week of January.", cta="Message us", sy=720),
])

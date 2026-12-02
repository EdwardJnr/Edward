import sys; sys.path.insert(0, "/home/user/Edward/katungo-social/december")
import build_social as B
from pathlib import Path
B.OUT = Path("/home/user/Edward/katungo-social/january")
slide, render = B.slide, B.render
P = lambda n: (B.OUT / "photos" / n).as_uri()
n = 8
render("jan06", [
  slide("cover", 1, n, pill="Design & Branding", h="Six things to sort before your *first post* of 2027.", sub="Small jobs. One consistent brand.", sy=900, size=96),
  slide("point", 2, n, no="1", h="Your *logo files.*", sub="Keep the original, a transparent PNG and a one-colour version. Know where they are."),
  slide("point", 3, n, no="2", h="Your *colours.*", sub="Write down the exact colour codes. “Green” is not a brand colour."),
  slide("point", 4, n, no="3", h="Your *fonts.*", sub="One for headlines and one for body text. Name them and keep the files."),
  slide("point", 5, n, no="4", h="Your *templates.*", sub="One layout each for a post, a story and a quote. Change the words, not the design."),
  slide("point", 6, n, no="5", h="Your *profile picture.*", sub="The same image and name on every platform, so customers know it is you."),
  slide("point", 7, n, no="6", h="Your *contact details.*", sub="One phone number, one email and one address, written the same way everywhere."),
  slide("cta", 8, n, pill="Design & Branding", h="Want it *checked?*", sub="We will review your brand in a short call.", cta="Message us for a brand review"),
])
render("jan08", [slide("single", 1, 1, img=P("baker.png"), eyebrow="Photography & Film", h="Book the/first shoot/*of the year.*", size=100)])
render("jan08wa", [slide("single_tall", 1, 1, img=P("baker.png"), eyebrow="Photography & Film", h="Book the first/shoot of/*the year.*", size=104, cta="Message me here")])

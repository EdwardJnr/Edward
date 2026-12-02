import sys; sys.path.insert(0, "/home/user/Edward/katungo-social/december")
from build_social import *
P = lambda n: (OUT / "photos" / n).as_uri()
n = 7
render("dec02", [
  slide("cover", 1, n, pill="Design & Branding", h="Written for months. Read for *minutes.*", sub="Seven ideas for a year-end report people will finish.", sy=900, size=100),
  slide("point", 2, n, no="1", h="Lead with the *result.*", sub="The first page says what changed this year, in one sentence."),
  slide("point", 3, n, no="2", h="One idea per *page.*", sub="If a page needs three subheadings, it is two pages."),
  slide("point", 4, n, no="3", h="Numbers need a *picture.*", sub="One clear chart does more than a table of twelve rows."),
  slide("photo", 5, n, img=P("report.png"), eyebrow="Real faces, real work", h="Show the *people.*", size=96),
  slide("point", 6, n, no="5", h="Design for the *phone.*", sub="Most readers will open the PDF on a phone before they ever print it."),
  slide("cta", 7, n, pill="Design & Branding", h="Preparing a *report?*", sub="Message us. We will start with what you *have.*", cta="Message us"),
])

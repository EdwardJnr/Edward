import sys; sys.path.insert(0, "/home/user/Edward/katungo-social/december")
from build_social import *
P = lambda n: (OUT / "photos" / n).as_uri()
which = sys.argv[1:] or ["dec04", "dec09", "dec16", "dec29"]
if "dec04" in which:
    render("dec04", [slide("single", 1, 1, img=P("tailor.png"), eyebrow="Photography & Film", h="The photograph/you will want/*in ten years.*")])
if "dec09" in which:
    n = 7
    render("dec09", [
      slide("cover", 1, n, pill="Design & Branding", h="How many of these five are *true* for your brand?", sub="Swipe, and count honestly.", sy=900),
      slide("point", 2, n, no="1", h="Your logo changes from *platform* to platform.", sub="Square on Instagram, stretched on a letterhead, a different green on the van."),
      slide("point", 3, n, no="2", h="Print and screen colours *never match.*", sub="The brochure arrives a shade darker than the file you approved."),
      slide("point", 4, n, no="3", h="New customers *misread* what you sell.", sub="They guess at the price, the size and the kind of customer. They guess wrong."),
      slide("photo", 5, n, img=P("designer.png"), eyebrow="Sign four", h="You hesitate to hand over your *business card.*"),
      slide("point", 6, n, no="5", h="Competitors look more *established* than you are.", sub="Consistency reads as experience. Inconsistency reads as luck."),
      slide("cta", 7, n, pill="Design & Branding", h="Count your *yeses.*", sub="Two or more? We will review your brand in a short call, then take it from *first sketch* to print-ready files.", cta="Message us for a short brand review"),
    ])
if "dec16" in which:
    n = 7
    prompts = [
      ("01 · Summarise", "Summarise the document below in <b>five bullet points</b> for a busy manager. Flag anything that needs a decision and anything that is missing. [paste document]"),
      ("02 · Reply", "Draft a reply to this email in <b>under 100 words</b>. Polite and direct. Keep every date and amount unchanged. [paste email]"),
      ("03 · Draft", "Draft a one-page proposal for [client]. Cover the <b>problem, our approach, timing and price</b>. Plain language, no jargon."),
      ("04 · Check", "Read my draft as a <b>sceptical customer</b>. List what is unclear, what is unproven and what I should cut. [paste draft]"),
      ("05 · Plan", "Plan my week from these tasks. Put the <b>three most valuable first</b>, estimate time for each and tell me what to drop. [paste tasks]"),
      ("06 · Explain", "Explain [topic] as if I were joining the team today. Use <b>one example</b> from a small business in Harare, then ask me three questions to test it."),
    ]
    sl = [slide("cover", 1, n, pill="Intelligent Advisory", h="Six prompts *worth keeping.*", sub="Change the names in brackets and paste them into Claude. Save this one.", sy=900)]
    for j, (k, b) in enumerate(prompts, 2):
        sl.append(slide("card", j, n, pill="Intelligent Advisory", kick=k, body=b, top=330, cta=("Want your team trained to use them well? Message us.") if j == 7 else None))
    render("dec16", sl)
if "dec29" in which:
    n = 6
    st = [("1","Find the right *customers.*","Which customers make the business money, and why they buy."),
          ("2","Sharpen the *reason* to choose.","The promise, proof, offers and voice that make them pick you."),
          ("3","Capture the *proof.*","Real photography, film and testimonials, with AI producing visuals at volume."),
          ("4","Build the *system.*","AI workflows that reach customers at the right moment, handle enquiries and track every lead to a sale."),
          ("5","*Convert* and keep.","Run it monthly, measure enquiries, sales and repeat customers, and adjust. This is the retainer.")]
    sl = [slide("cover", 1, n, pill="Intelligent Advisory", h="*Story to scale,* in five stages.", sub="The method we use to take a business from a story to revenue and loyalty.", sy=860)]
    for j, (a, h, s) in enumerate(st, 2):
        if j == 6: sl.append(slide("cta", j, n, pill=f"Stage {a}", h=h, sub=s + " Then the cycle returns to stage one.", cta="Message us to start in January", size=88, sy=700))
        else: sl.append(slide("point", j, n, no=a, h=h, sub=s, sy=880))
    render("dec29", sl)

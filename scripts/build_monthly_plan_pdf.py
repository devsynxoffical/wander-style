"""Build the monthly SEO plan PDF (black text only, bold headings).
Usage: python3 scripts/build_monthly_plan_pdf.py
Output: reports/Wander-and-Styles-SEO-Monthly-Plan.pdf
"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

from common import ROOT

BLACK = colors.black
OUT = ROOT / "reports" / "Wander-and-Styles-SEO-Monthly-Plan.pdf"

base = dict(fontName="Helvetica", textColor=BLACK, alignment=TA_LEFT)
TITLE = ParagraphStyle("t", fontSize=22, leading=27, fontName="Helvetica-Bold", textColor=BLACK, spaceAfter=4)
SUB = ParagraphStyle("s", fontSize=11, leading=15, **base, spaceAfter=14)
H1 = ParagraphStyle("h1", fontSize=15, leading=19, fontName="Helvetica-Bold", textColor=BLACK, spaceBefore=14, spaceAfter=6)
H2 = ParagraphStyle("h2", fontSize=12, leading=16, fontName="Helvetica-Bold", textColor=BLACK, spaceBefore=10, spaceAfter=4)
BODY = ParagraphStyle("b", fontSize=10, leading=14, **base, spaceAfter=6)
BUL = ParagraphStyle("bu", parent=BODY, leftIndent=12, bulletIndent=2, spaceAfter=3)
CELL = ParagraphStyle("c", fontSize=9, leading=12, **base)
CELLB = ParagraphStyle("cb", parent=CELL, fontName="Helvetica-Bold")


def p(t, st=BODY):
    return Paragraph(t, st)


def bullets(items):
    return [Paragraph(i, BUL, bulletText="\u2022") for i in items]


def table(rows, widths, header=True):
    data = [[Paragraph(str(c), CELLB if (header and r == 0) else CELL) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if header else 0)
    style = [("GRID", (0, 0), (-1, -1), 0.5, BLACK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
             ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
             ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    if header:
        style.append(("LINEBELOW", (0, 0), (-1, 0), 1.2, BLACK))
    t.setStyle(TableStyle(style))
    return t


def footer(c, doc):
    c.saveState()
    c.setFont("Helvetica", 8)
    c.setFillColor(BLACK)
    c.drawString(18 * mm, 10 * mm, "Wander & Styles | SEO, AEO and GEO Monthly Plan")
    c.drawRightString(192 * mm, 10 * mm, f"Page {doc.page}")
    c.restoreState()


s = []
s += [p("Wander &amp; Styles", TITLE),
      p("SEO, AEO and GEO Monthly Plan<br/>Website: wanderandstyles.com | Prepared: 23 December 2026 | Period: January to March 2027", SUB)]

s += [p("1. Summary", H1),
      p("Wander &amp; Styles is a coupon and affiliate publisher covering fashion, travel, beauty and lifestyle. "
        "Google started showing the site in mid November 2026. In its first five weeks it earned 125 clicks from "
        "7,752 impressions (1.6% click-through rate) at an average position of about 20."),
      p("Today we fixed the technical and on-page problems that were holding pages back, added answer-first content for "
        "AI search, and set up tracking. This document lists what was done, what the client needs to do in WordPress, "
        "and the month-by-month plan for January to March 2027.")]

s += [p("2. Starting point", H1),
      table([["Metric", "Value"],
             ["Search Console data since", "17 November 2026"],
             ["Clicks / impressions (to 20 Dec)", "125 / 7,752"],
             ["Click-through rate", "1.6%"],
             ["Average position", "9 to 25, about 20 in mid December"],
             ["Content", "44 posts, 12 pages, 9 coupon stores, 11 categories, 7 coupon categories"],
             ["Platform", "WordPress, Astra + Elementor Pro, Yoast SEO, WP Rocket, Hawk Coupons, Hostinger"]],
            [60, 114]),
      p("What already brings search traffic", H2)]
s += bullets(["UK retailer questions: \"is mandm legit\" (438 impressions), MandMDirect and Dunelm discount codes.",
              "Brand comparisons: NOBL vs Samsonite ranks 4 to 5 with 1,021 impressions.",
              "Menus and prices: \"texas roadhouse family meal\" ranks 9 with 478 impressions.",
              "Trend questions: \"what celebrity fashion trends are big for 2026\" ranks 2.6.",
              "Long conversational AI-style questions already reach the site, which is the opening for AEO and GEO."])

s += [p("3. Work completed today (23 December 2026)", H1),
      p("A full backup of every post, page, SEO field and image text was taken before any change, so everything can be restored."),
      table([["Area", "What we did", "Count"],
             ["SEO titles", "Rewritten to 60 characters or less, based on real Google search queries", "39 posts, 10 pages"],
             ["Meta descriptions", "Written or rewritten to 120 to 160 characters", "42"],
             ["Coupon store pages", "Coupon-focused titles that update the month and year automatically; two wrong-brand descriptions corrected", "9"],
             ["Category pages", "Duplicate brand name and \"2027\" removed from titles; intro text added to each page", "11"],
             ["Coupon categories", "Titles and descriptions added (they had none)", "7"],
             ["Headings", "Duplicate H1 removed from post bodies", "23 posts"],
             ["Images", "Alt text added", "33 images"],
             ["Content errors", "Writer placeholders visible to readers removed", "5"],
             ["Citations", "Broken source links turned into proper \"source\" citations", "12"],
             ["Readability", "Sentences that ran together fixed", "20 posts"],
             ["AEO", "\"Quick answer\" box added under the intro of top pages", "5 pages"],
             ["Schema", "Organization data set: name, logo, Instagram", "Sitewide"],
             ["GEO", "llms.txt (the summary AI tools read) regenerated with an accurate description", "Sitewide"],
             ["Index clean-up", "Empty page /store.uk.co/ (404 in sitemap) set to draft", "1"],
             ["Tracking", "Search Console connected to OpenSEO; baseline saved", "Done"]],
            [34, 108, 32])]

s += [p("Results of the re-crawl", H2),
      table([["Issue", "Before", "After"],
             ["Titles too long", "33", "0"],
             ["Pages with two H1 headings", "23", "0"],
             ["Descriptions with wrong length", "15", "0"],
             ["Missing descriptions", "17", "8"],
             ["Pages with images missing alt text", "51", "18 (one hidden plugin image)"],
             ["Median server response", "841 ms", "784 ms"]],
            [90, 40, 44])]

s += [PageBreak(), p("4. Client tasks in WordPress", H1),
      p("These need a person in WP admin because they cannot be changed safely through the API."),
      table([["#", "Task", "Where"],
             ["1", "Hide \"Forms\" (MetForm) from search results", "Yoast SEO > Settings > Content types"],
             ["2", "Confirm the Facebook link in the header (facebook.com/zidan5715) is the brand page", "Elementor header"],
             ["3", "Category pages: make the category name the H1 (now \"Explore Travel\")", "Elementor > Theme Builder > Archive"],
             ["4", "Remove unused Elementor add-on plugins (4 add-on packs load on every page)", "Plugins"],
             ["5", "Test WP Rocket \"Delay JavaScript execution\" (check menu and coupon pop-ups)", "WP Rocket > File Optimization"],
             ["6", "Turn on HTML caching in the Hostinger CDN", "hPanel > Performance > CDN"],
             ["7", "Connect Google Analytics 4", "GA4 / Site Kit"],
             ["8", "Add the site to Bing Webmaster Tools (ChatGPT search uses Bing)", "bing.com/webmasters"]],
            [8, 104, 62])]

s += [p("5. Monthly plan", H1)]
months = [
    ("January 2027: Foundations and quality", [
        ("Week 1", "Finish client tasks 1 to 8. Refresh year-specific posts for 2027 where the content is actually updated."),
        ("Week 2", "Rewrite NOBL vs Samsonite and Hoka vs Brooks (high impressions, weak writing). Add comparison tables."),
        ("Week 3", "Internal linking: every review and comparison links to its coupon store page and back."),
        ("Week 4", "Add \"Quick answer\" boxes and FAQ sections to all review and comparison posts. Monthly report.")],
     "4 rewrites, 6 to 8 new articles"),
    ("February 2027: Money pages and clusters", [
        ("Week 1", "Coupon store pages: 150 to 300 words of unique content each (how to use codes, delivery, returns, best time to buy, FAQ)."),
        ("Week 2", "MandMDirect cluster: sale dates, returns explained, MandMDirect vs Sports Direct."),
        ("Week 3", "Dunelm and Paula's Choice clusters: review, best products, sale dates, comparisons."),
        ("Week 4", "Author pages with photo, expertise and social links. Start link building outreach. Monthly report.")],
     "8 to 10 new articles, 9 store pages expanded"),
    ("March 2027: Authority and AI visibility", [
        ("Week 1", "Original data piece, for example \"we tested 50 MandMDirect codes\", for links and AI citations."),
        ("Week 2", "Luggage and running shoe clusters: NOBL Travel review, best carry-on under $200, Hoka vs Brooks for standing all day."),
        ("Week 3", "Reddit and Quora answers on \"is X legit\" and coupon questions; digital PR pitches."),
        ("Week 4", "Quarterly crawl audit, prune or merge posts with no impressions, Core Web Vitals pass, quarterly report.")],
     "8 to 12 new articles, 5 to 10 links"),
]
for name, weeks, output in months:
    block = [p(name, H2), table([["Week", "Work"]] + [[w, t] for w, t in weeks], [22, 152]),
             Spacer(1, 4), p(f"<b>Output:</b> {output}")]
    s.append(KeepTogether(block))

s += [p("Every month (ongoing)", H2)]
s += bullets(["Weekly Search Console check: new queries, pages losing clicks, indexing errors.",
              "Coupon and price pages reviewed for accuracy every month.",
              "4 content refreshes on posts stuck on page 2.",
              "Every change logged in the change log; monthly report with clicks, impressions, CTR, positions and work done."])

s += [PageBreak(), p("6. AEO plan (answer engines)", H1),
      p("Goal: be the answer shown in Google AI Overviews, featured snippets, People Also Ask and voice search.")]
s += bullets(["<b>Answer first:</b> each post opens with a 40 to 60 word direct answer.",
              "<b>Question headings:</b> use the exact questions people search, answered in the first sentence.",
              "<b>Tables:</b> every comparison has a summary table (price, durability, warranty, best for).",
              "<b>FAQ sections</b> built from real Search Console questions.",
              "<b>Specific facts:</b> prices, sizes, dates and percentages.",
              "<b>Freshness:</b> visible updated date, monthly checks on coupon and price pages."])
s += [p("7. GEO plan (ChatGPT, Gemini, Perplexity, Copilot)", H1),
      p("Goal: be named and cited when people ask AI tools about brands, deals and comparisons.")]
s += bullets(["<b>llms.txt</b> live and accurate (done).",
              "<b>Entity clarity:</b> one consistent description across the About page, schema, Instagram and listings.",
              "<b>Author authority:</b> full author profiles with expertise and social links.",
              "<b>Cite sources</b> such as Trustpilot, Feefo and official policy pages (started).",
              "<b>Original data</b> that only this site publishes.",
              "<b>Mentions</b> on Reddit, Quora and \"best UK voucher sites\" lists.",
              "<b>Bing indexing</b> through Bing Webmaster Tools and IndexNow.",
              "<b>AI visibility tracking</b> for key prompts once OpenSEO has credits."])

s += [p("8. Targets", H1),
      table([["Metric", "Now (first 5 weeks)", "Target end of March 2027"],
             ["Monthly impressions", "about 7,000", "25,000+"],
             ["Monthly clicks", "about 110", "800+"],
             ["Click-through rate", "1.6%", "3%+"],
             ["Pages getting clicks", "32", "60+"]],
            [58, 52, 64]),
      p("Targets depend on publishing pace and link building. They are goals, not guarantees.")]

s += [p("9. Tools and access", H1),
      table([["Tool", "Status"],
             ["Google Search Console", "Connected, data flowing"],
             ["WordPress API (application password)", "Connected"],
             ["Google Analytics 4", "Not connected yet"],
             ["OpenSEO credits (keywords, rank tracking, backlinks)", "0, needed for keyword and rank data"],
             ["Semrush API units", "0"]],
            [100, 74])]

SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm,
                  bottomMargin=18 * mm, title="Wander & Styles SEO Monthly Plan",
                  author="SEO team").build(s, onFirstPage=footer, onLaterPages=footer)
print(OUT)

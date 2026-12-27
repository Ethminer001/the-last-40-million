"""Builds the PDF report from the figures in results/ and the charts the notebooks save."""
import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

R = {k: json.load(open(f"results/{k}.json")) for k in ["overview", "profile", "barriers", "effects", "model", "naira"]}
O, P, B, E, M, N = (R[k] for k in ["overview", "profile", "barriers", "effects", "model", "naira"])
pc = lambda r: f"{r['pct']:.1f}%"
ci = lambda r: f"{r['pct']:.1f}% [{r['low']:.1f}, {r['high']:.1f}]"
odds = lambda r: f"{r['OR']:.1f} [{r['low']:.1f}, {r['high']:.1f}]"
odds2 = lambda r: f"{r['OR']:.2f} [{r['low']:.2f}, {r['high']:.2f}]"
OR, RU, G = M["or"], B["rural_urban"], M["gender_runs"]

INK, MUTED, NAVY = colors.HexColor("#191919"), colors.HexColor("#5c5c5c"), colors.HexColor("#1B2A4A")
body = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14.2, textColor=INK, spaceAfter=6)
bul = ParagraphStyle("bul", parent=body, leftIndent=12, bulletIndent=1, spaceAfter=4)
h1 = ParagraphStyle("h1", parent=body, fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=NAVY, spaceBefore=9, spaceAfter=5, keepWithNext=1)
small = ParagraphStyle("small", parent=body, fontSize=8.5, leading=12, textColor=MUTED)
title = ParagraphStyle("title", parent=h1, fontSize=23, leading=27, spaceBefore=0, spaceAfter=4)
sub = ParagraphStyle("sub", parent=body, fontSize=12, leading=17, textColor=MUTED, spaceAfter=10)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=12, spaceAfter=0)
W = A4[0] - 40 * mm
s = []
p = lambda t, st=body: s.append(Paragraph(t, st))
bullets = lambda *ts: [s.append(Paragraph(t, bul, bulletText="\u2022")) for t in ts]


def fig(name, caption, width=W):
    w, h = ImageReader(name).getSize()
    s.append(KeepTogether([Image(name, width, width * h / w), Paragraph(caption, small), Spacer(1, 4)]))


def grid(rows, widths):
    t = Table([[Paragraph(f"<b>{c}</b>" if i == 0 else c, cell) for c in r] for i, r in enumerate(rows)],
              [w * W for w in widths], hAlign="LEFT", repeatRows=1)
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, 0), 1, NAVY), ("LINEBELOW", (0, 1), (-1, -1), .4, colors.HexColor("#dddddd")),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 2)]))
    s.append(t); s.append(Spacer(1, 8))


p("The Last 40 Million", title)
p("Who is left out of financial services in Nigeria, and why", sub)
p("Olowu Abraham Aduragbemi, Lagos, Nigeria. Corrected edition, December 2026. It replaces the report of April 2026.<br/>"
  "Data: EFInA Access to Financial Services in Nigeria 2023 (A2F 2023), used under a research licence.", small)
s.append(Spacer(1, 6))
p("Summary", h1)
p(f"About {O['not_formal_millions']:.0f} million Nigerian adults ({pc(O['not_formal'])}) have no formal financial service. Of these, "
  f"{O['excluded_millions']:.1f} million ({pc(O['status']['Excluded'])} of adults) use nothing at all, not even an informal savings group. "
  f"EFInA calls this second group excluded, and this report is mainly about them. It uses answers from {O['adults']:,} adults, "
  f"weighted to represent {O['adults_millions']:.0f} million.")
bullets(
    f"Education has the strongest link with exclusion: {pc(P['education']['No education'])} of adults with no education are excluded, against "
    f"{pc(P['education']['University level'])} at university level.",
    f"The North West ({pc(P['zone']['North West'])}) and North East ({pc(P['zone']['North East'])}) have the highest rates. The South West has the lowest ({pc(P['zone']['South West'])}).",
    f"Money is the main reason people give. {pc(B['money_any'])} of excluded adults name a lack of money, irregular income or no job. "
    f"{pc(B['ranking']['Banks too far away'])} say banks are too far away, and distance matters more in rural areas.",
    f"Women are excluded more often than men ({pc(P['gender']['Female'])} against {pc(P['gender']['Male'])}). Part of the gap goes with "
    "education, income and place. Whether a small gap remains after that is not settled.",
    f"Only {pc(N['more']['Excluded'])} of adults who are excluded now say the 2023 naira redesign led them to start using a bank account or use it more.")

p("What was corrected", h1)
p("I re-ran the whole project in December 2026 and found four mistakes in the first edition. Please do not use its figures.")
bullets(
    "The names of all six zones were wrong, because I had typed the labels by hand. The zone called North Central was really the North West. "
    "The labels now come from the survey file.",
    "The income bands were wrong for the same reason. The NGN 50,000 threshold came from that mistake and is gone.",
    "1,590 adults were counted as excluded although they use formal services other than a bank, such as microfinance banks or mobile money.",
    "The survey weights were loaded but not used.")
old = {"All adults": ("33.6%", O["status"]["Excluded"], "26%"), "Rural": ("46.5%", P["area"]["Rural"], "37%"), "Urban": ("23.1%", P["area"]["Urban"], "17%"),
       "Women": ("35.6%", P["gender"]["Female"], "30%"), "Men": ("31.4%", P["gender"]["Male"], "21%"),
       "North West": ("17.4%", P["zone"]["North West"], "47%"), "North East": ("27.5%", P["zone"]["North East"], "38%")}
grid([["Adults excluded", "First edition", "Corrected [95% interval]", "EFInA's report"]] + [[k, a, ci(r), e] for k, (a, r, e) in old.items()], [.28, .2, .32, .2])

p("Financial access in 2023", h1)
p("I follow EFInA's groups. Banked adults have or use a bank. Other formal means no bank, but another regulated service such as a microfinance bank "
  "or mobile money. Informal only means unregulated services alone. Excluded means none of these. My totals come close to the ones EFInA published.")
fig("fig1_inclusion_overview.png", "Figure 1. Adults by main type of access, this analysis and EFInA's 2023 report.", W * .7)

p("Who is excluded", h1)
p(f"In rural areas {ci(P['area']['Rural'])} of adults are excluded, against {ci(P['area']['Urban'])} in urban areas. The gap between women and men is "
  f"{P['rural_gender_gap'][0]:.1f} points in rural areas and {P['urban_gender_gap'][0]:.1f} in urban areas. Rural women have the highest rate of the four groups, {pc(P['area_gender']['Rural women'])}.")
p(f"The North West alone has {P['zone_millions']['North West']:.1f} million excluded adults, almost half of the national total.")
fig("fig2_exclusion_by_demographics.png", "Figure 2. Share of adults excluded, with 95% intervals.", W * .97)
I = P["income"]
p(f"Exclusion falls as personal income rises, from {pc(I['No income'])} of adults with no income and {pc(I['Below N15,000'])} of those below NGN 15,000 a month to "
  f"{pc(I['N95,001-115,000'])} at NGN 95,001 to 115,000. The fall is steepest at the low end, and there is no single cut-off.")
fig("fig3_exclusion_by_income.png", "Figure 3. Share of adults excluded by monthly personal income (NGN). Adults who refused or did not know are not shown.", W * .75)

p("Why they do not use banks", h1)
p(f"The survey asked people without a bank for their main reasons, and they could give more than one. {B['n']:,} excluded adults answered.")
fig("fig4_national_barriers.png", "Figure 4. Reasons excluded adults give for not using a bank.", W * .8)
a, b, j = RU["Not enough money"], RU["Banks too far away"], RU["No job"]
p(f"Rural and urban adults name a lack of money at similar rates ({a['rural']:.1f}% and {a['urban']:.1f}%). The difference is within the margin of error. "
  f"Distance is different: {b['rural']:.1f}% in rural areas and {b['urban']:.1f}% in urban areas. Lack of a job is named more in urban areas ({j['urban']:.1f}% against {j['rural']:.1f}%). "
  "New branches and agents could help some rural adults, but lack of money is the more common reason in both places.")
fig("fig5_barriers_urban_rural.png", "Figure 5. Reasons given by excluded adults in rural and urban areas.", W * .8)
p(f"Lack of awareness is rare: {pc(B['ranking']['Not aware of banks'])} name it. A small group of {B['ready_n']} respondents, about {B['ready_millions']*1000:.0f},000 adults, "
  "gave no reason and said they would like a mobile money account. The group is too small to break down further.")

p("How strong each link is", h1)
p("Cramer's V measures how strongly a characteristic goes with exclusion, from 0 (none) to 1 (complete). All five links pass a significance test that allows for the sample design (p below 0.001).")
fig("fig6_effect_sizes.png", "Figure 6. Cramer's V, calculated on the weighted tables.", W * .68)

p("All characteristics together", h1)
p(f"A logistic regression compares adults who differ in one characteristic but are alike in the others. It covers {M['n']:,} adults and {M['predictors']} predictors (McFadden R2 {M['r2']:.2f}). "
  "Reference groups are men, urban areas, university level, the South West and NGN 95,001 to 115,000 a month.")
bullets(
    f"Adults with no education have an odds ratio of {odds(OR['No education'])} against university level. That is about 35 times the odds, which is not the same as 35 times as likely. "
    "It stays above 30 in every version I ran.",
    f"The North West has an odds ratio of {odds(OR['North West'])} against the South West, so education, income and area do not explain the zone differences away.",
    f"Women have an odds ratio of {odds2(OR['Female'])} against men with the survey weight. It is {G['Largest 1% of weights capped']['OR']:.2f} with the largest weights capped, "
    f"{G['Household weight']['OR']:.2f} with the household weight and {G['No weight']['OR']:.2f} with none. A small gap may remain, but the data does not settle it.")
fig("fig7_forest_plot.png", "Figure 7. Odds ratios with 95% intervals. A hollow marker means no clear difference from the reference group.", W * .8)

p("The 2023 naira redesign", h1)
p(f"{pc(N['more_all'])} of adults say the redesign led them to start using a bank account or use it more. Of these, {N['share_formal']:.1f}% are formally included now. "
  f"The figure is {pc(N['more']['Banked'])} among banked adults and {pc(N['more']['Excluded'])} among excluded adults.")
p("Someone who is excluded now has no bank account by definition, so the low figure is partly built in. The survey also has no earlier round of the same people, "
  "so it cannot show what would have happened without the policy.")

p("What this could mean for a product or policy team", h1)
bullets(
    "Income comes before access for many excluded adults. A free account nearby does not help someone with nothing to put in it.",
    "Rural areas of the North West and North East have the highest need. Check local figures before choosing places, because this survey is not built for areas smaller than a state.",
    "Adults with little schooling are the group to design for. Fewer words, voice and agent support are worth testing with them.")

p("Method and limits", h1)
bullets(
    f"{O['adults']:,} adults aged 18 and over from 28,392 respondents. Percentages use the survey's own weight.",
    f"Intervals treat {O['clusters']:,} enumeration areas as clusters and state by urban or rural as strata. That is my reading of the design from the file, not EFInA's published method.",
    f"A few weights are very large. One respondent in Kogi has {O['max_weight_ratio']:.0f} times the average, so the North Central figure is the least certain ({ci(P['zone']['North Central'])}).",
    "My North East figure is about 4 points above the one in EFInA's report. I have not found the reason.",
    "The regression leaves out 569 adults above NGN 155,000 a month, because those bands are small, and puts adults with no income in one group with those who gave none. "
    f"Keeping everyone and separating the two gives an odds ratio of {M['alt']['No education']['OR']:.1f} for no education.",
    "701 of the 7,470 excluded respondents have no answer to the question on reasons.",
    "One survey at one point in time shows which groups are excluded more often. It does not show the cause.")
p("Code and figures: github.com/Ethminer001/the-last-40-million<br/>Contact: linkedin.com/in/eriioluwa, ethminer001.github.io", small)


def foot(c, d):
    c.setFont("Helvetica", 8); c.setFillColor(MUTED)
    c.drawString(20 * mm, 11 * mm, "The Last 40 Million, corrected edition, December 2026"); c.drawRightString(A4[0] - 20 * mm, 11 * mm, f"Page {d.page}")


SimpleDocTemplate("The_Last_40_Million_Olowu_Aduragbemi.pdf", pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=20 * mm,
                  title="The Last 40 Million: who is left out of financial services in Nigeria, and why", author="Olowu Abraham Aduragbemi").build(s, onFirstPage=foot, onLaterPages=foot)

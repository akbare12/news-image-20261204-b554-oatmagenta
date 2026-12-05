#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page (1024x1024) to entry.png."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
OAT = (237, 227, 208); PAPER = (250, 245, 233); INK = (24, 22, 20)
MAG = (201, 0, 110); TEAL = (0, 77, 79); TEALD = (0, 52, 56)
BLACK = (12, 12, 14); GOLD = (222, 164, 32); SKY = (126, 199, 196)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def sans(s, b=False): return F("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", s)
def serif(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), OAT)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, width, fill=INK, leading=None, max_lines=99):
    leading = leading or font.size + 3
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y

def chip(x, y, text, bg=MAG, fg=(255, 255, 255), size=9):
    f = sans(size, True); w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], 4, fill=bg)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return x + w

# ---- top ticker: three different strips ----
tickers = [
    (MAG, "NUMBERS  64 unrest-series toll  •  11,111 displaced  •  US payrolls -6,000  •  RBI repo 6.00%  •  BTC ~$51,100 Fri snapshot"),
    (BLACK, "MARKETS  Sensex 83,796.94 +0.52%  •  STOXX 600 654.91 -0.25% 08:00 GMT  •  Brent ~$93  •  Gold ~$3,735/oz  •  Nvidia ~-4% early"),
    (TEAL, "TIMELINE UTC  08:00 STOXX open  •  12:47 M5.3 Solomon Islands  •  14:30 Bolton hearing (09:30 EST)  •  Sarov blast Thu night, disclosed Fri"),
]
for i, (bg, txt) in enumerate(tickers):
    d.rectangle([0, i * 19, W, i * 19 + 19], fill=bg)
    d.text((10, i * 19 + 4), txt, font=sans(10, True), fill=(255, 255, 255))

# ---- 13 numbered cards: data (facts exactly as verified pool) ----
# kicker, headline, body, source/status, scene kind
LEADS = [
 ("1 · INDONESIA / PAPUA", "64 dead in unrest series; 11,111 displaced",
  "Police said Friday: 62 dead in Papua plus 2 in Kendari = 64 across the unrest series, 69 injured, 11,111 displaced; Wamena alone 39 dead. Main unrest was 1-2 Dec - not all deaths occurred Friday.",
  "Reuters · AP — OFFICIAL", "mount"),
 ("2 · RUSSIA / SAROV", "5 workers dead at nuclear-weapons research centre",
  "Blast happened Thursday night 3 Dec, disclosed Friday. Official cause: a gunpowder charge self-detonated in a conventional, non-nuclear ammunition facility; fire put out, radiation normal, no public threat.",
  "Reuters · AP — OFFICIAL", "atom"),
 ("3 · UKRAINE / WAR", "Kyiv says it hit Sverdlov explosives plant",
  "Ukraine said it struck the Sverdlov plant in Dzerzhinsk, Nizhny Novgorod region, overnight into Friday; other targets included the 53rd GRAU Arsenal. Governor: two industrial sites damaged by Ukrainian drones.",
  "Reuters · Ukraine General Staff — REPORTED", "drone"),
]
CARDS = [
 ("4 · GAZA / AID", "Displacement sites called 'disaster zones'",
  "Gaza Winter Emergency Committee said Friday sites are disaster zones, urged relocation to higher ground. 22,500 tents flooded/damaged was announced Thursday; a 5-year-old drowned in Khan Younis died Wednesday.",
  "Anadolu · ANTARA — REPORTED", "tent"),
 ("5 · IRAN / HORMUZ", "CLAIM: 3 tankers hit mines, burned",
  "IRGC claimed Friday 3 tankers hit mines overnight in Hormuz and burned: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified. Distinct from 1 Dec and 3 Dec one-tanker claims.",
  "AP · Arab News — CLAIM", "ship"),
 ("6 · RUSSIA / UK-FRANCE", "Burnham-Macron transcript row escalates",
  "UK envoy Nigel Casey went to Russia's MFA Friday, called the transcript fake; France summoned a senior Russian official in Paris in protest. Russia announced the envoy summons Thursday; alleged call was 16 Oct.",
  "Reuters · AP — CONFIRMED", "doc"),
 ("7 · UNITED STATES / JOBS", "November payrolls fall 6,000",
  "Released Friday: nonfarm payrolls -6,000 vs Reuters forecast +90,000; unemployment 4.1% to 4.0% as labour force shrank. October payrolls revised to +144,000.",
  "Reuters · BLS — OFFICIAL", "chart"),
 ("8 · INDIA / RATES", "RBI hikes repo rate to 6.00%",
  "RBI raised repo 50bp Friday, 5.50% to 6.00%, MPC vote 5-1. October retail inflation 6.09%, above the 6% upper tolerance; stance stays calibrated tightening.",
  "RBI · Reuters — OFFICIAL", "bank"),
 ("9 · MARKETS / CRYPTO", "Bitcoin tests $50,000",
  "Friday snapshot, not a close: Bitcoin tested $50,000, briefly about $51,100, lowest since Aug 2024 (CoinDesk). US spot Bitcoin ETFs lost $715.6m on Thursday.",
  "CoinDesk · Reuters — TODAY", "coin"),
 ("10 · TECH / OPENAI", "Revenue ~$50bn, flat two months: WSJ",
  "WSJ reported Friday annualised revenue to end-November about $50bn, flat about two months, almost 20% below Q4 internal target. AI/chip shares pressured; Nvidia down about 4% in early trade.",
  "WSJ · Investopedia — REPORTED", "chip"),
 ("11 · SOUTH KOREA / COURTS", "Yoon sentence cut 30 to 23 years",
  "Seoul appeals court Friday cut Yoon Suk Yeol from 30 to 23 years in the North Korea drone case tied to a 2024 martial-law pretext. Kim Yong-hyun also 23 years; Yeo In-hyung 10 years.",
  "Reuters · Yonhap — CONFIRMED", "gavel"),
 ("12 · NORTH KOREA / SUBMARINE", "Nuclear sub exterior nearing final stage",
  "S. Korean military intel disclosed Friday: exterior of N. Korea's first nuclear-powered sub, said 8,700 tons, in final construction. Unclear if working reactor fitted or when it operates.",
  "Reuters · Yonhap — REPORTED", "sub"),
 ("13 · SAUDI ARABIA / HOUTHI", "Cruise missile toward Riyadh intercepted",
  "Saudi air defence intercepted a Houthi cruise missile toward the Riyadh region Friday, second straight night. Debris that injured four people was Thursday, not Friday.",
  "Al Jazeera · Gulf News/SPA — REPORTED", "shield"),
]

def scene(x, y, w, h, kind):
    """Small flat pictorial scene, distinct per card."""
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=(214, 232, 226), outline=TEAL, width=1)
    cx, cy = x + w // 2, y + h // 2
    if kind == "mount":
        d.polygon([(x+4,y+h-6),(x+w*0.42,y+8),(x+w*0.68,y+h-6)], fill=TEAL)
        d.polygon([(x+w*0.4,y+h-6),(x+w*0.72,y+16),(x+w-4,y+h-6)], fill=MAG)
        d.ellipse([x+8,y+6,x+22,y+20], fill=GOLD)
    elif kind == "atom":
        for rw, rh in ((34, 12), (22, 18), (12, 20)):
            d.ellipse([cx-rw, cy-rh, cx+rw, cy+rh], outline=TEAL, width=2)
        d.ellipse([cx-6,cy-6,cx+6,cy+6], fill=MAG)
        d.ellipse([cx+28,cy-4,cx+36,cy+4], fill=GOLD)
    elif kind == "drone":
        d.rectangle([x+8,y+h-22,x+w-8,y+h-6], fill=(90,90,90))
        d.rectangle([x+14,y+h-34,x+24,y+h-22], fill=TEAL); d.rectangle([x+w-26,y+h-34,x+w-16,y+h-22], fill=TEAL)
        d.ellipse([cx-7,y+12,cx+7,y+22], fill=BLACK)
        for dx,dy in ((-16,8),(16,8),(-16,24),(16,24)): d.ellipse([cx+dx-6,y+dy,cx+dx+6,y+dy+4], outline=MAG, width=2)
        d.line([cx,y+22,cx,y+h-24], fill=MAG, width=2)
    elif kind == "tent":
        d.polygon([(x+6,y+h-8),(cx,y+10),(x+w-6,y+h-8)], fill=GOLD, outline=INK)
        d.polygon([(cx-10,y+h-8),(cx,y+h-30),(cx+10,y+h-8)], fill=TEALD)
        d.line([x+4,y+h-4,x+w-4,y+h-4], fill=(40,110,200), width=3)
    elif kind == "ship":
        d.polygon([(x+8,y+h-20),(x+w-8,y+h-20),(x+w-16,y+h-8),(x+16,y+h-8)], fill=BLACK)
        d.rectangle([cx-16,y+16,cx+16,y+h-20], fill=MAG)
        for i in range(3): d.arc([x+6+i*18,y+h-14,x+24+i*18,y+h-2], 180, 360, fill=(40,110,200), width=2)
        d.polygon([(cx,y+4),(cx+8,y+16),(cx-8,y+16)], fill=(240,120,20))
    elif kind == "doc":
        d.rectangle([cx-16,y+6,cx+16,y+h-6], fill=(255,255,255), outline=INK)
        for i in range(4): d.line([cx-11,y+14+i*9,cx+11,y+14+i*9], fill=TEAL, width=2)
        d.line([cx-11,y+12,cx+11,y+h-14], fill=MAG, width=3)
    elif kind == "chart":
        d.line([x+8,y+8,x+8,y+h-8,x+w-6,y+h-8], fill=INK, width=2)
        d.line([x+10,y+16,x+w*0.45,y+24,x+w*0.7,y+h-26,x+w-10,y+h-16], fill=MAG, width=3)
        d.polygon([(x+w-16,y+h-22),(x+w-6,y+h-14),(x+w-18,y+h-10)], fill=MAG)
    elif kind == "bank":
        d.polygon([(x+6,y+18),(cx,y+6),(x+w-6,y+18)], fill=TEAL)
        for i in range(4): d.rectangle([x+12+i*(w-24)//4, y+22, x+18+i*(w-24)//4, y+h-14], fill=GOLD)
        d.rectangle([x+6,y+h-12,x+w-6,y+h-6], fill=BLACK)
    elif kind == "coin":
        d.ellipse([cx-20,cy-20,cx+20,cy+20], fill=GOLD, outline=INK, width=2)
        d.text((cx-7,cy-13), "B", font=sans(20, True), fill=INK)
        d.line([x+6,y+h-10,x+w-8,y+12], fill=MAG, width=3)
    elif kind == "chip":
        d.rectangle([cx-16,cy-16,cx+16,cy+16], fill=BLACK)
        d.rectangle([cx-8,cy-8,cx+8,cy+8], fill=MAG)
        for i in range(-12, 16, 8):
            d.line([cx+i,cy-16,cx+i,cy-24], fill=TEAL, width=2); d.line([cx+i,cy+16,cx+i,cy+24], fill=TEAL, width=2)
            d.line([cx-16,cy+i,cx-24,cy+i], fill=TEAL, width=2); d.line([cx+16,cy+i,cx+24,cy+i], fill=TEAL, width=2)
    elif kind == "gavel":
        d.line([x+12,y+h-10,cx+8,cy-2], fill=(120,72,30), width=5)
        d.rounded_rectangle([cx-2,y+8,x+w-8,y+26], 4, fill=TEALD)
        d.rectangle([x+8,y+h-8,x+w-8,y+h-4], fill=BLACK)
    elif kind == "sub":
        d.rounded_rectangle([x+6,cy-8,x+w-6,cy+10], 9, fill=TEALD)
        d.rectangle([cx-8,cy-20,cx+10,cy-8], fill=BLACK)
        d.polygon([(x+w-12,cy-14),(x+w-4,cy+1),(x+w-12,cy+14)], fill=MAG)
        for i in range(3): d.ellipse([x+16+i*14,cy-3,x+22+i*14,cy+3], fill=SKY)
    elif kind == "shield":
        d.polygon([(cx,y+6),(x+w-10,y+14),(x+w-14,y+h-16),(cx,y+h-5),(x+14,y+h-16),(x+10,y+14)], fill=TEAL, outline=INK)
        d.line([cx-10,cy,cx-2,cy+9,cx+13,cy-10], fill=(255,255,255), width=4)

def card(x, y, w, h, item, lead=False):
    kick, head, body, src, kind = item
    dark = kick.split(" ")[0] in ("1", "8", "11")  # dark diagonal, dHash-checked
    fg = (248, 244, 232) if dark else INK
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=TEALD if dark else PAPER, outline=(120, 105, 80), width=1)
    d.rectangle([x, y, x + w, y + 5], fill=MAG if lead else TEAL)
    num = kick.split(" ")[0]
    d.ellipse([x+7, y+10, x+31, y+34], fill=MAG)
    tw = d.textlength(num, font=sans(12, True))
    d.text((x + 19 - tw/2, y + 15), num, font=sans(12, True), fill=(255,255,255))
    d.text((x + 36, y + 14), kick.split("·", 1)[1].strip() if "·" in kick else kick,
           font=sans(9 if lead else 8, True), fill=GOLD if dark else TEALD)
    if lead:
        scene(x + 8, y + 36, w - 16, 44, kind)
        yy = block(x + 9, y + 84, head, serif(13), w - 18, fill=fg, leading=15, max_lines=2)
        block(x + 9, yy + 2, body, sans(8), w - 18, fill=fg, leading=10, max_lines=5)
        d.text((x + 9, y + h - 14), src, font=sans(7, True), fill=(255,170,210) if dark else MAG)
    else:
        scene(x + w - 58, y + 7, 50, 40, kind)
        yy = block(x + 9, y + 34, head, serif(11), w - 74, fill=fg, leading=13, max_lines=2)
        block(x + 9, max(yy + 1, y + 61), body, sans(8), w - 18, fill=fg, leading=9, max_lines=3)
        d.text((x + 9, y + h - 13), src, font=sans(7, True), fill=(255,170,210) if dark else MAG)

# left grid: 3 leads on top, then 10 cards in 2 columns x 5 rows
LX, LY, LW = 10, 62, 682
lead_w = (LW - 16) // 3
for i, item in enumerate(LEADS):
    card(LX + i * (lead_w + 8), LY, lead_w, 184, item, lead=True)
cw = (LW - 8) // 2
for i, item in enumerate(CARDS):
    card(LX + (i % 2) * (cw + 8), LY + 190 + (i // 2) * 106, cw, 102, item)

# ---- right black panel: map with numbered pins + DATE CHECK + key numbers ----
RX, RY, RW, RH = 700, 62, 314, 716
d.rounded_rectangle([RX, RY, RX + RW, RY + RH], 8, fill=BLACK)
d.text((RX + 12, RY + 8), "MAP · 13 NUMBERED PINS", font=sans(12, True), fill=GOLD)
# simplified continents (flat blobs, equirectangular-ish)
MX, MY, MW, MH = RX + 10, RY + 32, RW - 20, 196
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 6, fill=(18, 44, 54), outline=TEAL)
continents = [
 [(0.03,0.30),(0.10,0.14),(0.24,0.10),(0.30,0.22),(0.26,0.36),(0.18,0.42),(0.10,0.40)],          # N America
 [(0.20,0.48),(0.28,0.46),(0.30,0.62),(0.25,0.82),(0.20,0.78),(0.17,0.60)],                        # S America
 [(0.44,0.16),(0.54,0.10),(0.58,0.24),(0.52,0.34),(0.45,0.30)],                                    # Europe
 [(0.45,0.38),(0.58,0.36),(0.62,0.52),(0.55,0.74),(0.48,0.70),(0.43,0.52)],                        # Africa
 [(0.58,0.14),(0.80,0.08),(0.92,0.20),(0.88,0.38),(0.76,0.46),(0.66,0.40),(0.58,0.30)],          # Asia
 [(0.70,0.46),(0.78,0.44),(0.76,0.60),(0.71,0.58)],                                                # SE Asia / Indonesia-ish
 [(0.80,0.66),(0.93,0.64),(0.94,0.80),(0.83,0.82)],                                                # Australia
]
for poly in continents:
    d.polygon([(MX + px * MW, MY + py * MH) for px, py in poly], fill=(38, 110, 104), outline=SKY)
pins = {1:(0.90,0.55),2:(0.67,0.15),3:(0.60,0.26),4:(0.55,0.40),5:(0.65,0.37),6:(0.51,0.17),
        7:(0.16,0.28),8:(0.72,0.43),9:(0.10,0.20),10:(0.07,0.34),11:(0.84,0.34),12:(0.88,0.26),13:(0.59,0.48)}
for n, (px, py) in pins.items():
    x, y = MX + px * MW, MY + py * MH
    d.ellipse([x-9, y-9, x+9, y+9], fill=MAG, outline=(255,255,255), width=1)
    d.polygon([(x-4,y+7),(x+4,y+7),(x,y+15)], fill=MAG)
    s = str(n); tw = d.textlength(s, font=sans(9, True))
    d.text((x - tw/2, y - 6), s, font=sans(9, True), fill=(255,255,255))
d.text((MX + 4, MY + MH - 16), "Pins match card numbers 1-13 (schematic map)", font=sans(8, True), fill=SKY)

dy = RY + 240
d.rectangle([RX + 10, dy, RX + RW - 10, dy + 24], fill=MAG)
d.text((RX + 16, dy + 5), "DATE CHECK — NOT FRIDAY (3 DEC QUARANTINE)", font=sans(10, True), fill=(255,255,255))
datecheck = [
 "Hormuz ONE-tanker claim = Thu 3 Dec (similar claim also 1 Dec); Fri claim is THREE tankers, unverified.",
 "Gaza 22,500 tents announced Thu; drowned 5-year-old died Wed.",
 "Houthi debris injuring 4 in Riyadh = Thu, not Fri.",
 "Sarov blast Thu night 3 Dec, only disclosed Fri.",
 "Edmundo Gonzalez returned to Venezuela Thu 3 Dec.",
 "Canada: Carney 2030 emissions miss + Bill C-39 both Thu.",
 "Russia strike on Kyiv mall, 4 dead = Thu 3 Dec.",
 "Nepal: 3,915 missing declared dead = 3 Dec.",
 "WMO strongest El Nino since 1950 warning = 3 Dec.",
 "Kim Jong Un ended China visit, returned = 3 Dec.",
 "Europa Clipper Earth flyby Thu 20:14 UTC, ~3,228 km.",
 "UBS: 3,302 billionaires, $19.7tn = published Thu 3 Dec.",
]
yy = dy + 30
for t in datecheck:
    d.ellipse([RX+14, yy+4, RX+19, yy+9], fill=GOLD)
    yy = block(RX + 24, yy, t, sans(9), RW - 40, fill=(240,238,230), leading=11, max_lines=2) + 3

ny = yy + 6
d.rectangle([RX + 10, ny, RX + RW - 10, ny + 22], fill=TEAL)
d.text((RX + 16, ny + 5), "KEY NUMBERS · FRIDAY", font=sans(11, True), fill=(255,255,255))
numbers = [
 ("64 / 69 / 11,111", "unrest-series dead / injured / displaced"),
 ("-6,000 vs +90,000", "US Nov payrolls vs forecast; jobless 4.0%"),
 ("6.00% · 5-1", "RBI repo after +50bp; inflation 6.09%"),
 ("~$51,100 · -$715.6m", "BTC Fri snapshot; Thu ETF outflow"),
 ("~$50bn · -~4%", "OpenAI revenue report; Nvidia early"),
 ("23y / 23y / 10y", "Yoon / Kim Yong-hyun / Yeo sentences"),
 ("8,700 tons", "N. Korea nuclear sub, said size"),
]
yy = ny + 28
for big, small in numbers:
    d.text((RX + 14, yy), big, font=sans(11, True), fill=GOLD)
    d.text((RX + 148, yy + 2), small, font=sans(8), fill=(230,230,230))
    yy += 20
block(RX + 14, yy + 2, "Hormuz stays labelled CLAIM until independently verified. "
      "Friday snapshot prices are not closes.", sans(9, True), RW - 28, fill=(255, 170, 210), leading=11)

# ---- ALSO band: stories 14-41, four columns ----
ALSO = [
 "14 OECD: global growth 3.2% 2026, 3.3% 2027-28, published Fri — OECD·Reuters",
 "15 EU duties Fri: China tyres 23.89-24.01%, light thermal paper 28.8-70.5%, 5 years — Reuters·MLex",
 "16 Mercosur leaders in Montevideo Fri; Milei-Lula tension, collective-vs-solo trade debate — Reuters·CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws guilty in Hong Kong Fri, life sentences — AP·BBC",
 "18 Ethiopia parliament Fri: amended constitution effective 8 Dec; amendment approved Thu 3 Dec — Abay/Fana·EBC",
 "19 France/UK lead Paris conference Fri, ~40 nations, Russia 'shadow fleet' sanctions plan — Reuters·Le Monde",
 "20 Estonia FM Tsahkna, interview published Fri: close Baltic to Russia if it attacks EU/NATO — RND/Spiegel·DW",
 "21 Kyiv mayor declares Fri mourning; city sometimes has 700 MW of 1,600 MW needed — Reuters·SRN News",
 "22 Bodies of 4 Syrian officers in Damascus Fri; died Thu in Saudi, officially accident, reports link Houthi — SANA·MEE",
 "23 Trump Fri: does not expect Putin at G20 Florida 14-15 Dec; Russia to send senior official — AP·NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 years + $2.25m fine; outcome unconfirmed — Reuters·AP",
 "25 Japan weighs 5-year defence budget ~¥70tn / $439bn vs current ¥43tn plan; final undecided — Reuters·Traders Union",
 "26 France says Fri it will back EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters·CryptoBriefing",
 "27 Six EU public banks plan at least €500m defence-infrastructure fund; two funds possible 2027 — Reuters·Euronext",
 "28 Tesla sends assisted-driving upgrade to some China models Fri; ready 2-6 weeks after delivery/purchase — Reuters·CNC",
 "29 Kioxia files draft US listing registration Fri; buyback up to 25% of shares, ¥2.2tn — Reuters·Morningstar",
 "30 AirAsia Fri: mandatory carbon surcharge RM2-RM15 per passenger, international flights from 15 Jan — Reuters·AFP",
 "31 Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty +50.40 at 25,698.90 — Hindu BusinessLine·TradeBrains",
 "32 European shares open weaker Fri: STOXX 600 -0.25% at 654.91, 08:00 GMT, after six up sessions — Reuters·Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Fri snapshot amid US-Iran tension, safe-haven demand — Moneycontrol·Hindu BusinessLine",
 "34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254s, Hamilton +0.292s — BBC·F1i",
 "35 Real Madrid announce Fri: captain Fede Valverde contract extended to 30 June 2031 — Real Madrid·Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8 by 5 wickets Fri, first Syed Mushtaq Ali Trophy final — IANS·UniqueScores",
 "37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13-27 Dec — Reuters·ESPNcricinfo",
 "38 Captain Amarinder Singh quits BJP, returns to Congress Fri after five years — Hindu BusinessLine·Devdiscourse",
 "39 Esther Wanja Muthoni back in Kenya with baby Fri; Saudi 100-lashes sentence overturned 28 Nov — People Daily·Korir",
 "40 M5.3 earthquake 12:47 UTC Fri, 113 km NW of Lata, Solomon Islands, depth 10 km — USGS·Earth Alerts",
 "41 Baroda beat Vidarbha by 7 wickets Fri, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets·TechWordNews",
]
ay = 784
col_w = 246
d.rounded_rectangle([10, ay, 1014, ay + 146], 7, fill=PAPER, outline=MAG, width=2)
chip(18, ay + 6, "ALSO FRIDAY · 14-41 · 28 MORE STORIES", bg=MAG, size=10)
for i, t in enumerate(ALSO):
    x = 16 + (i // 7) * (col_w + 6); y = ay + 28 + (i % 7) * 17
    lines = wrap(t, sans(7), col_w - 4)[:2]
    for j, ln in enumerate(lines):
        d.text((x, y + j * 8), ln, font=sans(7), fill=INK)

# ---- bottom masthead: dark teal block ----
my = 936
d.rectangle([0, my, W, H], fill=TEALD)
d.rectangle([0, my, W, my + 5], fill=MAG)
d.text((18, my + 14), "THE DAILY SIGNAL", font=serif(34), fill=(255, 255, 255))
d.text((560, my + 16), "Friday 4 December 2026", font=serif(24), fill=GOLD)
d.text((560, my + 50), "41 verified stories · 13 numbered cards · sources on every item", font=sans(11, True), fill=(255,255,255))
d.text((18, my + 58), "Oat & magenta edition · Hormuz = CLAIM · 3 Dec items quarantined in DATE CHECK", font=sans(10, True), fill=SKY)

img.save("entry.png")
print("wrote entry.png", img.size)

#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

news-image-20261129 -- "The Daily World Record".
An original broadsheet front page drawn from scratch with Pillow:
masthead, lead story on the Myanmar airstrikes, Spain's snap
election, the Afghan school blast, the Ukraine drone war, record
Black Friday sales, and a briefs strip. No photos, no copied art.
Every fact was checked against the day's reporting (Reuters, AP,
AFP, Al Jazeera, Adobe Analytics).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (158, 24, 24)
GREY = (98, 94, 86)
M = 44  # page margin

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, f, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(text, f, x, y, width, leading=None, fill=INK):
    lh = leading or int(f.size * 1.38)
    for line in wrap(text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def headline(text, f, x, y, width, leading=None, fill=INK):
    lh = leading or int(f.size * 1.1)
    for line in wrap(text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def centred(text, f, x, y, width, fill=INK):
    lx = x + (width - d.textlength(text, font=f)) / 2
    d.text((lx, y), text, font=f, fill=fill)
    return y + int(f.size * 1.3)


def rule(y, x0=M, x1=W - M, width=2):
    d.line([(x0, y), (x1, y)], fill=INK, width=width)
    return y + width + 4


def kicker(text, x, y, width, fill=RED):
    f = font(SANS_B, 15)
    return centred(text, f, x, y, width, fill=fill)


# ---- masthead -------------------------------------------------------
y = 26
y = rule(y, width=3)
y = centred("THE DAILY WORLD RECORD", font(SERIF_B, 52), M, y + 2, W - 2 * M)
y = rule(y + 2, width=1)
f_date = font(SANS_B, 17)
d.text((M, y), "SUNDAY 29 NOVEMBER 2026", font=f_date, fill=INK)
right = "WORLD EDITION  •  No. 333"
d.text((W - M - d.textlength(right, font=f_date), y), right,
       font=f_date, fill=INK)
y = rule(y + 26, width=3)

# ---- lead story: Myanmar -------------------------------------------
y = kicker("MYANMAR  —  THREE DAYS OF AIRSTRIKES", M, y + 4, W - 2 * M)
y = headline("WEDDING BOMBED AS MYANMAR STRIKES KILL ABOUT 60 IN THREE DAYS",
             font(SERIF_B, 40), M, y + 2, W - 2 * M, leading=45)
y = para("21 dead, five of them children, as a bomb hits a wedding house "
         "in Moe Bye; a school in Magway and a market in Rakhine are also struck.",
         font(SERIF, 18), M, y + 4, W - 2 * M, leading=24)
y += 4
# left: lead body; right: by-the-numbers box
col_w = 500
body = ("Myanmar's military bombed a wedding venue in Moe Bye on Saturday, "
        "killing 21 people, including five children, and wounding more than "
        "40, rescuers said. The strike capped three days of air attacks that "
        "left about 60 dead across Shan, Magway and Rakhine states, a week "
        "after the ICJ's genocide finding against the state. A Magway school "
        "and monastery were hit on Thursday, killing 29; a Mrauk-U market "
        "was bombed on Saturday, killing nine. The military did not comment.")
y_body = para(body, font(SERIF, 14), M, y, col_w, leading=18)
# numbers box
bx0, by0 = M + col_w + 24, y
bx1 = W - M
d.rectangle([bx0, by0, bx1, by0 + 132], outline=INK, width=2)
centred("BY THE NUMBERS", font(SANS_B, 15), bx0, by0 + 8, bx1 - bx0)
stats = [("60", "reported dead in three days"),
         ("21", "killed at the Moe Bye wedding"),
         ("5", "children among the wedding dead"),
         ("40+", "wounded at the wedding venue")]
sy = by0 + 36
for num, label in stats:
    d.text((bx0 + 16, sy), num, font=font(SERIF_B, 22), fill=RED)
    d.text((bx0 + 92, sy + 5), label, font=font(SERIF, 15), fill=INK)
    sy += 24
y = max(y_body, by0 + 132) + 6
y = rule(y, width=2)

# ---- second row: Spain | Afghanistan -------------------------------
half = (W - 2 * M - 28) // 2
x2 = M + half + 28
y0 = y + 2
# Spain (left)
y = headline("SPAIN VOTES TODAY AS SANCHEZ FIGHTS FOR SURVIVAL",
             font(SERIF_B, 22), M, y0, half, leading=25)
y = para("More than 38.6 million Spaniards vote today for all 350 seats "
         "in Congress. Polls put Alberto "
         "Nunez Feijoo's conservative People's Party on about 32%, Pedro "
         "Sanchez's Socialists on about 29%, and the far-right Vox on about "
         "17%. Pollsters project the PP and Vox together on around 190 seats "
         "- above the 176 needed for a majority.",
         font(SERIF, 14), M, y + 4, half, leading=18)
# one-line poll summary under the Spain text
d.text((M, y + 6), "Polls open 9 a.m. to 8 p.m.  •  PP ~32%  •  PSOE ~29%  •  Vox ~17%",
       font=font(SANS_B, 13), fill=INK)
y_left = y + 26
# Afghanistan (right)
y = headline("SCHOOL BLAST IN AFGHANISTAN KILLS 10, WOUNDS 110",
             font(SERIF_B, 22), x2, y0, half, leading=25)
y = para("An explosion at a primary and middle school outside Asadabad, in "
         "eastern Kunar province, killed 10 people and wounded 110 more, "
         "most of them children, officials said on Saturday. The blast, at "
         "10 a.m., appeared to come from a neighbouring depot storing "
         "explosives for mining companies; officials blamed negligence at "
         "the depot.",
         font(SERIF, 14), x2, y + 4, half, leading=18)
y_right = y
y = max(y_left, y_right) + 4
d.line([(M + half + 14, y0), (M + half + 14, y - 4)], fill=GREY, width=1)
y = rule(y, width=2)

# ---- third row: Ukraine | Black Friday ------------------------------
y0 = y + 2
y = headline("DRONE WAR ESCALATES OVER UKRAINE",
             font(SERIF_B, 22), M, y0, half, leading=25)
y = para("Russian drone attacks killed at least 10 civilians across Ukraine "
         "on Saturday, seven of them in a strike on an enterprise in "
         "Nizhyn, emergency services said. Russia said it shot down 1,246 "
         "Ukrainian drones overnight - one of its largest tallies of the "
         "war - with more than 460 aimed at the Moscow region.",
         font(SERIF, 14), M, y + 4, half, leading=18)
y_left = y
y = headline("BLACK FRIDAY SALES HIT RECORD $13.1 BILLION",
             font(SERIF_B, 22), x2, y0, half, leading=25)
y = para("Americans spent a record $13.1 billion online on Black Friday, up "
         "11.1% on last year, Adobe Analytics said - beating its $12.9 "
         "billion forecast as shoppers bought electronics and toys. A "
         "magnitude 5.0 quake off Manhattan Beach shook Los Angeles on "
         "Saturday, felt by nearly 16 million people; no major "
         "damage was reported.",
         font(SERIF, 14), x2, y + 4, half, leading=18)
y_right = y
y = max(y_left, y_right) + 4
d.line([(M + half + 14, y0), (M + half + 14, y - 4)], fill=GREY, width=1)
y = rule(y, width=2)

# ---- briefs strip (two columns) --------------------------------------
y = kicker("THE DAY IN BRIEF", M, y + 2, W - 2 * M, fill=INK)
briefs = [
    ("IRAN SAYS HORMUZ STAYS SHUT", "Tehran vows to confront the US "
     "blockade and says it downed a drone over the strait."),
    ("GAZA ENVOY SURVIVES STRIKE", "Hamas says Israel tried to kill "
     "envoy Izz al-Din al-Hayya in Gaza City; he survived."),
    ("UN ENVOY BARRED", "Costa Rica held UN envoy Francesca Albanese "
     "two nights at the airport; she flew to Mexico."),
    ("SHIP SINKS OFF CUBA", "A Panama-flagged cargo vessel sank off "
     "Cuba's west coast; one crew member dead, three missing."),
    ("TAIWAN VOTES", "The ruling DPP gained six city and county posts in "
     "local elections; the KMT kept Taipei."),
]
bf = font(SERIF, 13)
bfb = font(SERIF_B, 13)


def brief(head, text, x, yy, width):
    lines = wrap(head + " — " + text, bf, width)
    head_w = d.textlength(head + " — ", font=bfb)
    d.text((x, yy), head + " — ", font=bfb, fill=INK)
    d.text((x + head_w, yy), lines[0][len(head) + 3:], font=bf, fill=INK)
    yy += 15
    for extra in lines[1:]:
        d.text((x, yy), extra, font=bf, fill=INK)
        yy += 15
    return yy + 1


y += 2
y_left = y
for head, text in briefs[:3]:
    y_left = brief(head, text, M, y_left, half)
y_right = y
for head, text in briefs[3:]:
    y_right = brief(head, text, x2, y_right, half)
y = max(y_left, y_right)
d.line([(M + half + 14, y), (M + half + 14, y)], fill=GREY, width=1)

# ---- footer ----------------------------------------------------------
y = rule(y + 1, width=2)
foot = ("The Daily World Record  •  Sunday 29 November 2026  •  Sources: "
        "Reuters, AP, AFP, Al Jazeera, Adobe Analytics")
centred(foot, font(SANS, 11), M, y + 1, W - 2 * M, fill=GREY)

img.save("entry.png", "JPEG", quality=88, optimize=True)
print("saved entry.png")

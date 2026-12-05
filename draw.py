#!/usr/bin/env python3
"""Draw a one-page world news front page for Friday 4 December 2026.

Every story below was reported on 4 December 2026 by Reuters, AFP,
the European Council, the UN, WHO, OECD or national police statements
carried by those wires. Wording stays close to the reports.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

W = H = 1024
M = 28

LEAD = (
    "EUROPE",
    "Allies align on Ukraine peace talks as strikes go on",
    "EU, E5, NATO and Ukraine met US envoys Witkoff and Kushner "
    "by video on 4 Dec, said they are ready for talks with Russia, "
    "and urged Moscow to agree a date without delay. Russian "
    "strikes on Kyiv and other regions continued. The EU paid "
    "Ukraine another 1.79 billion euros for defence.",
)
SIDE = (
    "INDONESIA",
    "Papua unrest: police put toll at 62 dead",
    "National police said 62 people died, 69 were injured and "
    "11,111 displaced in riots across Papua, 39 of the dead in "
    "Wamena, after a dormitory attack in Kendari and false "
    "reports that 18 Papuan students had been killed.",
)

STORIES = [
    ("STRAIT OF HORMUZ", "Iran says 3 tankers hit mines",
     "The IRGC said three oil tankers struck naval mines trying "
     "to transit Hormuz. A tanker burned off Fujairah."),
    ("LEBANON", "Hezbollah calls a day of rage",
     "Protesters gathered at mosques nationwide against the "
     "cabinet move on Hezbollah weapons transfers."),
    ("GAZA", "Winter storm floods tent camps",
     "Heavy rain flooded displacement sites, called "
     "disaster areas by Gaza officials."),
    ("SYRIA", "Israel strikes six armed men",
     "The Israeli military said it struck six armed suspects "
     "in southern Syria near the Golan Heights."),
    ("CHINA / N. KOREA", "Kim makes first state visit to China",
     "Kim Jong Un arrived by armoured train for a "
     "1-3 Dec state visit, Reuters reported."),
    ("ARIZONA, USA", "TSMC Arizona plan stays $265bn",
     "The company clarified no new addition at the "
     "Phoenix groundbreaking with Trump."),
    ("UNITED STATES", "Jobs fall by 6,000 in November",
     "Payrolls shrank against forecasts. Unemployment "
     "eased to 4.0 percent."),
    ("CRYPTO", "Bitcoin drops below $50,000",
     "Bitcoin fell about 13.6 percent to near $45,600 on "
     "fears quantum computing could break its encryption."),
    ("MARKETS", "Nvidia delay drags Nasdaq down 2.4%",
     "Nvidia said it cannot file its quarterly report on "
     "time. The S&P 500 fell 1.5 percent."),
    ("GLOBAL ECONOMY", "OECD lifts 2026 growth to 3.2%",
     "The OECD raised its forecast from 2.9 percent, "
     "citing AI investment."),
    ("CLIMATE", "Strongest El Nino since 1950",
     "The WMO said this El Nino is the strongest on record, "
     "peaking in December or January."),
    ("SOMALIA", "Cholera cases hit yearly high",
     "WHO counted 2,514 suspected cases in a week, up over "
     "60 percent in three weeks amid floods."),
]

TICKER = [
    "NIGERIA: 9 travellers killed by a roadside bomb in Borno, police said",
    "MERCOSUR: Milei and Lula clash on trade at Montevideo summit",
    "SPORT: Platini sues FIFA in Marseille, seeking over 50m euros",
    "G20: Trump says Putin likely to skip Florida summit, Lavrov to lead Russia",
    "RUSSIA: 5 killed in accident at Sarov nuclear centre, Tass reported",
    "IRAN: Tehran hosts ECO summit, first regional economic summit in 17 years",
    "INDIA: central bank hikes key rate 0.5 points, more than expected",
    "JAPAN: yen slides past 161 per dollar, finance chiefs speak",
    "SOUTH KOREA: Yoon drone sentence cut from 30 to 23 years on appeal",
    "TECH: Anthropic to join Nasdaq-100 under fast-entry rules",
]

PALETTES = {
    "a": dict(paper=(247, 243, 233), ink=(24, 22, 20), muted=(92, 86, 76),
              accent=(178, 34, 34), blue=(18, 58, 110), rule=(24, 22, 20),
              box=(238, 231, 214), band=(24, 22, 20), band_ink=(247, 243, 233)),
    "b": dict(paper=(16, 22, 34), ink=(238, 240, 244), muted=(168, 178, 194),
              accent=(240, 96, 84), blue=(110, 176, 255), rule=(238, 240, 244),
              box=(26, 36, 54), band=(240, 96, 84), band_ink=(16, 22, 34)),
    "c": dict(paper=(255, 255, 255), ink=(17, 17, 17), muted=(107, 114, 128),
              accent=(217, 35, 35), blue=(17, 17, 17), rule=(17, 17, 17),
              box=(244, 244, 244), band=(217, 35, 35), band_ink=(255, 255, 255)),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, width, text, fnt, fill, leading):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story(draw, x, y, width, tag, head, dek, pal):
    draw.rectangle([x, y, x + 26, y + 5], fill=pal["accent"])
    draw.text((x + 34, y - 4), tag, font=font(SANS_B, 13), fill=pal["blue"])
    y += 16
    y = text_block(draw, x, y, width, head, font(SERIF_B, 21),
                   pal["ink"], 24)
    y += 2
    y = text_block(draw, x, y, width, dek, font(SANS, 14.5),
                   pal["muted"], 18)
    return y


def render(variant, out):
    pal = PALETTES[variant]
    img = Image.new("RGB", (W, H), pal["paper"])
    d = ImageDraw.Draw(img)
    # Masthead
    title = "THE WORLD TODAY"
    f = font(SERIF_B, 58)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 18), title, font=f, fill=pal["ink"])
    sub = "FRIDAY 4 DECEMBER 2026  -  ONE DAY OF WORLD NEWS IN ONE IMAGE"
    f = font(SANS_B, 16)
    tw = d.textlength(sub, font=f)
    d.text(((W - tw) / 2, 88), sub, font=f, fill=pal["accent"])
    d.rectangle([M, 116, W - M, 120], fill=pal["rule"])
    d.rectangle([M, 124, W - M, 126], fill=pal["rule"])
    # Lead and side
    lead_w = 600
    y = 140
    d.text((M, y), LEAD[0], font=font(SANS_B, 14), fill=pal["accent"])
    y = text_block(d, M, y + 20, lead_w, LEAD[1], font(SERIF_B, 36),
                   pal["ink"], 40)
    y = text_block(d, M, y + 4, lead_w, LEAD[2], font(SANS, 16),
                   pal["muted"], 21)
    sx = M + lead_w + 24
    sw = W - M - sx
    d.rectangle([sx - 12, 136, W - M, 336], fill=pal["box"])
    sy = 148
    d.text((sx, sy), SIDE[0], font=font(SANS_B, 14), fill=pal["accent"])
    sy = text_block(d, sx, sy + 20, sw, SIDE[1], font(SERIF_B, 25),
                    pal["ink"], 29)
    sy = text_block(d, sx, sy + 4, sw, SIDE[2], font(SANS, 14.5),
                    pal["muted"], 19)
    d.rectangle([M, 348, W - M, 350], fill=pal["rule"])
    # Grid: 3 columns, 5 rows
    cols, gap = 3, 24
    col_w = (W - 2 * M - (cols - 1) * gap) // cols
    top, row_h = 360, 108
    for i, (tag, head, dek) in enumerate(STORIES):
        cx = M + (i % cols) * (col_w + gap)
        cy = top + (i // cols) * row_h
        story(d, cx, cy, col_w, tag, head, dek, pal)
        if i % cols:
            d.line([cx - gap // 2, cy, cx - gap // 2, cy + row_h - 14],
                   fill=pal["muted"], width=1)
    # Ticker band
    by = top + 4 * row_h + 4
    d.rectangle([M, by, W - M, H - 22], fill=pal["band"])
    ty = by + 10
    d.text((M + 14, ty), "ALSO ON 4 DECEMBER",
           font=font(SANS_B, 14), fill=pal["band_ink"])
    ty += 24
    half = (len(TICKER) + 1) // 2
    for col in range(2):
        cx = M + 14 + col * ((W - 2 * M) // 2)
        cy = ty
        for item in TICKER[col * half:(col + 1) * half]:
            lines = wrap(d, item, font(SANS, 14), (W - 2 * M) // 2 - 28)
            for line in lines[:2]:
                d.text((cx, cy), line, font=font(SANS, 14),
                       fill=pal["band_ink"])
                cy += 17
            cy += 4
    foot = ("Sources: Reuters, AFP, European Council, United Nations, "
            "WHO, OECD and Indonesian national police, 4 Dec 2026.")
    d.text((M + 14, H - 48), foot, font=font(SANS, 13),
           fill=pal["band_ink"])
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])

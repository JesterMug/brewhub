#!/usr/bin/env python3
"""Generate the BrewHub demo catalogue: product artwork (SVG) and seed.sql.

Run from the repository root:  python3 demo/generate.py
Outputs:
  demo/img/products/*.svg   product artwork (copied into webroot/img/products at build time)
  demo/seed.sql             demo data for the GitHub Pages snapshot
All people, emails, addresses and orders are fictional.
"""
import os
import random
import textwrap
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(HERE, "img", "products")
random.seed(42)

# ---------------------------------------------------------------- catalogue
# (name, category, description, coffee attrs, variants[(size, price, stock)], bag colour, accent, extra photos)
COFFEES = [
    ("Ethiopia Yirgacheffe", "Single Origin",
     "Floral and tea-like with bright notes of bergamot, jasmine and ripe lemon. Grown at 1,900-2,200 m by smallholder farmers and fully washed for a clean, sparkling cup.",
     dict(roast=3, brew="Pour Over", bean="Arabica", process="Washed", caffeine="Medium", origin="Ethiopia", cert="Fair Trade"),
     [("250g", 21.00, 48), ("500g", 38.00, 30), ("1kg", 70.00, 12)], "#f3e6c9", "#c4622d", []),
    ("Colombia Huila Supremo", "Single Origin",
     "A balanced, crowd-pleasing coffee with caramel sweetness, red apple acidity and a smooth cocoa finish. Our go-to for filter brewing at home.",
     dict(roast=5, brew="Drip", bean="Arabica", process="Washed", caffeine="Medium", origin="Colombia", cert="Rainforest Alliance"),
     [("250g", 18.50, 64), ("500g", 34.00, 41), ("1kg", 62.00, 20)], "#d9a441", "#3b2a1a", ["img_68c1751320dca2.53255182.jpg"]),
    ("Guatemala Antigua", "Single Origin",
     "Grown in volcanic soil between three volcanoes. Full body with dark chocolate, toasted almond and a gentle spice that shines in a French press.",
     dict(roast=6, brew="French Press", bean="Arabica", process="Washed", caffeine="High", origin="Guatemala", cert="Direct Trade"),
     [("250g", 19.50, 35), ("500g", 36.00, 22)], "#2f4a3a", "#e2b04a", []),
    ("Kenya AA Nyeri", "Single Origin",
     "Big, juicy and complex: blackcurrant, grapefruit and a syrupy body. AA-grade beans from cooperatives on the slopes of Mount Kenya.",
     dict(roast=4, brew="Aeropress", bean="Arabica", process="Washed", caffeine="Medium", origin="Kenya", cert="Specialty Coffee Association"),
     [("250g", 23.00, 26), ("500g", 42.00, 14)], "#7a1f2b", "#f2d0a4", []),
    ("Sumatra Mandheling", "Single Origin",
     "Earthy and low in acidity with cedar, dark cocoa and herbal notes. A heavy-bodied classic that stands up to milk.",
     dict(roast=8, brew="French Press", bean="Arabica", process="Natural", caffeine="High", origin="Indonesia", cert="Organic"),
     [("250g", 19.00, 40), ("1kg", 66.00, 9)], "#1f3b4d", "#9fd3c7", []),
    ("Brazil Cerrado Natural", "Single Origin",
     "Nutty and chocolatey with low acidity and a creamy body. Sun-dried naturals from the Cerrado Mineiro plateau, ideal as a single-origin espresso.",
     dict(roast=6, brew="Espresso", bean="Arabica", process="Natural", caffeine="Medium", origin="Brazil", cert="UTZ"),
     [("250g", 17.00, 72), ("500g", 31.00, 50), ("1kg", 56.00, 25)], "#2b6e4f", "#f6d55c", ["img_68c5916ad0b179.46565024.jpg"]),
    ("Costa Rica Tarrazu Honey", "Single Origin",
     "Honey processed for extra sweetness: brown sugar, stone fruit and a silky mouthfeel. Micro-lot from the Tarrazu highlands.",
     dict(roast=4, brew="Pour Over", bean="Arabica", process="Honey", caffeine="Medium", origin="Costa Rica", cert="Direct Trade"),
     [("250g", 22.00, 31), ("500g", 40.00, 15)], "#e8b923", "#4a2c17", []),
    ("Jamaica Blue Mountain", "Single Origin",
     "One of the world's most sought-after coffees. Mild, clean and impeccably balanced, with notes of cinnamon, soursop and milk chocolate. Grown in the misty Blue Mountains and hand-sorted in small lots.",
     dict(roast=5, brew="Pour Over", bean="Arabica", process="Washed", caffeine="Medium", origin="Jamaica", cert="Shade-grown"),
     [("250g", 49.00, 10), ("500g", 92.00, 4)], "#141414", "#f4c430", ["img_68c16c6dd22b47.27046641.png"]),
    ("Panama Geisha Reserve", "Single Origin",
     "Our rarest release. Intensely floral with jasmine, peach and honeyed black tea. Limited lot - currently available on pre-order for the next harvest.",
     dict(roast=2, brew="Pour Over", bean="Arabica", process="Washed", caffeine="Low", origin="Panama", cert="Specialty Coffee Association"),
     [("100g", 38.00, 0), ("250g", 85.00, 0)], "#efe6f5", "#6b3fa0", []),
    ("Philippine Barako Liberica", "Single Origin",
     "Bold, smoky and unmistakable. Liberica beans from Batangas with a distinctive jackfruit aroma - traditionally brewed strong in a percolator.",
     dict(roast=7, brew="Percolate", bean="Liberica", process="Natural", caffeine="High", origin="Philippines", cert="Shade-grown"),
     [("250g", 20.00, 18), ("500g", 37.00, 8)], "#5b3a29", "#f0a35e", []),
    ("House Espresso Blend", "Blends",
     "Our signature espresso. Brazil and Colombia beans roasted for a thick crema with notes of hazelnut, milk chocolate and dried cherry. Built for flat whites.",
     dict(roast=7, brew="Espresso", bean="Arabica", process="Natural", caffeine="High", origin="Brazil & Colombia", cert="Fair Trade"),
     [("250g", 17.50, 90), ("500g", 32.00, 60), ("1kg", 58.00, 35)], "#3b2a1a", "#e9c46a", ["img_68c591394a3075.99141658.jpg"]),
    ("Morning Ritual Breakfast Blend", "Blends",
     "Bright, easy-drinking and sweet with notes of toffee, orange and toasted grain. The coffee for your first cup of the day.",
     dict(roast=5, brew="Drip", bean="Arabica", process="Washed", caffeine="Medium", origin="Central America", cert="Rainforest Alliance"),
     [("250g", 16.50, 55), ("500g", 30.00, 38), ("1kg", 54.00, 16)], "#f4a259", "#2d3047", []),
    ("Midnight Dark Roast", "Blends",
     "Intense and smoky with bittersweet chocolate, molasses and a long finish. A robusta-forward blend for those who like it strong.",
     dict(roast=9, brew="French Press", bean="Robusta", process="Natural", caffeine="High", origin="Vietnam & Brazil", cert="UTZ"),
     [("250g", 15.50, 44), ("500g", 28.00, 27), ("1kg", 50.00, 11)], "#101820", "#c0c0c0", []),
    ("Swiss Water Decaf Colombia", "Decaf",
     "All of the flavour, none of the jitters. Chemical-free Swiss Water decaffeination keeps the caramel and red fruit notes intact.",
     dict(roast=5, brew="Drip", bean="Arabica", process="Washed", caffeine="Decaf", origin="Colombia", cert="Organic"),
     [("250g", 19.00, 33), ("500g", 35.00, 17)], "#5c8d89", "#f9f8eb", []),
    ("Cold Brew Coarse Grind", "Cold Brew",
     "Pre-ground extra coarse for steeping overnight. Smooth, low-acid and naturally sweet with cocoa and caramel notes. Just add water and patience.",
     dict(roast=6, brew="Cold Brew", bean="Arabica", process="Natural", caffeine="Medium", origin="Brazil & Peru", cert="Organic"),
     [("500g", 29.00, 40), ("1kg", 52.00, 19)], "#2a9d8f", "#fefae0", []),
]

MERCH = [
    ("BrewHub Enamel Camp Mug", "Drinkware",
     "Speckled enamel mug for camp coffee and slow mornings. Lightweight, durable and holds 350 ml.",
     "Enamelled steel", [("350ml", 22.00, 40)], "mug", "#1d2b3a", ["img_68c62ce78108e6.05984902.jpg"]),
    ("Double-Wall Insulated Tumbler", "Drinkware",
     "Keeps coffee hot for 6 hours or cold brew icy for 12. Leak-proof lid and fits most car cup holders.",
     "Stainless steel", [("350ml", 34.00, 28), ("500ml", 39.00, 22)], "tumbler", "#c4622d", []),
    ("Ceramic Pour-Over Dripper", "Brewing Gear",
     "Spiral-ribbed ceramic dripper for an even, controlled extraction. Fits size 02 cone filters.",
     "Ceramic", [("1 unit", 32.00, 25)], "dripper", "#f3e6c9", []),
    ("Glass Cold Brew Jar", "Brewing Gear",
     "Borosilicate glass jar with a fine stainless mesh filter. Makes up to 1 litre of cold brew concentrate.",
     "Borosilicate glass", [("1L", 45.00, 15)], "jar", "#2a9d8f", []),
    ("Unbleached Paper Filters", "Brewing Gear",
     "Size 02 cone filters made from unbleached, compostable paper. Rinse before brewing for the cleanest cup.",
     "Unbleached paper", [("100 pack", 8.50, 120), ("200 pack", 15.00, 60)], "filters", "#d9a441", []),
    ("BrewHub Barista Apron", "Apparel",
     "Heavy waxed canvas with leather straps, a chest pocket for thermometers and two deep front pockets.",
     "Waxed canvas", [("One size", 59.00, 14)], "apron", "#3b2a1a", []),
    ("BrewHub Logo Tee", "Apparel",
     "Soft organic cotton tee with a small BrewHub chest logo. Relaxed fit.",
     "Organic cotton", [("S", 35.00, 20), ("M", 35.00, 26), ("L", 35.00, 18), ("XL", 35.00, 9)], "tee", "#2f4a3a", []),
    ("Cafe Oxford Shirt", "Apparel",
     "Crisp white oxford shirt worn by our cafe team. Breathable cotton with a button-down collar.",
     "Cotton", [("S", 69.00, 8), ("M", 69.00, 12), ("L", 69.00, 10)], "shirt", "#e9ecef", ["img_68c62f2e27dca6.10828119.jpg"]),
    ("Canvas Market Tote", "Accessories",
     "Sturdy cotton canvas tote with the BrewHub mark. Big enough for a kilo of beans and your groceries.",
     "Cotton canvas", [("One size", 24.00, 45)], "tote", "#e8dcc4", []),
]


def slug(name):
    return "".join(c.lower() if c.isalnum() else "-" for c in name).strip("-").replace("--", "-")


def text_color(bg):
    bg = bg.lstrip("#")
    r, g, b = int(bg[0:2], 16), int(bg[2:4], 16), int(bg[4:6], 16)
    return "#1b1b1b" if (0.299 * r + 0.587 * g + 0.114 * b) > 150 else "#fafafa"


# ---------------------------------------------------------------- artwork
def coffee_svg(name, attrs, size, bag, accent):
    lines = textwrap.wrap(name.upper(), 15)[:3]
    ink = text_color(bag)
    dots = "".join(
        f'<circle cx="{232 + i * 17}" cy="438" r="6" fill="{accent if i < attrs["roast"] else "none"}" stroke="{accent}" stroke-width="2"/>'
        for i in range(9)
    )
    title = "".join(
        f'<text x="300" y="{300 + i * 30}" text-anchor="middle" font-family="Georgia, serif" font-size="25" font-weight="700" fill="{ink}" letter-spacing="1">{escape(l)}</text>'
        for i, l in enumerate(lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f3ee"/><stop offset="1" stop-color="#e6ddd2"/></linearGradient>
    <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".18"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
  </defs>
  <rect width="600" height="600" fill="url(#bg)"/>
  <ellipse cx="300" cy="545" rx="170" ry="16" fill="#000" opacity=".12"/>
  <path d="M150 120 L450 120 L462 530 Q300 548 138 530 Z" fill="{bag}"/>
  <path d="M150 120 L450 120 L462 530 Q300 548 138 530 Z" fill="url(#shade)"/>
  <rect x="150" y="96" width="300" height="34" rx="3" fill="{bag}"/>
  <rect x="150" y="96" width="300" height="34" rx="3" fill="#000" opacity=".15"/>
  <g stroke="#000" stroke-opacity=".12" stroke-width="2">{"".join(f'<line x1="{160 + i * 14}" y1="100" x2="{160 + i * 14}" y2="126"/>' for i in range(21))}</g>
  <text x="300" y="190" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="22" font-weight="700" letter-spacing="8" fill="{accent}">BREWHUB</text>
  <line x1="230" y1="206" x2="370" y2="206" stroke="{accent}" stroke-width="2"/>
  <text x="300" y="242" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13" letter-spacing="3" fill="{ink}" opacity=".8">{escape(attrs["origin"].upper())}</text>
  {title}
  <text x="300" y="410" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12" letter-spacing="2" fill="{ink}" opacity=".75">ROAST LEVEL</text>
  {dots}
  <text x="300" y="485" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="13" letter-spacing="2" fill="{ink}" opacity=".8">{escape(attrs["process"].upper())} · {escape(attrs["bean"].upper())} · {escape(size)}</text>
</svg>
'''


MERCH_SHAPES = {
    "mug": lambda c, a: f'<rect x="190" y="200" width="190" height="230" rx="18" fill="{c}"/><path d="M380 250 q80 0 80 70 q0 70 -80 70" fill="none" stroke="{c}" stroke-width="26"/><ellipse cx="285" cy="200" rx="95" ry="16" fill="#000" opacity=".25"/><text x="285" y="330" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="20" font-weight="700" letter-spacing="5" fill="{a}">BREWHUB</text>',
    "tumbler": lambda c, a: f'<rect x="230" y="150" width="140" height="32" rx="8" fill="#333"/><path d="M225 182 L375 182 L355 470 Q300 482 245 470 Z" fill="{c}"/><text x="300" y="330" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="17" font-weight="700" letter-spacing="4" fill="{a}">BREWHUB</text>',
    "dripper": lambda c, a: f'<path d="M180 190 L420 190 L340 360 L260 360 Z" fill="{c}" stroke="#bfae93" stroke-width="4"/><rect x="230" y="360" width="140" height="20" rx="6" fill="{c}" stroke="#bfae93" stroke-width="4"/><path d="M380 220 q60 10 40 70" fill="none" stroke="{c}" stroke-width="18"/><rect x="200" y="400" width="200" height="90" rx="12" fill="#8a5a3b" opacity=".85"/><text x="300" y="285" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="4" fill="{a}">BREWHUB</text>',
    "jar": lambda c, a: f'<rect x="215" y="140" width="170" height="40" rx="8" fill="#555"/><rect x="200" y="180" width="200" height="300" rx="30" fill="#cfe8f0" opacity=".85" stroke="#9cc" stroke-width="4"/><rect x="214" y="260" width="172" height="206" rx="22" fill="#4a2c17" opacity=".85"/><rect x="285" y="180" width="30" height="240" fill="#999" opacity=".6"/><text x="300" y="235" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="4" fill="{c}">BREWHUB</text>',
    "filters": lambda c, a: "".join(f'<path d="M{170 + i * 18} {200 + i * 14} L{430 + i * 18} {200 + i * 14} L{360 + i * 18} {420 + i * 14} L{240 + i * 18} {420 + i * 14} Z" fill="{c}" stroke="#b8893a" stroke-width="2" opacity="{0.6 + i * 0.13}"/>' for i in range(4)) + f'<text x="327" y="330" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="4" fill="#3b2a1a">BREWHUB</text>',
    "apron": lambda c, a: f'<path d="M240 140 L360 140 L360 220 L430 260 L410 500 L190 500 L170 260 L240 220 Z" fill="{c}"/><path d="M240 140 Q300 60 360 140" fill="none" stroke="#a0522d" stroke-width="10"/><rect x="215" y="360" width="170" height="80" rx="6" fill="#000" opacity=".2"/><text x="300" y="300" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="18" font-weight="700" letter-spacing="5" fill="#e9c46a">BREWHUB</text>',
    "tee": lambda c, a: f'<path d="M230 150 Q300 190 370 150 L460 200 L420 270 L385 250 L385 480 L215 480 L215 250 L180 270 L140 200 Z" fill="{c}"/><path d="M230 150 Q300 190 370 150" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="6"/><text x="335" y="245" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="12" font-weight="700" letter-spacing="3" fill="#f3e6c9">BREWHUB</text>',
    "shirt": lambda c, a: f'<path d="M240 150 L300 180 L360 150 L455 200 L420 275 L385 255 L385 485 L215 485 L215 255 L180 275 L145 200 Z" fill="#fff" stroke="#ccc" stroke-width="3"/><path d="M240 150 L300 210 L360 150" fill="none" stroke="#bbb" stroke-width="4"/><line x1="300" y1="210" x2="300" y2="485" stroke="#ddd" stroke-width="3"/>' + "".join(f'<circle cx="300" cy="{240 + i * 50}" r="4" fill="#bbb"/>' for i in range(5)),
    "tote": lambda c, a: f'<path d="M245 230 Q245 130 300 130 Q355 130 355 230" fill="none" stroke="#b9a57f" stroke-width="14"/><rect x="180" y="220" width="240" height="270" rx="6" fill="{c}"/><circle cx="300" cy="340" r="58" fill="none" stroke="#3b2a1a" stroke-width="4"/><text x="300" y="346" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="15" font-weight="700" letter-spacing="3" fill="#3b2a1a">BREWHUB</text>',
}


def merch_svg(shape, colour):
    accent = text_color(colour)
    if accent == "#1b1b1b":
        accent = "#3b2a1a"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">
  <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f3ee"/><stop offset="1" stop-color="#e6ddd2"/></linearGradient></defs>
  <rect width="600" height="600" fill="url(#bg)"/>
  <ellipse cx="300" cy="520" rx="170" ry="16" fill="#000" opacity=".12"/>
  {MERCH_SHAPES[shape](colour, accent)}
</svg>
'''


# ---------------------------------------------------------------- SQL helpers
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str) and v.startswith("@@"):
        return v[2:]
    return "'" + str(v).replace("\\", "\\\\").replace("'", "''") + "'"


def insert(table, rows):
    if not rows:
        return ""
    cols = list(rows[0].keys())
    vals = ",\n".join("(" + ", ".join(q(r[c]) for c in cols) + ")" for r in rows)
    return f"INSERT INTO `{table}` (`" + "`, `".join(cols) + f"`) VALUES\n{vals};\n\n"


def days_ago(d, h=10):
    return f"@@(NOW() - INTERVAL {d} DAY - INTERVAL {h} HOUR)"


def main():
    os.makedirs(IMG_DIR, exist_ok=True)
    products, coffee, merch, images, variants = [], [], [], [], []
    pid = vid = iid = 0
    variant_index = []  # (vid, price, stock, product name)

    for name, cat, desc, attrs, vs, bag, accent, photos in COFFEES:
        pid += 1
        products.append(dict(id=pid, name=name, category=cat, description=desc,
                             date_created=days_ago(200 - pid * 5), date_modified=days_ago(30 - pid),
                             is_featured=1 if name == "Jamaica Blue Mountain" else 0))
        coffee.append(dict(product_id=pid, roast_level=str(attrs["roast"]), brew_type=attrs["brew"], bean_type=attrs["bean"],
                           processing_method=attrs["process"], caffeine_level=attrs["caffeine"],
                           origin_country=attrs["origin"], certifications=attrs["cert"]))
        fn = f"demo-{slug(name)}.svg"
        with open(os.path.join(IMG_DIR, fn), "w") as f:
            f.write(coffee_svg(name, attrs, vs[0][0], bag, accent))
        files = (photos[:1] + [fn] + photos[1:]) if name == "Jamaica Blue Mountain" else [fn] + photos
        for fn2 in files:
            iid += 1
            images.append(dict(id=iid, product_id=pid, image_file=fn2, date_created=days_ago(190)))
        for size, price, stock in vs:
            vid += 1
            sku = f"BH-{slug(name)[:10].upper().strip('-')}-{size.upper().replace(' ', '')}"
            variants.append(dict(id=vid, product_id=pid, size=size, price=price, stock=stock,
                                 date_created=days_ago(190), date_modified=days_ago(5), sku=sku))
            variant_index.append((vid, price, stock, name))

    for name, cat, desc, material, vs, shape, colour, photos in MERCH:
        pid += 1
        products.append(dict(id=pid, name=name, category=cat, description=desc,
                             date_created=days_ago(150 - pid), date_modified=days_ago(20), is_featured=0))
        merch.append(dict(product_id=pid, material=material))
        fn = f"demo-{slug(name)}.svg"
        with open(os.path.join(IMG_DIR, fn), "w") as f:
            f.write(merch_svg(shape, colour))
        for fn2 in photos + [fn]:
            iid += 1
            images.append(dict(id=iid, product_id=pid, image_file=fn2, date_created=days_ago(140)))
        for size, price, stock in vs:
            vid += 1
            sku = f"BH-{slug(name)[:10].upper().strip('-')}-{size.upper().replace(' ', '')}"
            variants.append(dict(id=vid, product_id=pid, size=size, price=price, stock=stock,
                                 date_created=days_ago(140), date_modified=days_ago(5), sku=sku))
            variant_index.append((vid, price, stock, name))

    # ---------------- people (all fictional)
    users = [
        dict(id=1, first_name="Demo", last_name="Owner", email="owner@brewhub.example", password="@@@demo_hash", user_type="superuser"),
        dict(id=2, first_name="Demo", last_name="Admin", email="admin@brewhub.example", password="@@@demo_hash", user_type="admin"),
    ]
    customers = [("Olivia", "Bennett"), ("Liam", "Carter"), ("Ava", "Nguyen"), ("Noah", "Patel"), ("Mia", "Rossi"),
                 ("Ethan", "Walker"), ("Chloe", "Kim"), ("Lucas", "Fischer"), ("Grace", "Okafor"), ("Leo", "Martins"),
                 ("Zoe", "Hughes"), ("Oscar", "Lindqvist")]
    streets = ["Bean Street", "Roast Lane", "Crema Avenue", "Harbour Road", "Market Street", "Orchard Way",
               "Station Parade", "Hillcrest Drive", "Riverside Terrace", "Maple Court", "Wattle Grove", "Seaview Road"]
    cities = [("Melbourne", "VIC", 3000), ("Sydney", "NSW", 2000), ("Brisbane", "QLD", 4000), ("Perth", "WA", 6000),
              ("Adelaide", "SA", 5000), ("Hobart", "TAS", 7000), ("Canberra", "ACT", 2600)]
    addresses = []
    for i, (fn_, ln) in enumerate(customers):
        uid = i + 3
        users.append(dict(id=uid, first_name=fn_, last_name=ln, email=f"{fn_.lower()}.{ln.lower()}@example.com",
                          password="@@@demo_hash", user_type="customer"))
        city, state, pc = cities[i % len(cities)]
        addresses.append(dict(id=i + 1, label="Home", recipient_full_name=f"{fn_} {ln}", recipient_phone=f"0400 {100 + i * 7:03d} {200 + i * 11:03d}",
                              property_type=["House", "Apartment"][i % 2], street=f"{10 + i * 3} {streets[i]}",
                              building=(f"Unit {i + 2}" if i % 2 else None), city=city, state=state, postcode=pc + i,
                              is_active=1, user_id=uid))
    for u in users:
        u["date_created"] = days_ago(180 - u["id"] * 6)
        u["date_modified"] = days_ago(10)

    # ---------------- orders
    orders, opv, invoices, inv_tx = [], [], [], []
    oid = opv_id = 0
    in_stock = [v for v in variant_index if v[2] > 0]
    preorder = [v for v in variant_index if v[2] == 0]
    day_offsets = sorted([random.randint(0, 110) for _ in range(34)] + [0, 1, 2, 3, 5, 6, 8], reverse=True)
    for n, d in enumerate(day_offsets):
        oid += 1
        cust = (n * 5) % len(customers)
        is_pre = n % 9 == 4
        status = "shipped" if (d > 6 and not is_pre) or (is_pre and d > 60) else "pending"
        orders.append(dict(id=oid, user_id=cust + 3, address_id=cust + 1, order_date=days_ago(d, 9 + n % 8), shipping_status=status))
        picks = random.sample(in_stock, random.choice([1, 1, 2, 2, 3]))
        if is_pre:
            picks = [random.choice(preorder)]
        total = 0.0
        for vid_, price, _, pname in picks:
            opv_id += 1
            qty = random.choice([1, 1, 1, 2, 2, 3])
            total += qty * price
            opv.append(dict(id=opv_id, order_id=oid, product_variant_id=vid_, quantity=qty, is_preorder=1 if is_pre else 0))
            if not is_pre:
                inv_tx.append(dict(product_variant_id=vid_, change_type="purchase", quantity_change=-qty,
                                   note=f"Order #{oid}", created_by=users[cust + 2]["email"], date_created=days_ago(d, 9 + n % 8)))
        shipping = 0 if total >= 60 else 9.95
        invoices.append(dict(id=oid, order_id=oid, payment_method="card",
                             transaction_number=f"pi_demo{oid:05d}{random.randint(100000, 999999)}", paid_amount=round(total + shipping, 2)))
    for vid_, price, stock, pname in variant_index:
        if stock > 0:
            inv_tx.append(dict(product_variant_id=vid_, change_type="adjustment", quantity_change=stock + 20,
                               note="Initial stock received", created_by="owner@brewhub.example", date_created=days_ago(185)))
    inv_tx.sort(key=lambda r: r["date_created"])
    for i, r in enumerate(inv_tx):
        r_ = {"id": i + 1}
        r_.update(r)
        inv_tx[i] = r_

    forms = []
    msgs = [
        ("Hannah", "Moore", "Do you offer wholesale pricing for cafes? We go through about 10 kg of espresso blend a week.", 0),
        ("Daniel", "Reyes", "Loved the Kenya AA! Will you have a natural-processed Ethiopian later this year?", 1),
        ("Priya", "Shah", "My order arrived quickly but one bag was slightly torn. Could I get a replacement?", 0),
        ("Tom", "Baker", "What grind size do you recommend for a Moka pot?", 1),
        ("Emily", "Clarke", "Is the Panama Geisha pre-order shipping before Christmas?", 0),
        ("Marco", "Bianchi", "Do you ship to New Zealand?", 0),
    ]
    for i, (fn_, ln, m, rep) in enumerate(msgs):
        forms.append(dict(id=i + 1, first_name=fn_, last_name=ln, email=f"{fn_.lower()}.{ln.lower()}@example.net", message=m,
                          replied_status=rep, date_created=days_ago(40 - i * 6), date_replied=(days_ago(38 - i * 6) if rep else None)))

    sql = ["-- BrewHub demo data (fictional). Generated by demo/generate.py.\n",
           "SET FOREIGN_KEY_CHECKS=0;\n\n"]
    for t in ["invoices", "inventory_transactions", "order_product_variants", "orders", "cart_items", "carts", "addresses",
              "forms", "product_images", "product_variants", "product_coffee", "product_merchandise", "products", "users"]:
        sql.append(f"DELETE FROM `{t}`;\n")
    sql.append("\n")
    sql += [insert("users", users), insert("addresses", addresses), insert("products", products),
            insert("product_coffee", coffee), insert("product_merchandise", merch), insert("product_images", images),
            insert("product_variants", variants), insert("orders", orders), insert("order_product_variants", opv),
            insert("invoices", invoices), insert("inventory_transactions", inv_tx), insert("forms", forms)]
    sql.append("SET FOREIGN_KEY_CHECKS=1;\n")
    with open(os.path.join(HERE, "seed.sql"), "w") as f:
        f.write("".join(sql))
    print(f"{len(products)} products, {len(variants)} variants, {len(images)} images, {len(users)} users, {len(orders)} orders")


if __name__ == "__main__":
    main()

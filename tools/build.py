#!/usr/bin/env python3
"""
INDUC Nigeria Limited — static site builder.

All page content lives in this one file (CONTENT section). Running

    python3 tools/build.py

regenerates every HTML page, sitemap.xml, robots.txt and assets/js/config.js
in the repository root. No third-party packages are needed.

The Web3Forms access key is read from the environment variable
WEB3FORMS_ACCESS_KEY or from a .env file in the repository root
(see .env.example). It is written into assets/js/config.js.
"""
import html
import json
import os
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://induc.org"
TODAY = date.today().isoformat()

# --------------------------------------------------------------------------
# CONTENT
# --------------------------------------------------------------------------
CO = {
    "name": "INDUC Nigeria Limited",
    "short": "INDUC",
    "tagline": "Advanced Chemicals. Uncompromising Safety.",
    "email": "info@induc.org",
    "phone": "+234 913 430 1112",
    "phone_href": "tel:+2349134301112",
    "street": "12 Albert Ogbodu Close",
    "area": "Alapere, Ketu",
    "city": "Lagos",
    "country": "Nigeria",
    "hours": "Monday – Friday, 8:00am – 5:00pm",
    "hours_short": "Mon – Fri · 8:00 – 17:00",
}
CO["address_line"] = f'{CO["street"]}, {CO["area"]}, {CO["city"]}'
MAP_Q = "12 Albert Ogbodu Close, Alapere, Ketu, Lagos, Nigeria"

# Photography: Unsplash (free licence, hotlinked through Unsplash's image CDN,
# which serves AVIF/WebP automatically). Local files are used as fallbacks.
IMG = {
    "hero": ("1513828742140-ccaa28f3eda0", "Stainless-steel process pipework and valves inside an industrial plant", "industrial-engineer.webp"),
    "tech_orange": ("1688841747582-41097036109d", "Smiling technician in a hard hat and high-visibility workwear", "safety-engineers.webp"),
    "tech_plaid": ("1621905252507-b35492cc74b4", "Engineer in a yellow hard hat standing beside site equipment", "safety-engineers.webp"),
    "beaker": ("1617155093730-a8bf47be792d", "Gloved hand holding a laboratory beaker of clear reagent", "chemical-lab.webp"),
    "pipette": ("1614935151651-0bea6508db6b", "Scientist pipetting samples into test tubes in a laboratory", "chemical-lab.webp"),
    "glassware": ("1766297247072-93fd815afef3", "Laboratory shelves stocked with clean glassware and reagents", "chemical-lab.webp"),
    "flasks": ("1784913108828-a7a36b9962e2", "Laboratory flasks and bottles of chemical reagents", "chemical-lab.webp"),
    "pumps": ("1693463735697-73df1f35930d", "Industrial pumps, valves and pipework in a plant room", "filtration-system.webp"),
    "stainless": ("1513828646384-e4d8ec30d2bb", "Stainless-steel filtration housings and process lines", "filtration-system.webp"),
    "filter_vessels": ("1653543362916-f7df09926982", "Row of pressure filter vessels on a treatment skid", "water-system.webp"),
    "compressor_tank": ("1737874132953-b39a4812875d", "Industrial air compressor with a horizontal air receiver tank", "compressed-air.webp"),
    "air_unit": ("1738918922725-d70c666ddccb", "Close view of blue industrial compressed-air equipment", "compressed-air.webp"),
    "machine": ("1558053604-ecb198495006", "Industrial motor and compressor assembly", "compressed-air.webp"),
    "water_tanks": ("1654220691341-be23a137bd0c", "Water treatment pressure vessels connected with blue pipework", "water-system.webp"),
    "clarifiers": ("1674578745937-c73f81bdda07", "Aerial view of circular water treatment clarifiers", "water-system.webp"),
    "water_aerial": ("1533163238111-4a7ced54f2e4", "Aerial view of a water treatment plant", "water-system.webp"),
    "hardhat_back": ("1622612023350-b15f063eabe6", "Engineer in a white hard hat and high-visibility vest on site", "safety-engineers.webp"),
    "woman_helmet": ("1581092570490-cc40829efaae", "Female engineer in a hard hat and safety vest on an industrial site", "safety-engineers.webp"),
    "ppe_pair": ("1694521787193-9293daeddbaa", "Two technicians in hard hats and safety vests inspecting a wall", "safety-engineers.webp"),
    "factory_team": ("1652211955967-99c892925469", "Production team working along a factory line", "industrial-engineer.webp"),
    "operator": ("1598299803204-b73796f43289", "Operator working on industrial machinery", "industrial-engineer.webp"),
    "warehouse": ("1553413077-190dd305871c", "High-bay warehouse aisle stocked with palletised goods", "industrial-engineer.webp"),
    "warehouse_walk": ("1586528116022-aeda1613c63d", "Staff walking through a modern warehouse", "industrial-engineer.webp"),
    "refinery": ("1786532852011-443cba5dc9fe", "Industrial processing plant with storage tanks at golden hour", "industrial-engineer.webp"),
    "plant_night": ("1768128834406-f5b1b962af9d", "Process plant illuminated at night", "industrial-engineer.webp"),
    "steam": ("1765218933298-dc55fdfb517a", "Insulated steam lines and stainless pipework in a factory", "filtration-system.webp"),
    "blower": ("1513828583688-c52646db42da", "Vacuum pump and filter assembly on stainless pipework", "filtration-system.webp"),
    "plant_blue": ("1670689334896-8fa8291daa27", "Industrial plant interior with pipe racks and tanks", "industrial-engineer.webp"),
    "factory_hall": ("1496247749665-49cf5b1022e9", "Interior of a large industrial production hall", "industrial-engineer.webp"),
}

SERVICES = [
    {
        "slug": "specialized-chemical-solutions",
        "num": "01",
        "title": "Specialised Chemical Solutions",
        "menu": "Chemical Solutions",
        "short": "High-purity reagents, laboratory supplies and commodity chemicals for manufacturing, oilfield and beverage sectors.",
        "img": "flasks", "card_img": "glassware",
        "icon": "drop",
        "kicker": ["Merck", "Thermo Fisher Scientific"],
        "headline": "Precision chemistry for industrial excellence",
        "intro": [
            "We are a stockist and distributor of specialty and commodity chemicals tailored for Nigeria's manufacturing and oilfield sectors. Our partnerships with global leaders such as <strong>Merck</strong> and <strong>Thermo Fisher Scientific</strong> give your laboratory and production lines access to high-purity, analytical-grade reagents and membrane filters.",
            "From breweries to home-care manufacturing, we supply consistent, traceable chemistry, backed by technical advisory so you specify the right grade for every process.",
        ],
        "caps": [
            ("Laboratory reagents & chemicals", "Comprehensive stock of analytical reagents and durable laboratory glassware."),
            ("Breweries & beverage chemicals", "Process and quality chemicals for the food and beverage industry."),
            ("Food raw materials", "Approved raw materials for food and ingredient manufacturing."),
            ("Personal & home-care chemicals", "Formulation chemistry for personal-care and household products."),
        ],
        "tags": ["Analytical reagents", "Lab glassware", "Beverage chemicals", "Home-care"],
    },
    {
        "slug": "advanced-filtration-gas-systems",
        "num": "02",
        "title": "Advanced Filtration & Gas Systems",
        "menu": "Filtration & Gas Systems",
        "short": "Parker-authorised liquid and gas filtration, with on-site nitrogen, hydrogen and zero-air generation.",
        "img": "stainless", "card_img": "stainless",
        "icon": "grid",
        "kicker": ["Authorised · Parker Hannifin"],
        "headline": "Engineered purity for critical processes",
        "intro": [
            "As an authorised distributor for <strong>Parker Hannifin</strong>, we provide liquid and gas filtration systems designed to meet the most stringent purity standards. Whether you require sterile steam or high-purity nitrogen, our systems keep operations efficient and contaminant-free.",
            "We size, supply and support complete filtration trains, plus on-site gas generation that removes your dependence on bottled supply.",
        ],
        "caps": [
            ("Process filtration", "Compressed air, gas, chemical and water microfiltration filters."),
            ("Gas generation", "On-site nitrogen, hydrogen and zero-air generators."),
            ("System support", "CO₂ purifiers and replaceable elements for all major filter brands."),
        ],
        "tags": ["Parker filtration", "Nitrogen generators", "Hydrogen & zero-air", "Spare elements"],
    },
    {
        "slug": "industrial-air-power-solutions",
        "num": "03",
        "title": "Industrial Air Power Solutions",
        "menu": "Air Power Solutions",
        "short": "Energy-efficient DENAIR compressors, dryers and air treatment engineered for demanding plants.",
        "img": "compressor_tank", "card_img": "compressor_tank",
        "icon": "fan",
        "kicker": ["Authorised · DENAIR"],
        "headline": "High-efficiency compressed air technology",
        "intro": [
            "Power your facility with reliable air-compression systems from <strong>DENAIR</strong>, a global leader in industrial air technology. We supply and maintain energy-efficient compressors that deliver consistent performance in demanding environments.",
            "From oil-free duty in sensitive processes to portable units on site, we match the machine to the load, then keep it running with genuine parts and dependable service.",
        ],
        "caps": [
            ("Compressor range", "Oil-free, centrifugal and portable air compressors."),
            ("Air treatment", "Refrigerant dryers, heatless purge desiccant dryers and high-capacity storage tanks."),
            ("Lifecycle service", "Genuine spares, scheduled maintenance and energy optimisation."),
        ],
        "tags": ["Oil-free compressors", "Desiccant dryers", "Air receivers", "Maintenance"],
    },
    {
        "slug": "water-treatment",
        "num": "04",
        "title": "Water Treatment",
        "menu": "Water Treatment",
        "short": "Design, supply and maintenance of water and wastewater systems for boilers, cooling towers and RO plants.",
        "img": "clarifiers", "card_img": "water_tanks",
        "icon": "wave",
        "kicker": ["Design · Supply · Maintain"],
        "headline": "Practical, cost-effective, sustainable water programmes",
        "intro": [
            "We provide industrial water-treatment solutions tailored to improve system efficiency, reliability and operating-cost control. Our services span the design, supply, installation, operation and maintenance of water and wastewater systems.",
            "We support critical applications including boilers, cooling towers, chillers, reverse-osmosis (RO) systems and effluent-treatment plants, delivering programmes that protect assets and meet regulatory requirements.",
        ],
        "caps": [
            ("Treatment chemicals", "Specialty and commodity chemicals, industrial salts, filter media and ion-exchange resins."),
            ("Treatment equipment", "Dosing pumps, FRP, mild-steel and stainless pressure vessels, softening and demineralisation plants."),
            ("Testing & monitoring", "pH, conductivity/TDS, hardness, iron, chlorine and silica test kits."),
            ("Technical support", "Water analysis, system assessment and recommendations for optimal, compliant performance."),
        ],
        "tags": ["Boilers & cooling", "RO systems", "Effluent treatment", "Test kits"],
    },
    {
        "slug": "safety-technical-consultancy",
        "num": "05",
        "title": "Safety & Technical Consultancy",
        "menu": "Safety & Consultancy",
        "short": "Chemical safety training and technical advisory built around a strict Zero-Incident culture.",
        "img": "ppe_pair", "card_img": "ppe_pair",
        "icon": "shield",
        "kicker": ["Zero Incidents · Zero Hurt"],
        "headline": "Commitment to zero-incident workplaces",
        "intro": [
            "Safety is the foundation of our business culture. We provide expert consultancy and specialised training programmes that equip your staff with the knowledge needed for safe chemical handling and emergency response.",
            "Our advisory turns compliance into everyday practice, so a Zero-Incident workplace becomes the norm, not the exception.",
        ],
        "caps": [
            ("Safety training", "Comprehensive courses on chemical labelling, storage and handling procedures."),
            ("Quality consultancy", "Technical advisory on emergency response and safe systems of work for regulatory compliance."),
        ],
        "tags": ["Chemical handling", "Emergency response", "Compliance", "Training"],
    },
]
SVC = {s["slug"]: s for s in SERVICES}

VALUES = [
    ("Quality Excellence", "beaker", "We supply genuine products from authorised manufacturers, with no grey imports, and help you specify the right grade for every process."),
    ("Safety & Responsibility", "ppe_pair", "Every service is built on a strict commitment to Zero Incidents and Zero Hurt, protecting your most valuable asset: your people."),
    ("Integrity & Professionalism", "woman_helmet", "Clear advice and honest specifications. We recommend what your operation needs and deliver what we commit to."),
    ("Technical Expertise", "pumps", "Decades of technical expertise across chemicals, filtration, compressed air and water treatment, backed by advisory and after-sales support."),
]

STATS = [  # figures carried over from INDUC's existing website — confirm before launch
    ("500", "+", "Genuine industrial products in our supply portfolio."),
    ("40", "+", "Tier-1 corporate clients supported across Nigeria."),
    ("12", "+", "Key industrial sectors served nationwide."),
    ("4", "", "Global partner brands: DENAIR, Parker, Merck and Thermo Fisher."),
]

PROCESS = [
    ("Consult & Assess", "hardhat_back", "clip", "We build project-specific risk assessments and quality plans aligned to your contract and regulatory requirements."),
    ("Source & Supply", "warehouse", "box", "We use authorised partnerships with global leaders such as Parker and DENAIR to provide genuine chemicals and equipment."),
    ("Design & Install", "plant_blue", "tool", "Our team handles expert installation of complex systems, including water purification plants and liquid and gas filtration units."),
    ("Train & Maintain", "operator", "shield", "We equip your workforce with comprehensive chemical safety training to sustain a Zero-Incident workplace culture."),
]

WHY = [
    ("Authorised global partnerships", "Direct access to genuine products from DENAIR, Parker Hannifin, Merck and Thermo Fisher Scientific."),
    ("Genuine industrial products", "Traceable supply with no grey imports and no compromise on quality."),
    ("Technical expertise", "Engineers who specify, install and support the systems we supply."),
    ("Local supply capability", "Importation, stockholding and local production under one roof for faster turnaround."),
    ("Safety culture", "A Zero-Harm standard that protects people first on every job."),
    ("Customer support", "Genuine spares, scheduled maintenance and responsive after-sales care."),
]

PARTNERS = [
    ("DENAIR", "Compressed air", "Authorised partner for energy-efficient oil-free, centrifugal and portable air compressors and air treatment.", "industrial-air-power-solutions"),
    ("Parker Hannifin", "Filtration & gas", "Authorised distributor for liquid and gas filtration and on-site nitrogen, hydrogen and zero-air generation.", "advanced-filtration-gas-systems"),
    ("Merck", "Laboratory chemistry", "High-purity analytical-grade reagents and membrane filters for laboratories and production lines.", "specialized-chemical-solutions"),
    ("Thermo Fisher Scientific", "Laboratory supply", "Laboratory reagents, consumables and equipment for quality control and research.", "specialized-chemical-solutions"),
]

PORTFOLIO = [  # equipment & solution categories from INDUC's existing gallery and service scope
    ("Oil-free water-lubricated compressor", "air", "Air Power", "compressor_tank", "Oil-free compression for processes that cannot tolerate oil carry-over."),
    ("Full filtration assembly", "filtration", "Filtration", "stainless", "Multi-stage liquid and gas filtration trains sized to your purity target."),
    ("Water softening & demineralisation", "water", "Water Treatment", "water_tanks", "Pressure vessels, softening and demineralisation plants for boiler and process water."),
    ("Laboratory reagent supply", "chemicals", "Chemicals", "beaker", "Analytical-grade reagents and glassware for quality-control laboratories."),
    ("Steam filtration line", "filtration", "Filtration", "steam", "Sterile and culinary steam filtration for food, beverage and pharmaceutical lines."),
    ("Externally-heated purge desiccant dryer", "air", "Air Treatment", "air_unit", "Very low dew-point compressed air for sensitive instruments and processes."),
    ("Compressed air dryer skid", "air", "Air Treatment", "machine", "Refrigerant and desiccant drying with storage for stable plant air."),
    ("Sample analyzer filters", "filtration", "Filtration", "filter_vessels", "Protection for online analysers and sampling systems."),
    ("Vacuum pump filters", "filtration", "Filtration", "blower", "Inlet and exhaust filtration that extends vacuum pump life."),
    ("Effluent & RO support", "water", "Water Treatment", "clarifiers", "Chemicals, test kits and technical support for RO and effluent-treatment plants."),
    ("Plant air-power installation", "air", "Air Power", "factory_hall", "Compressor rooms designed, installed and maintained for reliable supply."),
    ("Chemical safety training", "safety", "Safety", "ppe_pair", "On-site courses in chemical labelling, storage, handling and emergency response."),
]
PF_FILTERS = [("all", "All"), ("air", "Air Power"), ("filtration", "Filtration"), ("water", "Water Treatment"), ("chemicals", "Chemicals"), ("safety", "Safety")]

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"), ("projects.html", "Projects"), ("contact.html", "Contact Us"), ("quote.html", "Request a Quote")]

# --------------------------------------------------------------------------
# HELPERS
# --------------------------------------------------------------------------
e = html.escape
AC = ' aria-current="page"'
PAD2 = ' data-pad="2"'


def unsplash(pid, w, h=None, q=70):
    u = f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q={q}"
    if h:
        u += f"&h={h}"
    return u


def img(key, w, h, cls="", lazy=True, sizes="(max-width: 860px) 100vw, 50vw", alt=None, priority=False):
    pid, default_alt, fb = IMG[key]
    alt = default_alt if alt is None else alt
    widths = [480, 768, 1080, 1440, 1920]
    widths = [x for x in widths if x <= max(w * 2, 480)]
    srcset = ", ".join(f"{unsplash(pid, x, round(h * x / w))} {x}w" for x in widths)
    attrs = [
        f'src="{unsplash(pid, w, h)}"', f'srcset="{srcset}"', f'sizes="{sizes}"',
        f'width="{w}"', f'height="{h}"', f'alt="{e(alt)}"', 'decoding="async"',
        f'data-fallback="assets/img/{fb}"',
    ]
    attrs.append('loading="eager" fetchpriority="high"' if priority else ('loading="lazy"' if lazy else 'loading="eager"'))
    if cls:
        attrs.append(f'class="{cls}"')
    return "<img " + " ".join(attrs) + ">"


ICONS = {
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
    "arrow-r": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "arrow-l": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
    "arrow-up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
    "arrow-dr": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 7h10v10"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.4-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg>',
    "help": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.4"/><circle cx="12" cy="17" r=".6" fill="currentColor"/></svg>',
    "drop": '<svg viewBox="0 0 22 26" fill="currentColor" aria-hidden="true"><path d="M11 0C11 0 0 11.2 0 17.2 0 22.1 4.9 26 11 26s11-3.9 11-8.8C22 11.2 11 0 11 0Z"/></svg>',
    "clip": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h10a2 2 0 0 1 2 2v15H5z"/><path d="M8 8h6M8 12h6M8 16h3M17 9h3v12h-3"/></svg>',
    "box": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7 12 3l9 4-9 4-9-4Zm0 0v10l9 4 9-4V7M12 11v10"/></svg>',
    "tool": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m14 5 5 5-8 8-5 1 1-5 8-8M3 21h18M16 3l5 5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-12V5l-8-3-8 3v5c0 8 8 12 8 12Z"/><path d="m8 12 3 3 5-6"/></svg>',
}


def dot_icon(kind):
    """Dot-matrix service glyphs (7x7 grid) in the spirit of the reference's dotted icons."""
    pats = {
        "drop": ["...#...", "..###..", ".#####.", "#######", "#######", ".#####.", "..###.."],
        "grid": ["#.#.#.#", ".......", "#.#.#.#", ".......", "#.#.#.#", ".......", "#.#.#.#"],
        "fan": ["..#.#..", ".#...#.", "#..#..#", "..###..", "#..#..#", ".#...#.", "..#.#.."],
        "wave": [".......", ".##..##", "#..##..", ".......", ".##..##", "#..##..", "......."],
        "shield": ["#######", "#######", "#######", ".#####.", ".#####.", "..###..", "...#..."],
    }
    p = pats[kind]
    dots = []
    for y, row in enumerate(p):
        for x, c in enumerate(row):
            if c == "#":
                r = 2.6 if (x + y) % 2 == 0 else 1.9
                dots.append(f'<circle cx="{4 + x * 6.3:.1f}" cy="{4 + y * 6.3:.1f}" r="{r}"/>')
    return f'<svg class="dot-icon" viewBox="0 0 46 46" fill="currentColor" aria-hidden="true">{"".join(dots)}</svg>'


def btn(href, label, variant="", extra="", sr=""):
    cls = "btn" + (f" btn--{variant}" if variant else "")
    s = f'<span class="sr-only"> {e(sr)}</span>' if sr else ""
    return f'<a class="{cls}" href="{href}"{extra}><span>{e(label)}</span>{s}</a>'


def shead(label, title, count=None, h="h2", plain=False, tag_id=None):
    idattr = f' id="{tag_id}"' if tag_id else ""
    c = f'<span class="shead__count" aria-hidden="true">({count})</span>' if count else ""
    return f'''<div class="shead{' is-plain' if plain else ''}">
  <div><span class="label reveal">{e(label)}</span><{h} class="h2 shead__title"{idattr} data-split>{e(title)}</{h}></div>
  {c}
</div>'''


# --------------------------------------------------------------------------
# LAYOUT
# --------------------------------------------------------------------------
def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": SITE + "/#organization",
        "name": CO["name"],
        "url": SITE + "/",
        "logo": SITE + "/assets/img/logo.png",
        "image": SITE + "/assets/img/logo.png",
        "email": CO["email"],
        "telephone": "+2349134301112",
        "slogan": CO["tagline"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": CO["street"],
            "addressLocality": "Alapere, Ketu",
            "addressRegion": "Lagos",
            "addressCountry": "NG",
        },
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "08:00", "closes": "17:00",
        }],
        "areaServed": "NG",
    }


def head(page, title, desc, og_img="hero", extra_schema=None):
    url = SITE + "/" + ("" if page == "index.html" else page)
    schemas = [org_schema()] + (extra_schema or [])
    og = unsplash(IMG[og_img][0], 1200, 630)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    robots = '<meta name="robots" content="noindex">' if page == "404.html" else '<meta name="robots" content="index, follow">'
    canonical = "" if page == "404.html" else f'<link rel="canonical" href="{url}">'
    return f'''<!DOCTYPE html>
<html lang="en-NG" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
{canonical}
<meta name="theme-color" content="#14222D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{CO['name']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:locale" content="en_NG">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og}">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://images.unsplash.com" crossorigin>
<link rel="preload" href="assets/fonts/dm-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/dm-sans-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.className=document.documentElement.className.replace("no-js","js");setTimeout(function(){{if(!window.__inducReady)document.documentElement.classList.remove("js")}},2500);document.addEventListener("error",function(e){{var i=e.target;if(i.tagName==="IMG"&&i.dataset.fallback&&!i.dataset.fb){{i.dataset.fb=1;i.removeAttribute("srcset");i.src=i.dataset.fallback;}}}},true);</script>
<script src="assets/js/config.js" defer></script>
<script src="assets/js/site.js" defer></script>
{ld}
</head>'''


def header(page):
    links = "".join(
        f'<li><a href="{h}"{AC if is_current(page, h) else ""}>{e(l)}</a></li>'
        for h, l in NAV[:5]
    )
    mlinks = "".join(
        f'<a href="{h}"{AC if is_current(page, h) else ""}><span>{e(l)}</span></a>'
        for h, l in NAV
    )
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="curtain" aria-hidden="true"><img src="assets/img/logo-light.webp" alt="" width="521" height="224"></div>
<header class="header">
  <div class="container header__in">
    <a class="brand" href="index.html" aria-label="{CO['name']} — home"><img src="assets/img/logo-light.webp" alt="{CO['name']}" width="521" height="224"></a>
    <nav class="nav" aria-label="Main">
      <ul class="nav__links">{links}</ul>
      <div class="nav__actions">
        {btn("quote.html", "Request a Quote", "accent", ' style="min-height:42px;padding:12px 20px 12px 16px;font-size:.8125rem"')}
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu"><span class="menu-btn__label">Menu</span><span class="menu-btn__icon" aria-hidden="true"><span></span><span></span></span><span class="sr-only"> — open navigation</span></button>
      </div>
    </nav>
  </div>
</header>
<div class="menu" id="site-menu" role="dialog" aria-modal="true" aria-label="Site navigation" aria-hidden="true" inert>
  <div class="menu__scrim"></div>
  <div class="menu__panel">
    <div class="container">
      <div class="menu__top">
        <a href="index.html" aria-label="{CO['name']} — home"><img src="assets/img/logo.webp" alt="" width="521" height="224"></a>
        <button class="menu-close" type="button">Close {ICONS['close']}</button>
      </div>
      <div class="menu__body">
        <nav class="menu__links" aria-label="Site">{mlinks}</nav>
        <div class="menu__aside">
          {img("refinery", 620, 480, sizes="(max-width: 860px) 100vw, 40vw", alt="")}
          <p class="menu__aside-label">Need technical advice?</p>
          <a class="contact-card" href="{CO['phone_href']}"><span class="contact-card__icon">{ICONS['phone']}</span><span><b>Speak to an engineer</b><small>{CO['phone']}</small></span></a>
        </div>
      </div>
      <div class="menu__foot">
        <a href="{CO['phone_href']}">{CO['phone']}</a>
        <a href="mailto:{CO['email']}">{CO['email']}</a>
        <span>{e(CO['address_line'])}</span>
        <span>{CO['hours_short']}</span>
      </div>
    </div>
  </div>
</div>
<main id="main">'''


def is_current(page, href):
    if page == href:
        return True
    if href == "services.html" and page in SVC_PAGES:
        return True
    return False


SVC_PAGES = {s["slug"] + ".html" for s in SERVICES}

FOOT_ART = '''<svg viewBox="0 0 380 260" preserveAspectRatio="none" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><path d="M0 250C60 120 190 60 380 70"/><path d="M0 70C140 40 260 80 300 260"/><path d="M60 260C80 150 200 40 380 20" opacity=".5"/></svg>'''


def footer():
    nav = "".join(f'<a href="{h}">{e(l)}</a>' for h, l in NAV)
    svcs = "".join(f'<a href="{s["slug"]}.html">{e(s["title"])}</a>' for s in SERVICES)
    return f'''</main>
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__brand">
        <img src="assets/img/logo-light.webp" alt="{CO['name']}" width="521" height="224" loading="lazy">
        <p>Specialised chemicals, filtration, compressed air, water treatment and safety consultancy for Nigerian industry, delivered with an uncompromising commitment to safety.</p>
      </div>
      <div class="footer__art">{FOOT_ART}</div>
      <div class="footer__aside">
        <a class="back-top" href="#main" data-top>{ICONS['arrow-up']} Back to top</a>
        <div>
          <small>Talk to our technical team</small>
          <a class="contact-card is-ghost" href="{CO['phone_href']}"><span class="contact-card__icon">{ICONS['phone']}</span><span><b>Speak to an engineer</b><small style="color:#cfd9df;margin:0">{CO['phone']}</small></span></a>
        </div>
      </div>
    </div>
    <div class="footer__mid">
      <div><h2>Navigate</h2><nav class="footer__links" aria-label="Footer">{nav}</nav></div>
      <div><h2>Services</h2><div class="footer__links is-col">{svcs}</div></div>
      <div><h2>Contact</h2>
        <div class="footer__contact">
          <a href="mailto:{CO['email']}">{CO['email']}</a>
          <a href="{CO['phone_href']}">{CO['phone']}</a>
          <span>{e(CO['address_line'])}, {CO['country']}</span>
          <span>{CO['hours']}</span>
        </div>
      </div>
    </div>
    <div class="footer__bar">
      <span>© <span data-year>{date.today().year}</span> {CO['name']}. All rights reserved.</span>
      <span>{CO['tagline']}</span>
      <span>Designed and developed by <a href="https://www.e65web.com.ng/" target="_blank" rel="noopener">E65Web</a></span>
    </div>
  </div>
</footer>
</body>
</html>
'''


def cta(title="Let's power your next industrial project", text="Talk to our engineers about genuine chemicals, filtration, compressed air or water treatment, scoped to your site and delivered safely."):
    arcs = ''.join(f'<ellipse cx="720" cy="{560 + i * 40}" rx="{380 + i * 230}" ry="{360 + i * 120}"/>' for i in range(4))
    return f'''<section class="cta is-white" aria-labelledby="cta-title">
  <svg class="cta__arcs" viewBox="0 0 1440 560" preserveAspectRatio="xMidYMid slice" fill="none" stroke="currentColor" aria-hidden="true">{arcs}</svg>
  <span class="cta__stem" aria-hidden="true"></span>
  <div class="container cta__in">
    <h2 class="cta__title" id="cta-title" data-split>{e(title)}</h2>
    <p class="reveal" style="--d:1">{e(text)}</p>
    <div class="btn-row reveal" style="--d:2;justify-content:center">{btn("quote.html", "Request a Quote")}{btn(CO['phone_href'], "Speak to an Engineer", "outline")}</div>
  </div>
</section>'''


def page_hero(title, sub=None, crumbs=None, back=None):
    c = ""
    if crumbs:
        items = "".join(
            (f'<li><a href="{h}">{e(l)}</a></li>' if h else f'<li aria-current="page">{e(l)}</li>') for h, l in crumbs
        )
        c = f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}</ol></nav>'
    b = f'<a class="page-hero__back" href="{back[0]}">{ICONS["arrow-l"]} {e(back[1])}</a>' if back else ""
    s = f'<p class="page-hero__sub">{e(sub)}</p>' if sub else ""
    return f'''<section class="page-hero">
  <div class="container">
    {c}{b}
    <h1 class="page-hero__title" data-split>{e(title)}</h1>
    {s}
  </div>
</section>'''


def breadcrumb_schema(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + ("" if u == "index.html" else u)}
            for i, (u, n) in enumerate(items)
        ],
    }


def service_options(selected=None):
    opts = ['<option value="">Select a service</option>']
    for s in SERVICES:
        opts.append(f'<option value="{e(s["title"])}" data-slug="{s["slug"]}">{e(s["title"])}</option>')
    opts.append('<option value="General enquiry" data-slug="general">General enquiry</option>')
    return "".join(opts)


def field(id_, label, type_="text", required=False, full=False, ph="", auto="", extra="", textarea=False, select=None):
    req = ' <span class="req" aria-hidden="true">*</span>' if required else ""
    r = " required" if required else ""
    a = f' autocomplete="{auto}"' if auto else ""
    p = f' placeholder="{e(ph)}"' if ph else ""
    if textarea:
        ctl = f'<textarea id="{id_}" name="{id_}"{r}{p}{extra} aria-describedby="{id_}-err"></textarea>'
    elif select is not None:
        ctl = f'<select id="{id_}" name="{id_}"{r} aria-describedby="{id_}-err">{select}</select>'
    else:
        ctl = f'<input id="{id_}" name="{id_}" type="{type_}"{r}{a}{p}{extra} aria-describedby="{id_}-err">'
    return f'<div class="field{" is-full" if full else ""}"><label for="{id_}">{e(label)}{req}</label>{ctl}<span class="field__err" id="{id_}-err" aria-live="polite"></span></div>'


def form_common_foot(label):
    return f'''<div class="hp" aria-hidden="true"><label>Leave this box unchecked <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
  <p class="form-legal">Fields marked * are required. We use your details only to respond to this enquiry.</p>
  <div class="form__foot"><button class="btn" type="submit"><span>{e(label)}</span></button><p class="form__status" role="status" aria-live="polite"></p></div>'''


def contact_form(id_="contact-form", subject="Website enquiry", compact=False):
    fields = [
        field("name", "Full name", required=True, auto="name", ph="Your name"),
        field("company", "Company", auto="organization", ph="Company name"),
        field("email", "Email address", "email", required=True, auto="email", ph="name@company.com"),
        field("phone", "Phone number", "tel", auto="tel", ph="+234 …"),
        field("service", "Service of interest", full=True, select=service_options()),
        field("message", "How can we help?", required=True, full=True, ph="Tell us about your site, equipment or chemical requirement", textarea=True, extra=' minlength="10"'),
    ]
    return f'''<form class="form" id="{id_}" data-form data-subject="{e(subject)}" novalidate>
  {''.join(fields)}
  {form_common_foot("Send message")}
</form>'''


def quote_form():
    fields = [
        field("name", "Full name", required=True, auto="name", ph="Your name"),
        field("company", "Company", required=True, auto="organization", ph="Company name"),
        field("email", "Email address", "email", required=True, auto="email", ph="name@company.com"),
        field("phone", "Phone number", "tel", required=True, auto="tel", ph="+234 …"),
        field("service", "Service required", required=True, full=True, select=service_options()),
        field("requirement", "Product, equipment or chemical required", required=True, full=True, ph="e.g. 30 kW oil-free compressor, nitrogen generator, analytical reagents", extra=' minlength="5"'),
        field("quantity", "Quantity or capacity", ph="e.g. 2 units, 500 L, 40 m³/h"),
        field("location", "Site location", ph="City / State"),
        field("timeline", "Required by", full=True, select='<option value="">Select a timeframe</option><option>As soon as possible</option><option>Within 1 month</option><option>1 – 3 months</option><option>3 months or more</option><option>Planning / budgeting only</option>'),
        field("message", "Additional details", full=True, ph="Operating conditions, standards, existing equipment or anything else we should know", textarea=True),
    ]
    return f'''<form class="form" id="quote-form" data-form data-subject="Quote request" novalidate>
  {''.join(fields)}
  {form_common_foot("Request quote")}
</form>'''


# --------------------------------------------------------------------------
# SHARED SECTIONS
# --------------------------------------------------------------------------
def stats_block(dark=False):
    items = "".join(
        f'<div class="stat reveal" style="--d:{i}"><div class="stat__num" data-count="{n}" data-suffix="{s}"{PAD2 if len(n) == 1 else ""}>{n}{s}</div><p>{e(t)}</p></div>'
        for i, (n, s, t) in enumerate(STATS)
    )
    return f'<div class="stats">{items}</div>'


def process_section(count="08"):
    steps = ""
    for i, (t, im, ic, d) in enumerate(PROCESS):
        steps += f'''<article class="step" tabindex="0" aria-label="Step {i + 1}: {e(t)}">
  <div class="step__rail"><small>Step {i + 1}</small>{ICONS[ic]}</div>
  <div class="step__body"><h3>{e(t)}</h3><p>{e(d)}</p><div class="step__media">{img(im, 420, 240, sizes="420px")}</div></div>
</article>'''
    steps += f'''<div class="step-cta">
  <div class="step-cta__copy"><h3>Take the next step for your plant</h3><p>Talk to us about your requirement and get a clear, scoped recommendation from an engineer.</p>{btn("quote.html", "Request a Quote")}</div>
  <div class="step-cta__media">{img("tech_orange", 240, 420, sizes="200px", alt="")}</div>
</div>'''
    return f'''<section class="process is-dark" data-process aria-labelledby="process-title">
  <div class="process__pin"><div class="process__sticky">
    <div class="container">{shead("Our 4-step process", "A disciplined method from brief to running system.", count, tag_id="process-title")}</div>
    <div class="process__track">{steps}</div>
    <div class="container"><div class="process__hint" aria-hidden="true"><span>Scroll</span><span class="process__bar"><span></span></span><span>04 steps</span></div></div>
  </div></div>
</section>'''


def partners_section(count="09"):
    cells = "".join(
        f'''<div class="partner reveal" style="--d:{i}">
  <div class="partner__mark">{e(n)}</div>
  <span class="partner__role">{e(r)}</span>
  <p>{e(d)}</p>
  <a class="tlink" href="{l}.html">Related service<span class="sr-only"> for {e(n)}</span> {ICONS['arrow']}</a>
</div>''' for i, (n, r, d, l) in enumerate(PARTNERS)
    )
    return f'''<section class="section is-white" aria-labelledby="partners-title">
  <div class="container">
    {shead("Global partners", "Genuine products from the brands industry trusts.", count, tag_id="partners-title")}
    <div class="partners">{cells}</div>
    <p class="partners-note">Brand names are shown as text and belong to their respective owners.</p>
  </div>
</section>'''


def work_card(item, w=520, h=300, sizes="(max-width: 860px) 100vw, 40vw", show_desc=False, attrs=""):
    title, cat, label, im, desc = item
    d = f"<p>{e(desc)}</p>" if show_desc else ""
    return f'''<a class="work" href="projects.html#{cat}"{attrs}>
  <div class="work__media">{img(im, w, h, sizes=sizes)}<span class="work__view" aria-hidden="true">{ICONS['arrow']}</span></div>
  <div class="work__meta"><h3 class="work__title">{e(title)}</h3><div class="tags"><span class="tag">{e(label)}</span></div></div>
  {d}
</a>'''


# --------------------------------------------------------------------------
# PAGES
# --------------------------------------------------------------------------
def page_home():
    p = "index.html"
    out = [head(p, "INDUC Nigeria Limited | Industrial Chemicals, Filtration, Compressed Air & Water Treatment",
                "INDUC Nigeria Limited supplies specialised chemicals, Parker filtration and gas systems, DENAIR compressed air, water treatment and safety consultancy to industries across Nigeria."), header(p)]

    # 01 HERO
    out.append(f'''<section class="hero" aria-labelledby="hero-title">
  <div class="container hero__grid">
    <div class="hero__copy">
      <p class="hero__eyebrow anim-in">Advanced Chemicals. Uncompromising Safety.</p>
      <h1 class="h1 hero__title" id="hero-title" data-split style="--d:1">Industrial solutions that keep Nigeria moving.</h1>
      <div class="hero__rule rule-grow">
        <p class="hero__text anim-in" style="--d:3">We supply specialised chemicals, filtration systems, compressed air equipment and water treatment solutions that help industries across Nigeria operate safely and efficiently.</p>
        <div class="btn-row hero__actions anim-in" style="--d:4">{btn("services.html", "Explore Our Services")}{btn("quote.html", "Request a Quote", "light")}</div>
      </div>
    </div>
    <div class="hero__media mask" data-parallax="30">
      {img("hero", 470, 506, sizes="(max-width: 860px) 100vw, 470px", lazy=False, priority=True)}
      <div class="hero__media-tag"><span><b>Authorised supply</b><br>DENAIR · Parker · Merck · Thermo Fisher</span></div>
    </div>
  </div>
  <div class="container hero__bottom">
    <a class="scroll-link" href="#about">Scroll to explore {ICONS['arrow-dr']}</a>
    <div class="icon-links">
      <a class="icon-link" href="{CO['phone_href']}" aria-label="Call INDUC on {CO['phone']}">{ICONS['phone']}</a>
      <a class="icon-link" href="mailto:{CO['email']}" aria-label="Email {CO['email']}">{ICONS['mail']}</a>
      <a class="icon-link" href="contact.html#map" aria-label="Find our office in Alapere, Ketu">{ICONS['pin']}</a>
    </div>
  </div>
</section>''')

    # 02 ABOUT
    out.append(f'''<section class="section is-cream" id="about" aria-labelledby="about-title">
  <div class="container">
    {shead("About INDUC", "Global expertise. Local industrial solutions.", "02", tag_id="about-title")}
    <div class="about-grid">
      <div class="about-copy">
        <p class="lead reveal">We bridge global innovation and the day-to-day needs of Nigerian industry.</p>
        <p class="text-muted reveal" style="--d:1">INDUC Nigeria Limited delivers reliable industrial solutions through importation, stockholding and local production, with decades of technical expertise keeping Nigerian industry safe, efficient and at scale.</p>
        <p class="text-muted reveal" style="--d:2">Our authorised partnerships with DENAIR, Parker Hannifin, Merck and Thermo Fisher Scientific mean every product we supply is genuine, traceable and supported by engineers who understand your process.</p>
        <div class="reveal" style="--d:3">{btn("about.html", "Discover More", "outline")}</div>
      </div>
      <div class="about-cards">
        <div class="mini-card is-tint reveal" style="--d:1">
          <span class="mini-card__icon">{ICONS['target']}</span>
          <h3>Our mission</h3>
          <p>To deliver reliable industrial solutions and professional services that enhance operational efficiency, safety and quality for clients across Nigeria.</p>
        </div>
        <div class="mini-card is-ink reveal" style="--d:2">
          <span class="mini-card__icon">{ICONS['eye']}</span>
          <div><h3>Our vision</h3><p style="margin-top:10px">To be Nigeria's most trusted industrial solutions provider, recognised for quality delivery, technical excellence and a strong safety culture.</p></div>
        </div>
      </div>
      <div class="tall-media mask" data-parallax="40">{img("tech_orange", 360, 520, sizes="(max-width: 600px) 100vw, 30vw")}</div>
    </div>
  </div>
</section>''')

    # 03 VALUES + 04 STATS
    tabs = "".join(
        f'<button class="tab" role="tab" type="button" id="tab-{i}" aria-controls="panel-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{e(t)}</button>'
        for i, (t, _, _) in enumerate(VALUES)
    )
    imgs = "".join(img(im, 560, 500, cls=("is-active" if i == 0 else ""), sizes="(max-width: 860px) 100vw, 45vw").replace("<img ", '<img data-tab-img ')
                   for i, (_, im, _) in enumerate(VALUES))
    panels = "".join(
        f'<div class="tabpanel" role="tabpanel" id="panel-{i}" aria-labelledby="tab-{i}" tabindex="0"{"" if i == 0 else " hidden"}><div class="values__panel-head"><b>{e(t)}</b>{ICONS["drop"]}</div><p>{e(d)}</p></div>'
        for i, (t, _, d) in enumerate(VALUES)
    )
    out.append(f'''<section class="section is-white gridlines" aria-labelledby="values-title">
  <div class="container">
    <div class="values" data-tabs>
      <div class="values__label"><span class="label reveal">Our core values <span aria-hidden="true">(03)</span></span></div>
      <div class="values__main">
        <h2 class="values__title" id="values-title" data-split>The values behind every delivery</h2>
        <div class="tabs reveal" role="tablist" aria-label="Core values" aria-orientation="vertical" style="--d:2">{tabs}</div>
      </div>
      <div class="values__media reveal" style="--d:1">{imgs}<div class="values__panel">{panels}</div></div>
    </div>
    {stats_block()}
  </div>
</section>''')

    # 05 SERVICES
    cards = ""
    for i, s in enumerate(SERVICES):
        cards += f'''<article class="svc-card">
  <div class="svc-card__top"><div><span class="svc-card__num">{s["num"]}</span><h3 class="svc-card__title">{e(s["title"])}</h3></div></div>
  <div class="svc-card__body"><p>{e(s["short"])}</p>{dot_icon(s["icon"])}</div>
  <div class="svc-card__media-m" style="display:none;margin-top:20px;border-radius:12px;overflow:hidden;aspect-ratio:16/10">{img(s["card_img"], 600, 375, sizes="100vw")}</div>
  {btn(s["slug"] + ".html", "Learn more", sr="about " + s["title"])}
</article>'''
    simgs = "".join(img(s["card_img"], 540, 592, cls=("is-active" if i == 0 else ""), sizes="45vw", alt=s["title"] + ": " + IMG[s["card_img"]][1]) for i, s in enumerate(SERVICES))
    bars = "<i></i>" * len(SERVICES)
    thumbs = "".join(f"<div>{img(k, 200, 240, sizes='15vw', alt='')}</div>" for k in ["flasks", "filter_vessels", "compressor_tank", "water_tanks"])
    lines = '<svg class="lines" viewBox="0 0 400 200" preserveAspectRatio="none" fill="none" stroke="currentColor" aria-hidden="true"><path d="M0 160 400 40M80 0l120 200M260 0 180 200M0 60c120 40 260 30 400 120"/></svg>'
    out.append(f'''<section class="section is-grey" aria-labelledby="services-title">
  <div class="container">
    {shead("Our services", "Five disciplines. One standard of delivery.", "05", tag_id="services-title")}
    <div class="svc" data-svc>
      <div class="svc__list">{cards}</div>
      <div class="svc__media" aria-hidden="true">{simgs}<div class="svc__progress">{bars}</div><div class="svc__media-cap">Service <b>01</b> / 05</div></div>
    </div>
    <div class="strip-cta reveal">
      <div class="strip-cta__main">{lines}<h3>Your next industrial project starts here.</h3>{btn("quote.html", "Request a Quote")}</div>
      <div class="strip-cta__thumbs" aria-hidden="true">{thumbs}</div>
    </div>
  </div>
</section>''')

    # 06 FEATURED (equipment portfolio)
    pf = PORTFOLIO
    row1 = work_card(pf[0]) + work_card(pf[1])
    row2 = work_card(pf[2], 420, 300, "(max-width: 860px) 100vw, 30vw") + work_card(pf[3], 300, 300, "(max-width: 860px) 100vw, 22vw") + work_card(pf[4], 300, 300, "(max-width: 860px) 100vw, 22vw")
    out.append(f'''<section class="section is-darker" aria-labelledby="works-title">
  <div class="container">
    {shead("Equipment portfolio", "Systems we supply, install and keep running.", "06", tag_id="works-title")}
    <div class="works reveal">
      <div class="works__row is-two">{row1}</div>
      <div class="works__row is-four">{row2}
        <div class="works__count"><span class="works__count-num"><b>(05</b>/{len(pf):02d})</span><span class="works__bar" style="--p:{round(5 / len(pf) * 100)}%"><span></span></span>{btn("projects.html", "View All Projects", "outline-light")}</div>
      </div>
    </div>
    <p class="photo-note">Photographs are representative of each equipment category. They are not images of specific INDUC client installations.</p>
  </div>
</section>''')

    # 07 WHY CHOOSE
    wl = "".join(f'<li>{ICONS["check"]}<div><b>{e(t)}</b><span>{e(d)}</span></div></li>' for t, d in WHY)
    people = [("factory_team", "Industries served", "Manufacturing · Oilfield · Beverage"), ("warehouse_walk", "Local supply", "Importation · Stockholding"), ("tech_plaid", "Technical support", "Advisory · Maintenance")]
    pc = "".join(f'<div class="person reveal" style="--d:{i}">{img(k, 300, 480, sizes="(max-width: 860px) 60vw, 20vw", alt="")}<div><b>{e(t)}</b><span>{e(s)}</span></div></div>' for i, (k, t, s) in enumerate(people))
    out.append(f'''<section class="section is-cream" aria-labelledby="why-title">
  <div class="container">
    <div class="why">
      <div class="why__copy">
        <span class="label">Why choose INDUC <span aria-hidden="true">(07)</span></span>
        <h2 class="why__title" id="why-title" data-split>A partner in the plant room from day one.</h2>
        <ul class="why__list">{wl}</ul>
        {btn("about.html", "About INDUC", "outline")}
      </div>
      <div class="why__cards">{pc}</div>
    </div>
  </div>
</section>''')

    # 08 PROCESS
    out.append(process_section("08"))
    # 09 PARTNERS
    out.append(partners_section("09"))

    # 10 CONTACT
    out.append(f'''<section class="section is-cream" id="contact" aria-labelledby="contact-title">
  <div class="container">
    <div class="contact-grid">
      <div class="contact-intro">
        <span class="label reveal">Contact <span aria-hidden="true">(10)</span></span>
        <h2 class="h2" id="contact-title" data-split>Let's discuss your next industrial project.</h2>
        <p class="reveal">Tell us what you need, whether a chemical, a filtration train, a compressor or a full water-treatment programme, and our engineers will respond within one business day.</p>
        <ul class="info-list reveal" style="--d:1">
          <li><small>Email</small><a href="mailto:{CO['email']}">{CO['email']}</a></li>
          <li><small>Telephone</small><a href="{CO['phone_href']}">{CO['phone']}</a></li>
          <li><small>Office</small><span>{e(CO['address_line'])}, {CO['country']}</span></li>
          <li><small>Hours</small><span>{CO['hours']}</span></li>
        </ul>
        <div class="btn-row reveal" style="--d:2">{btn("quote.html", "Request a Quote")}{btn(CO['phone_href'], "Speak to an Engineer", "outline")}</div>
      </div>
      <div class="form-card reveal" style="--d:1">
        <h3>Send us a message</h3>
        <p>We reply to every enquiry within one business day.</p>
        {contact_form("home-contact-form")}
      </div>
    </div>
  </div>
</section>''')
    out.append(footer())
    return "\n".join(out)


def page_about():
    p = "about.html"
    out = [head(p, "About Us | INDUC Nigeria Limited",
                "Learn about INDUC Nigeria Limited: our mission, vision, values and the authorised global partnerships behind our industrial chemicals, filtration, compressed air and water treatment solutions.",
                og_img="tech_plaid", extra_schema=[breadcrumb_schema([("index.html", "Home"), ("about.html", "About Us")])]), header(p)]
    out.append(page_hero("Pioneering Nigeria's industrial excellence", "Global expertise and local commitment, delivering genuine products, engineered systems and a safety-first culture.", crumbs=[("index.html", "Home"), (None, "About Us")]))
    acc = [
        ("help", "Who we are", "INDUC Nigeria Limited bridges global innovation and local industrial needs. Through importation, stockholding and local production, we deliver reliable industrial solutions that fuel progress, with decades of technical expertise keeping Nigerian industry safe, efficient and at scale."),
        ("target", "Our mission", "To deliver reliable industrial solutions and professional services that enhance operational efficiency, safety and quality for clients across Nigeria."),
        ("eye", "Our vision", "To be Nigeria's most trusted industrial solutions provider, recognised for quality delivery, technical excellence and a strong safety culture."),
    ]
    items = "".join(f'<div class="acc__item{" is-active" if i == 0 else ""}" tabindex="0">{ICONS[ic]}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (ic, t, d) in enumerate(acc))
    out.append(f'''<section class="section is-white" aria-labelledby="who-title">
  <div class="container">
    {shead("Why choose us", "Genuine supply, engineered systems and a culture of safety.", "01", tag_id="who-title")}
    <div class="split">
      <div class="split__media mask">{img("tech_plaid", 460, 560, sizes="(max-width: 860px) 100vw, 40vw")}</div>
      <div class="split__aside"><div class="acc reveal" data-acc>{items}</div></div>
    </div>
  </div>
</section>''')
    cul = "".join(f'<div class="reveal" style="--d:{i}"><b>0{i + 1}</b><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, _, d) in enumerate(VALUES))
    out.append(f'''<section class="section is-cream" aria-labelledby="culture-title">
  <div class="container">
    {shead("Our core values", "Built on quality, safety and integrity.", "02", tag_id="culture-title")}
    <div class="culture">{cul}</div>
    {stats_block()}
  </div>
</section>''')
    wl = "".join(f'<li>{ICONS["check"]}<div><b>{e(t)}</b><span>{e(d)}</span></div></li>' for t, d in WHY)
    people = [("woman_helmet", "Safety culture", "Zero incidents · Zero hurt"), ("warehouse", "Stockholding", "Faster turnaround in Nigeria"), ("hardhat_back", "Field engineering", "Installation · Commissioning")]
    pc = "".join(f'<div class="person reveal" style="--d:{i}">{img(k, 300, 480, sizes="(max-width: 860px) 60vw, 20vw", alt="")}<div><b>{e(t)}</b><span>{e(s)}</span></div></div>' for i, (k, t, s) in enumerate(people))
    out.append(f'''<section class="section is-grey" aria-labelledby="edge-title">
  <div class="container">
    <div class="why">
      <div class="why__copy">
        <span class="label">The INDUC edge <span aria-hidden="true">(03)</span></span>
        <h2 class="why__title" id="edge-title" data-split>Technical precision with a safety-first culture.</h2>
        <ul class="why__list">{wl}</ul>
        {btn("services.html", "Explore Services", "outline")}
      </div>
      <div class="why__cards">{pc}</div>
    </div>
  </div>
</section>''')
    out.append(process_section("04"))
    out.append(partners_section("05"))
    out.append(cta())
    out.append(footer())
    return "\n".join(out)


def page_services():
    p = "services.html"
    schema = [breadcrumb_schema([("index.html", "Home"), ("services.html", "Services")]), {
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{SITE}/{s["slug"]}.html', "name": s["title"]} for i, s in enumerate(SERVICES)],
    }]
    out = [head(p, "Industrial Services | INDUC Nigeria Limited",
                "Specialised chemical solutions, advanced filtration and gas systems, industrial air power, water treatment and safety and technical consultancy from INDUC Nigeria Limited.",
                og_img="stainless", extra_schema=schema), header(p)]
    out.append(page_hero("Five disciplines. One standard of delivery.", "Industrial products, engineered systems and technical services for manufacturing, oilfield, food and beverage and process industries.", crumbs=[("index.html", "Home"), (None, "Services")]))
    rows = ""
    for s in SERVICES:
        tags = "".join(f"<li>{e(t)}</li>" for t in s["tags"])
        rows += f'''<article class="svc-row reveal">
  <div class="svc-row__copy">{dot_icon(s["icon"])}<span class="svc-row__num">{s["num"]}</span><h2>{e(s["title"])}</h2><p>{e(s["short"])}</p><ul aria-label="Includes">{tags}</ul>{btn(s["slug"] + ".html", "View details", "outline", sr="for " + s["title"])}</div>
  <div class="svc-row__media">{img(s["card_img"], 560, 420, sizes="(max-width: 860px) 100vw, 45vw")}</div>
</article>'''
    out.append(f'''<section class="section is-cream" aria-labelledby="svc-list-title">
  <div class="container">
    {shead("What we do", "Explore our industrial services.", "01", tag_id="svc-list-title")}
    <div class="svc-rows">{rows}</div>
  </div>
</section>''')
    out.append(process_section("02"))
    out.append(cta())
    out.append(footer())
    return "\n".join(out)


def page_service(s):
    p = s["slug"] + ".html"
    schema = [breadcrumb_schema([("index.html", "Home"), ("services.html", "Services"), (p, s["title"])]), {
        "@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["short"],
        "provider": {"@id": SITE + "/#organization"}, "areaServed": "NG", "url": f"{SITE}/{p}",
    }]
    out = [head(p, f'{s["title"]} | INDUC Nigeria Limited', s["short"] + " Serving industries across Nigeria.", og_img=s["img"], extra_schema=schema), header(p)]
    out.append(page_hero(s["title"], s["headline"], back=("services.html", "Back to services")))
    kick = "".join(f"<span>{e(k)}</span>" for k in s["kicker"])
    intro = "".join(f"<p>{t}</p>" for t in s["intro"])
    caps = "".join(f'<li><span>{i + 1:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(s["caps"]))
    others = "".join(
        f'<a class="other-svc" href="{o["slug"]}.html"><div>{img(o["card_img"], 320, 240, sizes="(max-width: 600px) 100vw, 25vw", alt="")}</div><small>{o["num"]}</small><b>{e(o["title"])}</b></a>'
        for o in SERVICES if o is not s
    )
    out.append(f'''<section class="section is-cream">
  <div class="container is-narrow">
    <div class="detail-media mask">{img(s["img"], 800, 450, sizes="(max-width: 860px) 100vw, 800px", lazy=False)}</div>
    <div class="article">
      <div class="kicker reveal">{kick}</div>
      <div class="reveal">{intro}</div>
      <h2 data-split>What we provide</h2>
      <ul class="cap-list reveal">{caps}</ul>
      <div class="detail-cta reveal">
        <div><h2>Need this for your site?</h2><p>Get a scoped quotation with genuine, authorised product and a safety-first installation plan.</p></div>
        <div class="btn-row">{btn("quote.html?service=" + s["slug"], "Request a Quote", "accent")}{btn(CO["phone_href"], "Speak to an Engineer", "outline-light")}</div>
      </div>
    </div>
  </div>
</section>
<section class="section is-white" aria-labelledby="other-title">
  <div class="container">
    {shead("More services", "Explore our other disciplines.", None, tag_id="other-title")}
    <div class="other-svcs">{others}</div>
  </div>
</section>''')
    out.append(cta())
    out.append(footer())
    return "\n".join(out)


def page_projects():
    p = "projects.html"
    out = [head(p, "Projects & Equipment Portfolio | INDUC Nigeria Limited",
                "Explore the compressed air, filtration, water treatment, chemical and safety solutions INDUC Nigeria Limited supplies, installs and maintains.",
                og_img="compressor_tank", extra_schema=[breadcrumb_schema([("index.html", "Home"), ("projects.html", "Projects")])]), header(p)]
    out.append(page_hero("Projects & equipment portfolio", "The systems and solution categories we supply, install and maintain for industry across Nigeria.", crumbs=[("index.html", "Home"), (None, "Projects")]))
    fl = "".join(f'<button class="filter" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(l)}</button>' for k, l in PF_FILTERS)
    cards = "".join(work_card(it, 420, 300, "(max-width: 600px) 100vw, (max-width: 1024px) 50vw, 33vw", show_desc=True, attrs=f' data-category="{it[1]}" id="pf-{i}"').replace(f'href="projects.html#{it[1]}"', f'href="{svc_for(it[1])}.html" aria-label="{e(it[0])} — view related service"') for i, it in enumerate(PORTFOLIO))
    out.append(f'''<section class="section is-darker" aria-labelledby="pf-title">
  <div class="container">
    {shead("Portfolio", "Equipment and solutions by category.", f"{len(PORTFOLIO):02d}", tag_id="pf-title")}
    <div class="filters" role="group" aria-label="Filter portfolio by category">{fl}</div>
    <p id="filter-status" class="sr-only" aria-live="polite"></p>
    <div class="pf-grid">{cards}</div>
    <p class="photo-note">Photographs are representative of each equipment category. They are not images of specific INDUC client installations. Case studies of completed client projects can be added here once approved photographs are available.</p>
  </div>
</section>''')
    out.append(f'''<script>(function(){{var h=location.hash.slice(1);if(!h)return;document.addEventListener("DOMContentLoaded",function(){{var b=document.querySelector('[data-filter="'+h+'"]');if(b)b.click();}});}})();</script>''')
    out.append(cta("Planning an installation?", "Share your requirement and our engineers will recommend the right equipment, then supply, install and maintain it."))
    out.append(footer())
    return "\n".join(out)


def svc_for(cat):
    return {"air": "industrial-air-power-solutions", "filtration": "advanced-filtration-gas-systems", "water": "water-treatment", "chemicals": "specialized-chemical-solutions", "safety": "safety-technical-consultancy"}[cat]


def page_contact():
    p = "contact.html"
    out = [head(p, "Contact Us | INDUC Nigeria Limited",
                f"Contact INDUC Nigeria Limited at {CO['address_line']}. Call {CO['phone']} or email {CO['email']} to speak with our technical team.",
                og_img="tech_orange", extra_schema=[breadcrumb_schema([("index.html", "Home"), ("contact.html", "Contact Us")])]), header(p)]
    out.append(page_hero("We are here to help your operation run safely.", "Speak to our technical team about chemicals, filtration, compressed air, water treatment or safety training.", crumbs=[("index.html", "Home"), (None, "Contact Us")]))
    out.append(f'''<section class="section is-white" aria-labelledby="contact-title">
  <div class="container">
    <div class="contact-grid">
      <div class="contact-intro">
        <span class="label reveal">Get in touch</span>
        <h2 class="h2" id="contact-title" data-split>Let's discuss your next industrial project.</h2>
        <p class="reveal">Tell us what you need and our engineers will respond within one business day.</p>
        <div class="media-info">
          <div class="split__media mask">{img("tech_orange", 300, 380, sizes="(max-width: 860px) 100vw, 20vw")}</div>
          <ul class="info-list reveal">
            <li><small>Email</small><a href="mailto:{CO['email']}">{CO['email']}</a></li>
            <li><small>Call</small><a href="{CO['phone_href']}">{CO['phone']}</a></li>
            <li><small>Office address</small><span>{e(CO['street'])},<br>{e(CO['area'])}, {CO['city']}</span></li>
            <li><small>Business hours</small><span>{CO['hours']}</span></li>
          </ul>
        </div>
        <div class="btn-row reveal" style="--d:1">{btn("quote.html", "Request a Quote")}{btn(CO['phone_href'], "Speak to an Engineer", "outline")}</div>
      </div>
      <div class="form-card reveal" style="--d:1">
        <h3>Send us a message</h3>
        <p>Complete the form and the right specialist will get back to you.</p>
        {contact_form()}
      </div>
    </div>
  </div>
</section>
<section class="section is-cream" id="map" aria-labelledby="map-title" style="padding-top:0;background:linear-gradient(var(--white) 0 0) top/100% 50% no-repeat,var(--cream)">
  <div class="container">
    <h2 class="sr-only" id="map-title">Office location</h2>
    <div class="map reveal"><iframe title="Map showing INDUC Nigeria Limited, {e(CO['address_line'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={MAP_Q.replace(' ', '%20').replace(',', '%2C')}&amp;t=m&amp;z=15&amp;output=embed"></iframe></div>
    <p style="margin-top:14px;font-size:.9rem;color:var(--muted)">{e(CO['address_line'])}, {CO['country']} · <a class="tlink" style="font-size:.8rem" href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q.replace(' ', '+')}" target="_blank" rel="noopener">Open in Google Maps {ICONS['arrow']}</a></p>
  </div>
</section>''')
    out.append(footer())
    return "\n".join(out)


def page_quote():
    p = "quote.html"
    out = [head(p, "Request a Quote | INDUC Nigeria Limited",
                "Request a quotation from INDUC Nigeria Limited for industrial chemicals, filtration and gas systems, compressed air equipment, water treatment or safety training.",
                og_img="compressor_tank", extra_schema=[breadcrumb_schema([("index.html", "Home"), ("quote.html", "Request a Quote")])]), header(p)]
    out.append(page_hero("Request a quote", "Share your requirement and an engineer will prepare a scoped quotation for genuine, authorised products and services.", crumbs=[("index.html", "Home"), (None, "Request a Quote")]))
    steps = [("01", "We review your requirement", "Your request goes straight to our technical team."),
             ("02", "An engineer contacts you", "We confirm specifications, site conditions and timelines."),
             ("03", "You receive a scoped quotation", "Clear pricing for genuine products, installation and support.")]
    st = "".join(f'<li><span>{n}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for n, t, d in steps)
    out.append(f'''<section class="section is-cream" aria-labelledby="quote-title">
  <div class="container">
    <div class="contact-grid is-quote">
      <div class="contact-intro">
        <span class="label reveal">How it works</span>
        <h2 class="h2" id="quote-title" data-split>From requirement to quotation.</h2>
        <ul class="cap-list reveal" style="margin-top:28px">{st}</ul>
        <ul class="info-list reveal" style="--d:1">
          <li><small>Prefer to talk?</small><a href="{CO['phone_href']}">{CO['phone']}</a></li>
          <li><small>Email</small><a href="mailto:{CO['email']}">{CO['email']}</a></li>
          <li><small>Hours</small><span>{CO['hours']}</span></li>
        </ul>
      </div>
      <div class="form-card reveal" style="--d:1">
        <h3>Quotation request</h3>
        <p>The more detail you share, the more accurate our quotation will be.</p>
        {quote_form()}
      </div>
    </div>
  </div>
</section>''')
    out.append(footer())
    return "\n".join(out)


def page_404():
    p = "404.html"
    out = [head(p, "Page not found | INDUC Nigeria Limited", "The page you are looking for could not be found."), header(p)]
    out.append(f'''<section class="nf">
  <div class="container">
    <p class="nf__num" aria-hidden="true">404</p>
    <h1 class="page-hero__title" data-split>This page could not be found.</h1>
    <p class="reveal">The link may be broken or the page may have moved. Use the links below to continue.</p>
    <div class="btn-row reveal">{btn("index.html", "Back to home", "accent")}{btn("services.html", "Our services", "outline-light")}{btn("contact.html", "Contact us", "outline-light")}</div>
  </div>
</section>''')
    out.append(footer())
    # 404 may be served from any path: make asset/page links root-absolute
    s = "\n".join(out)
    for a in ['href="assets/', 'src="assets/', 'data-fallback="assets/']:
        s = s.replace(a, a.replace('"', '"/'))
    for h, _ in NAV + [(x, "") for x in SVC_PAGES]:
        s = s.replace(f'href="{h}', f'href="/{h}')
    return s


# --------------------------------------------------------------------------
# BUILD
# --------------------------------------------------------------------------
def read_env():
    env = dict(os.environ)
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


def main():
    pages = {
        "index.html": page_home(),
        "about.html": page_about(),
        "services.html": page_services(),
        "projects.html": page_projects(),
        "contact.html": page_contact(),
        "quote.html": page_quote(),
        "404.html": page_404(),
    }
    for s in SERVICES:
        pages[s["slug"] + ".html"] = page_service(s)
    for name, content in pages.items():
        (ROOT / name).write_text(content, encoding="utf-8")

    env = read_env()
    key = env.get("WEB3FORMS_ACCESS_KEY", "")
    (ROOT / "assets/js/config.js").write_text(
        "/* Generated by tools/build.py — edit .env (WEB3FORMS_ACCESS_KEY) and rebuild, or edit here directly. */\n"
        "window.INDUC_CONFIG = " + json.dumps({"web3formsKey": key, "email": CO["email"]}) + ";\n", encoding="utf-8")

    urls = [n for n in pages if n != "404.html"]
    prio = {"index.html": "1.0", "services.html": "0.9", "quote.html": "0.8", "contact.html": "0.8", "about.html": "0.7", "projects.html": "0.7"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for n in urls:
        loc = SITE + "/" + ("" if n == "index.html" else n)
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(n, '0.8')}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(pages)} pages. Web3Forms key {'configured' if key else 'NOT configured (forms will show an email fallback)'}.")


if __name__ == "__main__":
    main()

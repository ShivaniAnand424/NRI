"""NRI landing pages (SEO).

Drop this file next to app.py, then in app.py:
    from seo_pages import seo_pages, SEO_PATHS
    app.register_blueprint(seo_pages)
and add SEO_PATHS to the sitemap (see the notes in the chat).

Each page is plain data, so you can edit wording here without touching any
route code. Anything marked CHECK should be confirmed by you before going live.
"""

from flask import Blueprint, abort, render_template

seo_pages = Blueprint("seo_pages", __name__)

PAGES = {
    # ------------------------------------------------------------------ 1
    "nri-property-management-nagpur": {
        "title": "NRI Property Management in Nagpur | NRIPMC",
        "description": (
            "Property management in Nagpur for NRIs: site visits, tenant "
            "coordination, rent follow-up, documents and regular photo reports "
            "from a local team. Talk to NRIPMC."
        ),
        "h1": "NRI Property Management in Nagpur",
        "intro": (
            "Owning a flat, plot or house in Nagpur while living in the USA, UK, "
            "Gulf, Canada or Australia means depending on other people for things "
            "that need someone on the ground. NRIPMC is a Nagpur-based team that "
            "acts as your local representative, so your property is looked after "
            "and you always know what is happening."
        ),
        "sections": [
            {
                "h": "Why NRIs need a local representative in Nagpur",
                "p": [
                    "Most problems with NRI-owned property do not start with a big "
                    "event. They start with small gaps: a flat left locked for "
                    "months, a tenant who stops answering calls, a society "
                    "maintenance bill that goes unpaid, a notice that arrives at "
                    "an old address. Relatives can help for a while, but it is "
                    "hard to ask family to chase tenants, visit sites in "
                    "Nagpur's summer heat or sit in government offices for you.",
                    "A property management company gives you one accountable "
                    "contact in Nagpur and a clear record of what was done and "
                    "when.",
                ],
            },
            {
                "h": "What we handle for your Nagpur property",
                "ul": [
                    "Regular property visits with dated photos and a short written report",
                    "Finding, screening and coordinating tenants for flats, houses and commercial space",
                    "Rent follow-up and reminders, with the money going directly to your own account",
                    "Following up on society maintenance, property tax, water and electricity bills",
                    "Checking that plots are not being encroached on or used for dumping",
                    "Coordinating minor repairs and cleaning through local tradespeople, with your approval first",
                    "Document tracking: sale deed, agreement copies, tax receipts and NOCs kept in one place",
                    "A local point of contact when you cannot travel to India",
                ],
            },
            {
                "h": "Managing property in Nagpur: what is different here",
                "p": [
                    "Nagpur has long, hot summers and a heavy monsoon from June to "
                    "September. Closed flats collect dust and damp, plots grow "
                    "weeds quickly, and water seepage in older buildings often "
                    "shows up only after the first few weeks of rain. Regular "
                    "inspections catch these early, when repairs are small and "
                    "cheap.",
                    "Property tax and civic matters in the city are handled "
                    "through the Nagpur Municipal Corporation, and societies have "
                    "their own rules for tenants, parking and repairs. We "
                    "follow these locally so you do not have to learn them from "
                    "abroad.",
                    "Nagpur is also a growing city, with new layouts and projects "
                    "coming up around the city. If you hold a plot or an "
                    "under-construction flat, a periodic site check tells you "
                    "whether work is on schedule and the boundaries are intact.",
                ],
            },
            {
                "h": "How it works",
                "ol": [
                    "Tell us about the property: type, location, who has the keys, and current status (vacant, rented, or under construction).",
                    "We arrange a first visit and send you photos and a written condition report.",
                    "Together we agree what you want us to handle: visits only, tenant coordination, or full management.",
                    "You receive regular updates on WhatsApp or email, and you approve anything that involves spending money.",
                ],
            },
            {
                "h": "What we will and will not do",
                "p": [
                    "We coordinate and report. We do not take decisions on your "
                    "behalf without your approval, and for legal and tax matters "
                    "we work alongside your own advocate or chartered accountant, "
                    "or can arrange one in Nagpur. Costs for repairs and "
                    "government fees are always shared with you first.",
                ],
            },
        ],
        "faqs": [
            ("Can I manage my Nagpur property from abroad without visiting?",
             "Yes, if you have a reliable person on the ground. We visit the "
             "property, report with photos, coordinate tenants and follow up on "
             "bills so that you can handle everything by phone and email."),
            ("Do you collect rent on my behalf?",
             "Our usual approach is for the tenant to pay rent straight into "
             "your own account, and for us to follow up and confirm receipt. "
             "This keeps the money trail clean for your records."),
            ("Can you manage a plot, not just a flat?",
             "Yes. For plots we do regular site visits, check boundaries and "
             "encroachment, and send dated photos."),
            ("How often will I get updates?",
             "You agree the schedule with us, usually after each visit and "
             "whenever something needs your decision."),
            ("How do I get started?",
             "Call or WhatsApp us, or send an enquiry from this page with the "
             "property location and what you need."),
        ],
        "related": [
            ("Rental management for NRIs", "/nri-rental-management"),
            ("Caretaking, maintenance and inspection", "/property-caretaking-nagpur"),
            ("Legal and documentation support", "/nri-legal-support"),
            ("All our services", "/our-services"),
        ],
    },
    # ------------------------------------------------------------------ 2
    "nri-rental-management": {
        "title": "Rental Management for NRIs in Nagpur | NRIPMC",
        "description": (
            "Rent out your Nagpur property while living abroad: tenant "
            "screening, rent agreements, rent follow-up and move-out checks "
            "handled by NRIPMC."
        ),
        "h1": "Rental Management for NRIs in Nagpur",
        "intro": (
            "A vacant flat earns nothing and slowly deteriorates. A rented flat "
            "with no one watching can cause bigger problems. NRIPMC manages the "
            "whole rental process in Nagpur, from finding a tenant to the day "
            "they move out, so your property earns income without constant "
            "calls from abroad."
        ),
        "sections": [
            {
                "h": "The rental process we coordinate",
                "ol": [
                    "Rent advice: we check the local market for similar flats, houses or shops in the same area and suggest a realistic rent.",
                    "Listing and showings: we show the property to genuine enquiries so you do not have to be present.",
                    "Tenant screening: we collect ID, address proof and employment details, and arrange police verification as required.",
                    "Agreement: a written rental or leave and licence agreement, prepared and registered through an advocate in line with Maharashtra rules.",
                    "Move-in inspection: photos and an inventory of fittings, so the condition at handover is on record.",
                    "Ongoing management: rent reminders, repair requests and periodic visits during the tenancy.",
                    "Move-out: a final inspection, comparison with the move-in record and help settling the security deposit.",
                ],
            },
            {
                "h": "Why tenant screening matters for NRIs",
                "p": [
                    "When you are not in the city, a wrong tenant choice is hard "
                    "to correct. Disputes over unpaid rent or damage can drag on, "
                    "and an owner abroad is at a disadvantage. We take time at the "
                    "start: meeting the tenant, checking documents and speaking "
                    "to references where possible, because prevention is much "
                    "cheaper than resolving a dispute later.",
                ],
            },
            {
                "h": "Rent agreements in Maharashtra",
                "p": [
                    "In Maharashtra, rental and leave and licence agreements "
                    "should be properly stamped and registered, and tenant "
                    "details are usually submitted for police verification. An "
                    "unregistered agreement can be difficult to rely on if a "
                    "disagreement ends up in front of a court. We coordinate "
                    "this with a local advocate and keep copies of everything "
                    "for you.",
                ],
            },
            {
                "h": "Rent and tax: what NRIs should know",
                "p": [
                    "Rental income from property in India is taxable in India "
                    "even if you live abroad. Tenants paying rent to a "
                    "non-resident are generally required to deduct tax at "
                    "source at rates higher than those for residents, and NRIs "
                    "usually need to file an Indian income tax return. How much "
                    "tax applies, and whether a tax treaty helps you, depends on "
                    "your situation, so please speak to a chartered accountant. "
                    "We can introduce one in Nagpur and keep your rent receipts "
                    "and agreement copies ready for them.",
                    "Sending rent income abroad is possible through your NRO "
                    "account, subject to the rules, and your bank or CA can "
                    "guide you on the paperwork.",
                ],
            },
            {
                "h": "Common situations we help with",
                "ul": [
                    "Tenant has stopped paying or is paying late",
                    "Repairs requested by the tenant, such as plumbing, electrical or seepage",
                    "Society notices about noise, parking or subletting",
                    "Agreement renewal and rent increase discussions",
                    "A tenant who is leaving and the property needs to be re-let quickly",
                ],
            },
        ],
        "faqs": [
            ("Can I rent out my Nagpur flat without being in India?",
             "Yes. With a power of attorney or simply with our coordination, the "
             "tenant search, agreement and handover can all be done without "
             "you travelling."),
            ("How is rent decided?",
             "We look at rents for similar properties in the same locality and "
             "give you a realistic range. The final decision is yours."),
            ("Who pays for repairs during the tenancy?",
             "That depends on your agreement. Small repairs are often the "
             "tenant's, larger ones the owner's. We get your approval before "
             "any owner expense."),
            ("Will tax be deducted from my rent?",
             "Tenants paying rent to NRIs are generally required to deduct tax "
             "at source. Please confirm the exact position with a chartered "
             "accountant."),
            ("What happens to the security deposit?",
             "We compare the move-out condition with the move-in record, "
             "so deductions, if any, are based on documented facts."),
        ],
        "related": [
            ("NRI property management in Nagpur", "/nri-property-management-nagpur"),
            ("Legal and documentation support", "/nri-legal-support"),
            ("Tenant coordination", "/services/tenant-coordination"),
            ("Rental coordination", "/services/rental-coordination"),
        ],
    },
    # ------------------------------------------------------------------ 3
    "property-caretaking-nagpur": {
        "title": "Property Caretaking & Inspection in Nagpur | NRIPMC",
        "description": (
            "Regular inspections, maintenance coordination and caretaking for "
            "NRI flats, houses and plots in Nagpur, with photo reports after "
            "every visit."
        ),
        "h1": "Property Caretaking, Maintenance and Inspection in Nagpur",
        "intro": (
            "Empty properties age faster than occupied ones. Locks rust, damp "
            "spreads, pipes leak and plots get overgrown. Regular caretaking "
            "keeps small issues from becoming expensive repairs, and gives you "
            "proof of your property's condition from thousands of kilometres "
            "away."
        ),
        "sections": [
            {
                "h": "What an inspection visit covers",
                "ul": [
                    "Entry, doors, locks and windows, checked for forced access or damage",
                    "Walls and ceilings for damp, seepage, cracks and peeling paint",
                    "Plumbing: taps, flush tanks, leaks and water storage tanks",
                    "Electrical: switches, meter reading, MCB and any tripped or burnt fittings",
                    "Signs of pests, termites, rodents or insects",
                    "Balcony, terrace and parking area, including drainage",
                    "Neighbours or the society office: any complaints, notices or pending dues",
                    "For plots: boundary markers, fencing, encroachment, dumping and vegetation",
                ],
                "p_after": (
                    "Each visit ends with a dated photo set and a short written "
                    "note, so you can see what was found and what, if anything, "
                    "needs action."
                ),
            },
            {
                "h": "Maintenance work we coordinate",
                "p": [
                    "We do not carry out repairs ourselves. We bring in local "
                    "plumbers, electricians, painters, carpenters and cleaners, "
                    "get you a clear quote, and supervise the work once you "
                    "approve it. You get before-and-after photos and the bill "
                    "for your records.",
                    "Typical jobs include deep cleaning before a tenant moves "
                    "in, water tank cleaning, waterproofing touch-ups before the "
                    "monsoon, minor electrical repairs, repainting between "
                    "tenants and lock changes.",
                ],
            },
            {
                "h": "Planning around Nagpur's weather",
                "p": [
                    "Summer from April to June is very hot and dusty, so closed "
                    "flats benefit from a cleaning visit and an airing-out. The "
                    "monsoon from June to September is when seepage, damp and "
                    "leaks appear, especially on top floors and in older "
                    "buildings. A visit just before the rains lets you fix "
                    "waterproofing in time, and one just after shows whether "
                    "anything got through.",
                    "For plots, vegetation grows fast in the monsoon and "
                    "boundaries can become unclear. A post-monsoon site check "
                    "is a good habit.",
                ],
            },
            {
                "h": "How often should a vacant property be inspected?",
                "p": [
                    "As a general guide, a vacant flat is best checked monthly, "
                    "or at least every quarter, and a plot every two to three "
                    "months. Rented properties usually need a visit every six "
                    "months, and at every tenant change. We agree the schedule "
                    "with you based on the property's age, location and risk.",
                ],
            },
            {
                "h": "Bills, dues and records",
                "p": [
                    "Society maintenance, property tax, water and electricity "
                    "dues can build up quietly when you are abroad. We check "
                    "that these are paid or tell you what is outstanding, and "
                    "keep receipts in one place. This helps when you sell, "
                    "rent out or refinance.",
                ],
            },
        ],
        "faqs": [
            ("What is included in an inspection report?",
             "Dated photographs of each area, a short written summary and a "
             "list of any actions we recommend."),
            ("Do you hold keys to my property?",
             "Only if you want us to, and we record when keys are collected "
             "and returned. Many owners leave a spare set with us for "
             "scheduled visits."),
            ("Can you check on a plot I have not seen for years?",
             "Yes. We visit, photograph the boundaries, check for "
             "encroachment and tell you what we find."),
            ("Do you do the repairs yourselves?",
             "We coordinate local tradespeople and supervise the work. You "
             "approve the quote first."),
            ("Can you check a property before I buy?",
             "We can visit and report on its condition, but for title and "
             "legal checks you should use a qualified advocate. See our "
             "legal support page."),
        ],
        "related": [
            ("NRI property management in Nagpur", "/nri-property-management-nagpur"),
            ("Site condition checks", "/services/site-condition-checks"),
            ("Property visits", "/services/property-visits"),
            ("Legal and documentation support", "/nri-legal-support"),
        ],
    },
    # ------------------------------------------------------------------ 4
    "nri-legal-support": {
        "title": "Power of Attorney & Legal Support for NRIs | NRIPMC",
        "description": (
            "Guidance on power of attorney, tenant agreements and property "
            "documents for NRIs in Nagpur and Maharashtra, coordinated with "
            "local advocates."
        ),
        "h1": "Power of Attorney, Tenant and Legal Support for NRIs",
        "intro": (
            "Many NRIs can manage a property from abroad for years, then need "
            "an urgent signature, a registration or a court-ready document. "
            "NRIPMC helps you understand what paperwork is needed and "
            "coordinates it with qualified advocates in Nagpur and "
            "Maharashtra. We are a property management company, not a law "
            "firm, so legal opinions come from the advocate."
        ),
        "sections": [
            {
                "h": "Power of attorney (POA) for property in India",
                "p": [
                    "A power of attorney lets someone you trust act for you in "
                    "specific matters, such as signing a rent agreement, "
                    "paying taxes, dealing with the society or, if you "
                    "specify it, selling the property. For NRIs it is often "
                    "the most practical way to deal with property without "
                    "flying to India.",
                    "A POA can be general, covering many tasks, or special, "
                    "limited to one task or one property. A narrow POA, "
                    "limited to what is needed, carries less risk. Choose the "
                    "holder carefully, because they can bind you legally.",
                ],
            },
            {
                "h": "Signing a POA while you are abroad",
                "ul": [
                    "The POA is drafted by an advocate in India, based on what you want the holder to be able to do.",
                    "You sign it abroad in front of a notary or the Indian embassy or consulate. Requirements differ by country, for example apostille in countries that follow the Hague Convention.",
                    "The signed original is couriered to India.",
                    "In Maharashtra, a POA signed outside India must be stamped within a limited time after it reaches India. Your advocate will confirm the current duty and deadline.",
                    "For property transactions, the POA may also need to be registered with the Sub-Registrar.",
                ],
                "p_after": (
                    "Mistakes in this chain, such as a missed stamping "
                    "deadline or an incorrect attestation, can make a POA "
                    "unusable. We help keep track of each step."
                ),
            },
            {
                "h": "Tenant and rental paperwork",
                "p": [
                    "For rentals we coordinate a written agreement, "
                    "registration with the Sub-Registrar where applicable, "
                    "police verification and a handover inventory. These "
                    "documents matter if a tenant stops paying or refuses to "
                    "leave, because courts rely on what is on paper.",
                ],
            },
            {
                "h": "Documents we help you organise",
                "ul": [
                    "Sale deed, allotment letter and agreement for sale",
                    "Property tax receipts and society share certificate",
                    "Layout approvals, NOCs and occupation certificate, where relevant",
                    "Electricity and water connection records",
                    "Current and past tenancy agreements",
                    "Copies of POAs and where the originals are kept",
                ],
            },
            {
                "h": "Buying, selling and inheritance",
                "p": [
                    "Under FEMA, NRIs can generally buy residential and "
                    "commercial property in India, but not agricultural land, "
                    "plantation property or a farmhouse without special "
                    "permission. Please check this before buying land "
                    "outside city limits.",
                    "If you inherit property in Maharashtra, the paperwork can "
                    "include succession documents, mutation of records and "
                    "NOCs from co-owners or the society. These matters differ "
                    "case by case, so we help collect documents and connect "
                    "you with an advocate who can advise you properly.",
                ],
            },
            {
                "h": "How we work with advocates",
                "p": [
                    "We never replace your lawyer. We gather documents, "
                    "arrange appointments, courier originals, attend "
                    "registrations when you cannot, and keep you updated. The "
                    "advocate's fees and government charges are separate and "
                    "are always shared with you in advance.",
                ],
            },
        ],
        "faqs": [
            ("Can I give someone a POA for my property in Nagpur?",
             "Yes, to a person you trust, for the specific tasks you list. Get "
             "it drafted by an advocate."),
            ("Do I need to travel to India to sign a sale deed?",
             "Not always. With a properly executed and, where needed, "
             "registered POA, your representative can sign. Some buyers or "
             "advocates may prefer you to be present, so check early."),
            ("Can a POA be cancelled?",
             "Generally yes, by a written revocation, unless it is legally "
             "irrevocable. Ask your advocate to handle it, and inform the "
             "people who have a copy."),
            ("Are you a law firm?",
             "No. We coordinate documents and processes, and use qualified "
             "advocates for legal advice and drafting."),
            ("Can you help if a tenant refuses to vacate?",
             "We can document the situation, gather the agreement and payment "
             "records and put you in touch with an advocate for the next "
             "step."),
        ],
        "related": [
            ("Rental management for NRIs", "/nri-rental-management"),
            ("Documentation guidance", "/services/documentation-guidance"),
            ("NRI property management in Nagpur", "/nri-property-management-nagpur"),
            ("Contact us", "/#enquiry"),
        ],
    },
    # ------------------------------------------------------------------ 5
    # CHECK: publish this page only if you can really serve Alibaug (directly or
    # through a local partner). Edit the wording if you work through a partner.
    "nri-property-management-alibaug": {
        "title": "NRI Property Management in Alibaug | NRIPMC",
        "description": (
            "Caretaking, inspection and tenant coordination for NRI-owned "
            "flats, villas and plots in Alibaug, Raigad. Photo reports and "
            "local support from NRIPMC."
        ),
        "h1": "NRI Property Management in Alibaug",
        "intro": (
            "Alibaug is a popular choice for weekend homes, villas and plots "
            "among families in Mumbai and abroad. It is also a coastal area "
            "where an unattended property can suffer quickly. NRIPMC "
            "coordinates caretaking, inspections and tenant matters for "
            "Alibaug properties, so you stay informed without making the trip."
        ),
        "sections": [
            {
                "h": "Why Alibaug properties need regular attention",
                "p": [
                    "Alibaug is in Raigad district, across the water from "
                    "Mumbai. Access has improved with the ferry services and "
                    "the sea link, but most owners still visit only a few times "
                    "a year. For NRIs, the gaps between visits can be much "
                    "longer.",
                    "The coastal climate is hard on buildings. Heavy monsoon "
                    "rainfall, constant humidity and salty air lead to damp, "
                    "mould, rusting of grills, fittings and gates, and "
                    "damage to wood and electrical items. Gardens and "
                    "plots become overgrown within weeks.",
                ],
            },
            {
                "h": "What we coordinate in Alibaug",
                "ul": [
                    "Scheduled inspections with photo reports, especially before and after the monsoon",
                    "Garden, lawn and plot upkeep through local workers",
                    "Cleaning, airing and pest control before your family arrives",
                    "Repairs and maintenance, with quotes approved by you",
                    "Tenant or holiday guest coordination, where permitted",
                    "Follow-up on gram panchayat or local body dues, electricity and water bills",
                    "Checking boundaries and encroachment on plots",
                    "Document organisation for 7/12 extracts, sale deeds and approvals",
                ],
            },
            {
                "h": "Holiday homes and rentals",
                "p": [
                    "Many owners rent out a villa or flat in Alibaug when they "
                    "are not using it. This can help cover maintenance, but "
                    "rules vary between societies, gated communities and "
                    "local bodies, so please check what is allowed before "
                    "starting. We help set clear house rules, collect guest or "
                    "tenant details, and inspect the property after each "
                    "stay.",
                ],
            },
            {
                "h": "A note on buying land in Alibaug",
                "p": [
                    "Land use matters a great deal in this region. Plots can "
                    "be agricultural, non-agricultural or in coastal "
                    "regulation zones, and each has different rules. Under "
                    "FEMA, NRIs generally cannot buy agricultural land or "
                    "farmhouses without special permission. Before you pay any "
                    "money, have an advocate verify the title and the land-use "
                    "status. We can gather documents and visit the site, but "
                    "legal verification must come from a qualified advocate.",
                ],
            },
            {
                "h": "Working across Nagpur and Alibaug",
                "p": [
                    "If you own property in both Nagpur and Alibaug, or in "
                    "Maharashtra more broadly, you can manage everything "
                    "through one point of contact, one reporting format and one "
                    "set of records.",
                ],
            },
        ],
        "faqs": [
            ("Can you look after a villa in Alibaug while I am abroad?",
             "Yes. We arrange inspections, upkeep and repairs, and send you "
             "photos and written reports."),
            ("How often should a vacant Alibaug property be checked?",
             "Because of the climate, monthly checks are sensible, with "
             "extra visits before and after the monsoon."),
            ("Can NRIs buy a farmhouse in Alibaug?",
             "Generally not without special permission, as agricultural land "
             "and farmhouses are restricted for NRIs under FEMA. Take advice "
             "from an advocate before buying."),
            ("Can you manage a plot in Alibaug?",
             "Yes. We visit, photograph boundaries and tell you about "
             "encroachment or overgrowth."),
            ("Do you also cover Nagpur?",
             "Yes, Nagpur is our home base. See our Nagpur page for details."),
        ],
        "related": [
            ("NRI property management in Nagpur", "/nri-property-management-nagpur"),
            ("Caretaking and inspection", "/property-caretaking-nagpur"),
            ("Legal and documentation support", "/nri-legal-support"),
            ("All our services", "/our-services"),
        ],
    },
}

# Used by the sitemap in app.py
SEO_PATHS = [f"/{slug}" for slug in PAGES]


def _make_view(slug):
    def view():
        page = PAGES[slug]
        return render_template(
            "seo_page.html",
            page=page,
            page_title=page["title"],
            meta_description=page["description"],
        )

    view.__name__ = f"seo_{slug.replace('-', '_')}"
    return view


for _slug in PAGES:
    seo_pages.add_url_rule(f"/{_slug}", view_func=_make_view(_slug))
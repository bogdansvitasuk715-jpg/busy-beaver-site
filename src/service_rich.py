# Extra content for the main service pages, so every service page has the same full layout as TV Mounting:
# job types, why choose us, what's included, how it goes, FAQ and helpful reading.
# Only facts already stated elsewhere on the site. types: (icon, title, text, linked page slug or None).

PRICE_CARD = ("i-tag", "Clear pricing", "You get the full price before any work begins.")
HOME_CARD = ("i-home", "Respect for your home", "We protect floors and furniture and clean up before we leave.")

STEPS = [
    ("Send photos and details", "A short description and a few photos are enough to start."),
    ("Get a clear price", "We review it and send you the full price before any work begins."),
    ("We do the work", "We arrive with what the job needs and work carefully in your home."),
    ("We clean up", "Debris and packaging go with us, and we check the result with you."),
]


PRICE_FAQ = ("How do I get a price?", "Send a few photos and a short description. We reply with a clear price, usually within 1 business day.")
LIST_FAQ = ("Can you do other jobs in the same visit?", "Yes. Send the whole list and we'll plan one visit around it.")


def steps(third=None):
    out = list(STEPS)
    if third:
        out[2] = third
    return out


RICH = {
    "general-repairs": {
        "more_faq": [("What if a job needs a specialist?", "If a job needs a licensed specialist, we tell you upfront so you can call the right pro."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Home repairs, big list or small.",
        "types_sub": "One visit for the jobs that keep getting put off.",
        "types": [
            ("s-wrench", "Honey-do lists", "The small jobs that have piled up, worked through in one visit.", "honey-do-list"),
            ("s-door", "Cabinets and drawers", "Sagging cabinet doors, loose hinges and broken drawer slides fixed.", "cabinet-repair"),
            ("i-shelf", "Shelves and mirrors", "Shelves, mirrors and curtain rods hung level on the right hardware.", "shelf-installation"),
            ("s-drop", "Faucets and toilets", "Running toilets and drippy faucets fixed, like-for-like swaps installed.", "faucet-toilet-repair"),
            ("i-home", "Caulking and weatherproofing", "Tubs, sinks, windows and doors resealed against water and drafts.", "caulking-weatherproofing"),
            ("i-building", "Move, sale and rental repairs", "The fix list before a move, a listing or the next tenant.", "move-in-move-out-repairs"),
        ],
        "why": [
            ("i-clipboard", "One visit for the list", "Send the whole list with photos. We plan one visit around it."),
            PRICE_CARD,
            ("i-check-circle", "Fixed properly", "Repaired to last, so you can cross it off for good."),
            HOME_CARD,
            ("i-chat", "Clear communication", "We reply within 1 business day and keep you posted."),
            ("i-shield", "Honest about scope", "If a job needs a licensed specialist, we tell you upfront."),
        ],
        "process": steps(),
        "related_posts": ["handyman-list-one-visit", "handyman-or-contractor"],
    },
    "drywall-repair": {
        "more_faq": [("What photos help you price a patch?", "A close-up of the damage and one from a few feet back, so we can see the texture."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Drywall repair for every wall.",
        "types_sub": "From a doorknob dent to a water-stained ceiling.",
        "types": [
            ("s-drywall", "Holes and dents", "Doorknob dents and anchor holes patched smooth and ready for paint.", None),
            ("i-level", "Cracks and nail pops", "Cracks over doors and popped nails taped, mudded and sanded flat.", None),
            ("s-drop", "Water-damaged ceilings", "Stained or sagging ceiling drywall replaced once the leak is fixed.", "ceiling-water-damage-repair"),
            ("i-cycle", "Drywall replacement", "Damaged or water-soaked sections cut out and replaced.", "drywall-replacement"),
            ("i-check-circle", "Taping and finishing", "Joints taped, coated and sanded, with texture matched.", "drywall-taping-finishing"),
            ("i-building", "New drywall", "Sheetrock hung and finished in basements, garages and remodels.", "drywall-installation"),
        ],
        "why": [
            ("i-check-circle", "A patch you can't see", "Edges feathered wide so the repair doesn't show as a bump."),
            ("i-level", "Texture matched", "Orange peel or knockdown matched before paint."),
            ("s-paint", "Paint on request", "We use your leftover paint, match the color or repaint the wall."),
            PRICE_CARD,
            HOME_CARD,
            ("i-clipboard", "Pairs with other jobs", "Patching, painting and small repairs in one trip."),
        ],
        "process": steps(("We patch and finish", "Each coat dries before the next, then we sand and match the texture.")),
        "related_posts": ["drywall-repair-diy-or-hire", "quote-from-photos"],
    },
    "painting": {
        "more_faq": [("Can you paint after a drywall repair?", "Yes. Patching and painting pair well, and we can handle both in one trip."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Painting for every room.",
        "types_sub": "From one accent wall to the trim nobody's touched in years.",
        "types": [
            ("s-paint", "Rooms and accent walls", "Bedrooms, living rooms and hallways with clean cut-in lines.", None),
            ("i-home", "Ceilings", "Ceilings painted with the room covered below.", None),
            ("i-level", "Trim and baseboards", "Baseboards, casing and crown molding painted sharp and straight.", None),
            ("s-door", "Doors", "Interior doors and front doors refreshed.", None),
            ("i-shelf", "Cabinets and vanities", "Cabinet and vanity refreshes for kitchens and baths.", None),
            ("i-tag", "Touch-ups", "Touch-ups after repairs, before a sale or between tenants.", None),
        ],
        "why": [
            ("i-check-circle", "Careful prep", "Holes filled, rough spots sanded and tape where it helps."),
            ("s-paint", "Two coats, cut in by hand", "Clean, straight lines along ceilings and trim."),
            ("i-home", "Furniture protected", "We move and cover furniture in the work area."),
            PRICE_CARD,
            ("i-chat", "Help with color", "Bring your paint, or we pick it up and match what's on the wall."),
            ("i-clipboard", "Pairs with repairs", "Drywall patches and small fixes done in the same trip."),
        ],
        "process": steps(("We prep and paint", "Furniture covered, surfaces prepped, then two careful coats.")),
        "related_posts": ["drywall-repair-diy-or-hire", "handyman-list-one-visit"],
    },
    "furniture-assembly": {
        "more_faq": [("Do you anchor furniture to the wall?", "Yes. Tall dressers and bookshelves get anchored so they can't tip, which matters most in homes with kids."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Furniture assembly for every room.",
        "types_sub": "Flat-pack, office, gym and outdoor pieces built right.",
        "types": [
            ("s-box", "Beds and bedroom sets", "Beds, bunk beds, cribs, dressers and nightstands.", None),
            ("i-shelf", "IKEA furniture", "PAX wardrobes, dressers, bookcases and BESTÅ units.", "ikea-furniture-assembly"),
            ("i-building", "Office furniture", "Desks, standing desks, filing cabinets and chairs.", "office-furniture-assembly"),
            ("i-cycle", "Exercise equipment", "Treadmills, bikes, rowers and home gyms.", "exercise-equipment-assembly"),
            ("s-leaf", "Outdoor furniture", "Patio sets, grills, umbrellas and soft-top gazebos.", "outdoor-furniture-assembly"),
            ("i-home", "Pergolas", "Wood and aluminum pergola kits assembled square.", "pergola-assembly"),
        ],
        "why": [
            ("i-check-circle", "Built right", "Assembled step by step, with doors and drawers lined up."),
            ("i-shield", "Anchored for safety", "Tall dressers and bookshelves anchored so they can't tip."),
            ("i-clipboard", "Parts checked first", "If something is missing, we tell you right away."),
            ("i-home", "Set where you want it", "Each piece placed in the room you choose."),
            ("s-truck", "Packaging taken away", "Boxes broken down and taken out when we leave."),
            PRICE_CARD,
        ],
        "process": steps(("We build and place it", "Parts checked, pieces built, then set and anchored where you want them.")),
        "related_posts": ["anchor-tall-furniture", "quote-from-photos"],
    },
    "doors-and-locks": {
        "more_faq": [("Can you replace all my exterior locks?", "Yes. If you're moving into a new place, we can swap every exterior lock in one visit."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Door and lock work for every entry.",
        "types_sub": "Interior doors, exterior doors, locks and garage doors.",
        "types": [
            ("s-door", "Sticking doors", "Doors that rub, sag or stick adjusted and shimmed.", None),
            ("i-check", "Latches and hinges", "Latches that won't catch, loose hinges, stops and closers.", None),
            ("i-shield", "Deadbolts and handles", "New knobs, levers and deadbolts installed.", None),
            ("i-home", "Smart locks", "Keypad and smart locks mounted and set up with the app.", "smart-home-installation"),
            ("i-cycle", "Weatherstripping", "Weatherstripping, sweeps and thresholds that stop drafts.", None),
            ("s-garage", "Garage doors", "Openers, safety sensors, seals, hinges and rollers.", "garage-door-repair"),
        ],
        "why": [
            ("i-check-circle", "Simple fixes first", "We adjust and repair before suggesting a new door."),
            ("i-shield", "The lock you choose", "From a basic deadbolt to a keypad or smart lock."),
            ("i-clipboard", "Whole-house swaps", "Moving in? Every exterior lock in one visit."),
            PRICE_CARD,
            HOME_CARD,
            ("i-chat", "Honest about scope", "Rekeying is a locksmith job, and we'll say so."),
        ],
        "process": steps(),
        "related_posts": ["sticking-door-fixes", "quote-from-photos"],
    },
    "gutter-cleaning": {
        "more_faq": [("How often should gutters be cleaned?", "Most Central Kentucky homes do well with a cleaning in late fall and another in spring."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Gutter care, top to bottom.",
        "types_sub": "Cleared, flushed and checked so rainwater drains away.",
        "types": [
            ("s-gutter", "Gutter cleaning", "Leaves, seeds and debris removed by hand.", None),
            ("s-drop", "Downspout flushing", "Downspouts flushed and checked for clogs.", None),
            ("i-check", "Hangers and spikes", "Loose gutter spikes and hangers tightened.", None),
            ("i-cycle", "Splash blocks and extensions", "Water directed away from your foundation.", None),
            ("s-truck", "Debris hauled away", "Everything bagged and taken with us.", None),
            ("i-camera", "Photos of problem spots", "Photos of anything that looks loose or damaged.", None),
        ],
        "why": [
            ("i-shield", "Protects your home", "Clear gutters keep water off the siding and away from the foundation."),
            ("i-clock", "Seasonal timing", "Most homes do well with a late-fall and a spring cleaning."),
            ("i-camera", "You see what we see", "We photograph anything loose or damaged."),
            PRICE_CARD,
            ("i-home", "Clean finish", "Debris bagged and taken away, not left in your flower beds."),
            ("i-chat", "Honest about repairs", "Small fixes we handle. A full replacement goes to a gutter installer."),
        ],
        "process": steps(("We clean and check", "Gutters cleared by hand, downspouts flushed, loose parts tightened.")),
        "related_posts": ["fall-home-checklist", "spring-storm-prep"],
    },
    "lights-and-fixtures": {
        "more_faq": [("Can you add a new outlet or circuit?", "New circuits and outlets are work for a licensed electrician. We'll tell you if your job needs one."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Lights and fixtures, swapped right.",
        "types_sub": "Like-for-like replacements on your existing wiring and plumbing.",
        "types": [
            ("s-bulb", "Light fixtures", "Dated lights and pendants replaced at the same box.", None),
            ("i-cycle", "Ceiling fans", "Fans hung on a fan-rated box, balanced and tested.", "ceiling-fan-installation"),
            ("i-home", "Vanity lights", "Bathroom vanity lights swapped and hung level.", None),
            ("s-drop", "Faucets and showerheads", "Dripping faucets and worn showerheads replaced.", "faucet-toilet-repair"),
            ("i-shield", "Smoke and CO detectors", "Detectors replaced and tested.", None),
            ("i-cable", "Smart home devices", "Doorbells, thermostats and smart switches on existing wiring.", "smart-home-installation"),
        ],
        "why": [
            ("i-check-circle", "Tested before we leave", "Every fixture checked so it works and looks right."),
            ("i-level", "Fan boxes checked", "We confirm a fan-rated box before hanging a fan."),
            ("i-shield", "Honest about wiring", "New circuits and outlets go to a licensed electrician."),
            PRICE_CARD,
            ("i-chat", "Your fixture or ours", "Pick your own, or we pick it up before the visit."),
            HOME_CARD,
        ],
        "process": steps(("We swap and test", "Old fixture out, new one in at the same box, then tested.")),
        "related_posts": ["light-fixture-or-electrician", "handyman-or-contractor"],
    },
    "junk-removal": {
        "more_faq": [("What helps you price a haul?", "Photos of what's going and of the path out. Stairs and tight spots matter."), PRICE_FAQ, LIST_FAQ],
        "types_title": "Junk removal, room by room.",
        "types_sub": "Loaded up and hauled away so you get your space back.",
        "types": [
            ("i-home", "Old furniture", "Couches, chairs, tables and mattresses.", None),
            ("s-garage", "Cleanouts", "Garages, basements and attics cleared.", None),
            ("s-drywall", "Project debris", "Leftover drywall, trim and project scraps.", None),
            ("s-box", "Moving leftovers", "Boxes and packaging after a move.", None),
            ("s-leaf", "Yard debris", "Debris from small yard projects.", None),
            ("s-wrench", "Add-on hauling", "Old pieces hauled away while we're there for another job.", None),
        ],
        "why": [
            ("s-truck", "We do the lifting", "We load it up and haul it away."),
            ("i-camera", "Priced from photos", "Photos of the items and the path out are enough."),
            ("i-clipboard", "Pairs with other jobs", "Add hauling to a TV install or assembly visit."),
            PRICE_CARD,
            ("i-home", "Careful in your home", "We plan around stairs and tight spots."),
            ("i-chat", "Honest about limits", "Paint, chemicals and tires need special disposal. We'll tell you."),
        ],
        "process": steps(("We load and haul", "We carry everything out and take it away.")),
        "related_posts": ["rental-turnover-checklist", "quote-from-photos"],
    },
}

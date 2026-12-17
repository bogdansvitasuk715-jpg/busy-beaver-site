"""Detail pages behind the cards on the Property Managers page.

Same layout as the TV sub-pages: summary, own sections, questions, closing call to action.
Keep claims plain: no guaranteed response times, licences or numbers the owner hasn't confirmed.
"""

PM_SERVICES = [
    {
        "slug": "rental-turnovers", "icon": "s-door",
        "name": "Rental Turnovers",
        "card": "Make-ready repairs between tenants so units list sooner.",
        "title": "Rental Turnover Repairs in Lexington, KY",
        "lede": "Make-ready repairs between tenants: walls patched, doors adjusted, hardware replaced and the small fixes done, so the unit is ready to show.",
        "summary": "The days between one tenant moving out and the next moving in cost you rent. We work through the make-ready list in as few visits as possible, so the unit can be photographed, shown and leased without a trail of small problems.",
        "sections": [
            {"title": "What a turnover usually covers", "intro": "Every unit is different, but most make-ready lists look something like this.", "list": [
                "Nail holes, anchor holes and dents patched and touched up",
                "Doors that rub or won't latch adjusted, and stops replaced",
                "Locks and handles changed for the new tenant",
                "Loose towel bars, blinds, shelves and cabinet hardware fixed",
                "Light fixtures and bulbs replaced like for like",
                "Caulk refreshed around tubs, sinks and counters",
            ]},
            {"title": "Send the list the way you have it", "paras": [
                "A move-out inspection sheet, a few photos, a text with ten bullet points: whatever you already use works. We read through it, ask about anything unclear and send you one price for the whole list before we start.",
                "If we find something on the day that is not on the list, we check with you before doing it, so the bill never surprises you.",
            ]},
            {"title": "Access and tenants", "paras": [
                "Tell us how we get in: a lockbox code, keys from your office or a time when someone will be there. If the old tenant is still moving out or the new one is moving in, we work around them.",
            ]},
        ],
        "faq": [
            ("Can you handle the whole make-ready list?", "Most of it, yes: patching, touch-ups, doors, locks, hardware and small fixes. Work that needs a licensed electrician or plumber, or a full repaint of every room, we will tell you about up front."),
            ("Do you paint whole units?", "We do patching and touch-ups as part of a turnover and can paint individual rooms. Tell us what the unit needs and we will price it."),
            ("How do I get a price?", "Send the list and a few photos through the work order form, or call or text. You get one price for the list before any work starts."),
            ("Can you work on several units?", "Yes. Send the addresses and the list for each one and we will plan the visits together."),
        ],
        "cta_band": ("Have a unit between tenants?", "Send us the make-ready list and a few photos, and we will send you a price before any work begins."),
    },
    {
        "slug": "maintenance-work-orders", "icon": "i-clipboard",
        "name": "Maintenance Work Orders",
        "card": "Send the list the way you already write it. We work through it.",
        "title": "Maintenance Work Orders for Rental Properties in Lexington, KY",
        "lede": "Tenant requests and small repairs handled from one work order: you send it, we price it, fix it and let you know when it's done.",
        "summary": "Tenant requests come in one at a time and pile up. Send them to us as work orders and we take care of the repair, the scheduling with the tenant and the update back to you, so your office spends less time chasing small jobs.",
        "sections": [
            {"title": "How a work order goes", "list": [
                "You send the address, what needs fixing, photos if you have them and how we get in",
                "We send a price before any work starts",
                "Once you approve, we schedule a time that works for you and the tenant",
                "We do the repair and let you know when it is done",
            ]},
            {"title": "The kind of requests we take", "paras": [
                "Doors that stick, cabinets that won't close, loose railings, broken blinds, holes in walls, light fixtures that need replacing, hardware that has worn out. If you are not sure whether something is for us, send it anyway. If it is not, we will say so and you can pass it on.",
            ]},
            {"title": "Nothing extra without your OK", "paras": [
                "If we open something up and find more than the work order describes, we stop and check with you first. You stay in control of what gets done and what it costs.",
            ]},
        ],
        "faq": [
            ("Can tenants contact you directly?", "That is up to you. Many managers prefer to send the work order themselves and let us arrange the time with the tenant."),
            ("Can I send several work orders at once?", "Yes. Send them together and we will group them by address where we can."),
            ("Do you handle plumbing and electrical requests?", "Small, like-for-like jobs such as replacing a light fixture, yes. New wiring, new circuits and plumbing beyond simple fixtures go to a licensed electrician or plumber, and we will tell you which is which."),
            ("How do I send a work order?", "Use the work order form on this site, or call or text. Include the address, the problem, a photo if you have one and how we get in."),
        ],
        "cta_band": ("Got a work order waiting?", "Send it over with a photo and the address, and we will send you a price before any work begins."),
    },
    {
        "slug": "drywall-repairs-painting", "icon": "s-drywall",
        "name": "Drywall Repairs & Painting",
        "card": "Patches, holes and touch-ups, finished and painted to match.",
        "title": "Drywall Repair & Painting for Rentals in Lexington, KY",
        "lede": "Holes, dents, anchor holes and scuffed walls repaired and painted to match, so the unit looks cared for in listing photos and at the walk-through.",
        "summary": "Walls take the most wear in a rental. Doorknob holes, anchor holes from TVs and shelves, dents from furniture and patches of old touch-up that don't match. We repair them so they disappear once painted, and paint to match your standard colour.",
        "sections": [
            {"title": "What we repair", "list": [
                "Nail and anchor holes from pictures, shelves and TV mounts",
                "Doorknob holes and dents from furniture",
                "Cracks over doors and windows",
                "Water spots and small ceiling patches once the leak is fixed",
                "Scuffed and marked walls that need a fresh coat",
            ]},
            {"title": "Painting to match", "paras": [
                "Most property managers use one or two standard colours across their units. Tell us the colour, or leave the paint on site, and we touch up or repaint walls so patches blend in instead of showing as lighter squares.",
                "If the walls have been touched up so many times that nothing matches, painting the whole wall corner to corner usually looks better than another patch, and we will tell you when that is the case.",
            ]},
        ],
        "faq": [
            ("Can you match the existing paint?", "Best results come from the actual paint or the colour name and sheen. Leave it on site or tell us and we will use it."),
            ("Do you paint whole units?", "We can paint rooms or whole small units. Send the details and we will price it."),
            ("How long before paint is dry enough to show?", "Usually the same day for touch-ups. Full rooms are best left overnight before furniture goes back."),
            ("Can you fix water-damaged drywall?", "Yes, once the source of the leak has been fixed. We cut out and replace the damaged section and finish it ready for paint."),
        ],
        "cta_band": ("Walls need work before the next tenant?", "Send a few photos of the damage and your paint colour, and we will send you a price before any work begins."),
    },
    {
        "slug": "door-hardware-repairs", "icon": "s-door",
        "name": "Door & Hardware Repairs",
        "card": "Sticking doors, new locks for new tenants, hinges and handles.",
        "title": "Door, Lock & Hardware Repairs for Rentals in Lexington, KY",
        "lede": "Doors that stick or won't latch, locks changed for new tenants, and worn hinges, handles and stops replaced.",
        "summary": "Doors and hardware get used every day and wear out fast in a rental. A door that won't latch or a lock that sticks is a common tenant complaint and an easy fix. We adjust, repair and replace so everything opens, closes and locks properly.",
        "sections": [
            {"title": "Common jobs", "list": [
                "Doors that rub, stick or swing shut on their own adjusted",
                "Strike plates moved so doors latch properly",
                "Locks and deadbolts replaced between tenants",
                "Handles, hinges and door stops replaced",
                "Closet and bifold doors put back on their tracks",
                "Cabinet doors and drawer slides fixed",
            ]},
            {"title": "Changing locks between tenants", "paras": [
                "Changing the locks after a move-out is one of the simplest ways to protect your next tenant. We can replace the lock or deadbolt with the hardware you use across your properties, so your keys and parts stay consistent.",
            ]},
        ],
        "faq": [
            ("Do you supply the locks?", "We can bring standard hardware, or install the brand you use across your properties. Tell us when you send the work order."),
            ("Can you rekey a lock?", "We replace locks and deadbolts. If you prefer rekeying the existing cylinders, a locksmith is the right call."),
            ("Can you fix a door that's warped?", "Often we can get it closing properly by adjusting the hinges or strike. If the door itself is too far gone, we will tell you and price a replacement."),
            ("Do you work on exterior doors?", "Yes, including adjusting, weatherstripping and replacing hardware."),
        ],
        "cta_band": ("Doors or locks need attention?", "Send the address and what needs fixing, and we will send you a price before any work begins."),
    },
    {
        "slug": "furniture-fixture-installation", "icon": "s-box",
        "name": "Furniture & Fixture Installation",
        "card": "Light fixtures, bath hardware, shelving and furniture assembly.",
        "title": "Fixture Installation & Furniture Assembly for Rentals in Lexington, KY",
        "lede": "Light fixtures, bath hardware, shelving, blinds and furniture for furnished units, installed level and secure.",
        "summary": "Upgrading a unit or furnishing a short-term rental means a lot of small installs. We put up light fixtures, towel bars, mirrors, shelving and blinds, and assemble furniture, so the unit is finished and ready for photos.",
        "sections": [
            {"title": "What we install", "list": [
                "Light fixtures and ceiling fans replaced like for like",
                "Towel bars, toilet paper holders, mirrors and medicine cabinets",
                "Blinds, curtain rods and shelving",
                "TV mounts in furnished units",
                "Beds, dressers, desks and tables assembled",
                "Tall furniture anchored to the wall",
            ]},
            {"title": "Furnished and short-term rentals", "paras": [
                "If you are setting up a furnished unit, send us the list of pieces and where they go. We assemble, place and anchor them, take the packaging away and leave the unit ready to photograph.",
            ]},
        ],
        "faq": [
            ("Do you install new light fixtures?", "We replace existing fixtures like for like. New wiring or a fixture where there wasn't one before is a job for a licensed electrician."),
            ("Can you assemble furniture for several units?", "Yes. Send the list for each unit and we will plan it in as few visits as possible."),
            ("Do you take the boxes away?", "Yes, we take the packaging with us."),
            ("Can you mount TVs in rentals?", "Yes. See our TV Mounting page for what we check before mounting."),
        ],
        "cta_band": ("Setting up a unit?", "Send us the list of fixtures and furniture, and we will send you a price before any work begins."),
    },
    {
        "slug": "commercial-property-maintenance", "icon": "s-wrench",
        "name": "Commercial Property Maintenance",
        "card": "Small repairs and upkeep for offices and commercial spaces.",
        "title": "Commercial Property Maintenance in Lexington, KY",
        "lede": "Small repairs and upkeep for offices, shops and commercial spaces, scheduled around your business hours.",
        "summary": "Commercial spaces need the same small fixes as homes, done with less disruption. Doors, hardware, wall repairs, shelving, screens and fixtures. We plan the work with you and schedule it so it gets in the way of your business as little as possible.",
        "sections": [
            {"title": "What we do in commercial spaces", "list": [
                "Door, closer and hardware adjustments",
                "Wall repairs and touch-up painting",
                "Shelving, whiteboards and signage mounted",
                "TVs and screens in offices, lobbies and waiting areas",
                "Ceiling tiles and light fixtures replaced like for like",
                "Furniture assembly for new or reconfigured offices",
            ]},
            {"title": "Working around your hours", "paras": [
                "Tell us your hours and when the space is quietest. We will plan the visit to keep noise and disruption low, and let you know when the work is finished.",
            ]},
        ],
        "faq": [
            ("Can you work before or after business hours?", "Tell us your hours when you send the request and we will find a time that keeps disruption low."),
            ("Do you work with metal studs and block walls?", "Yes. Most commercial walls are metal stud or block, and we use hardware rated for each."),
            ("Can you handle a list across several locations?", "Yes. Send the addresses and the list for each and we will plan the visits."),
            ("Who do I contact on site?", "Give us a contact person when you book, and we will check in with them when we arrive and when we finish."),
        ],
        "cta_band": ("Need repairs at your business?", "Send the address, the list and your hours, and we will send you a price before any work begins."),
    },
    {
        "slug": "punch-list-repairs", "icon": "i-check",
        "name": "Punch List Repairs",
        "card": "The small items left before move-in, inspection or sale.",
        "title": "Punch List Repairs in Lexington, KY",
        "lede": "The small items left before a move-in, an inspection or a sale, worked through in one visit wherever possible.",
        "summary": "A punch list is the short list of things that stand between a property and being done: a door that doesn't latch, a missing outlet cover, a wall that needs a touch-up. We work through the whole list, so you can close it out instead of chasing several trades.",
        "sections": [
            {"title": "When a punch list comes up", "list": [
                "Before a new tenant moves in",
                "After an inspection report lists small repairs",
                "Before a property goes on the market or closes",
                "At the end of a renovation, for the small items left over",
            ]},
            {"title": "Typical items", "paras": [
                "Doors and cabinet doors adjusted, missing hardware and covers replaced, caulk refreshed, holes patched and touched up, loose railings and shelves secured, blinds and fixtures fixed. If an item needs a licensed trade, we tell you so you can line it up.",
            ]},
        ],
        "faq": [
            ("Can you work from an inspection report?", "Yes. Send us the report or the pages with the repairs, and we will tell you which items we can take care of."),
            ("How quickly can you finish a list?", "It depends on the length of the list and our schedule. Tell us your deadline when you send it and we will tell you honestly if we can meet it."),
            ("Do you do the items that need an electrician or plumber?", "Simple like-for-like items, yes. Anything that needs a licensed trade, we will flag so you can book it."),
            ("Can you send me a price for the whole list?", "Yes. You get one price for the list before any work starts."),
        ],
        "cta_band": ("Have a punch list to close out?", "Send us the list or the inspection report, and we will send you a price before any work begins."),
    },
    {
        "slug": "preventive-maintenance", "icon": "i-cycle",
        "name": "Preventive Maintenance",
        "card": "Routine checks and fixes before small problems get bigger.",
        "title": "Preventive Maintenance for Rental Properties in Lexington, KY",
        "lede": "Routine checks and small fixes on a schedule you set, so small problems are caught before they turn into tenant calls and bigger repairs.",
        "summary": "Most expensive repairs start small: a gutter that overflows, caulk that has cracked, a door that has started to drag. Regular visits catch these early. You choose how often and what we check, and we fix what we can on the spot.",
        "sections": [
            {"title": "What a visit can include", "intro": "You decide the list. These are common choices.", "list": [
                "Gutters cleared and downspouts checked",
                "Caulk around tubs, sinks and windows checked and refreshed",
                "Doors, locks and hardware checked and adjusted",
                "Smoke detector batteries replaced",
                "HVAC filters changed, using the filters you provide",
                "Loose railings, steps and fixtures secured",
            ]},
            {"title": "A schedule that suits you", "paras": [
                "Some managers want a visit every season, others once or twice a year, often around move-outs or before winter. Tell us what you have in mind and we will plan it with you.",
                "After each visit you hear what we did and anything we noticed that needs attention, so you can decide what to do next.",
            ]},
        ],
        "faq": [
            ("How often should a rental get preventive maintenance?", "Many owners choose once or twice a year, with gutters in the fall. It depends on the property; we can suggest a schedule."),
            ("Do you fix what you find on the same visit?", "Small items, yes, if you have approved them. Bigger items we report to you first."),
            ("Do you service HVAC systems?", "We change filters. Servicing or repairing heating and cooling equipment is a job for an HVAC technician."),
            ("Can you cover several properties?", "Yes. Send the addresses and we will plan a route."),
        ],
        "cta_band": ("Want fewer surprise repairs?", "Tell us about your properties and what you'd like checked, and we will send you a price before any work begins."),
    },
]

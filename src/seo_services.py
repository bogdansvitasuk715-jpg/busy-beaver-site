# Specific service pages (services/<slug>.html). Original copy.
# Same shape as the custom TV sub-pages: sections, faq, cta_band. "parent" is the broader service page.
# "related" lists other pages by path (relative to the site root).
# Scope notes follow what the rest of the site already says: like-for-like electrical swaps only,
# no new circuits or plumbing lines, and Kentucky 811 before any digging.

EXTRA_SERVICES = [
    {
        "slug": "ceiling-fan-installation", "parent": "lights-and-fixtures", "icon": "s-bulb",
        "name": "Ceiling fan installation",
        "card": "New fans hung on a fan-rated box, balanced and tested. Old fans taken down and replaced.",
        "title": "Ceiling Fan Installation in Lexington, KY",
        "seo_title": "Ceiling Fan Installation in Lexington, KY | Busy Beaver",
        "meta": "Ceiling fan installation and replacement in Lexington and Central Kentucky. Fans hung on a fan-rated box, balanced and tested. Free estimates from photos.",
        "lede": "We replace old ceiling fans and swap light fixtures for fans where the ceiling box can carry one. Hung level, balanced, tested and cleaned up.",
        "summary": "A ceiling fan is one of the most useful upgrades in a Kentucky summer, and one of the jobs people most often put off because of the ladder and the wiring. Busy Beaver installs and replaces ceiling fans on existing wiring in homes, apartments and rentals across Lexington and nearby towns. The one thing we always check first is the box in the ceiling.",
        "sections": [
            {"title": "What a fan install includes", "list": [
                "Turning off the circuit at the breaker and confirming it's dead before we touch anything",
                "Checking that the ceiling box is rated for a fan, not just a light",
                "Taking down the old fan or light and packing it up if you want to keep it",
                "Assembling the new fan, mounting the bracket and connecting it to the existing wires",
                "Balancing the blades so the fan doesn't wobble, and testing every speed and the light",
                "Setting up a remote or wall control if your fan came with one",
            ]},
            {"title": "Why the ceiling box matters", "paras": [
                "A fan is heavier than most light fixtures, and it moves. A box made only for a light can loosen over time under a spinning fan. Fan-rated boxes are marked as such and are fastened to a ceiling joist or a brace.",
                "If your box isn't rated for a fan, it can often be swapped for one with a brace that fits between the joists, from below, without opening the ceiling. If that's needed, it's in your price before we start.",
            ]},
            {"title": "What we don't do", "paras": [
                "We work on existing wiring. If there's no fixture where you want a fan, or you want a new switch or circuit added, that's a job for a licensed electrician, and we'll tell you so rather than guess.",
            ]},
            {"title": "Picking the right size", "paras": [
                "As a rough guide, a small bedroom or office suits a fan around 42 to 44 inches across, most bedrooms and kitchens 48 to 52 inches, and large living rooms 52 inches or more. On a low ceiling, a flush-mount fan keeps the blades a safe height off the floor. Send us a photo of the room and the ceiling height if you'd like help choosing.",
            ]},
        ],
        "faq": [
            ("Can you replace a light with a ceiling fan?", "Usually, yes, if the box is fan-rated or can be swapped for a fan-rated brace box. We check before we start and tell you if anything changes the price."),
            ("Do I need to buy the fan first?", "Yes, most people pick their own fan. If you're not sure what size to buy, send us a photo of the room and we'll suggest a size."),
            ("How high are your ladders?", "We handle standard 8 to 10 foot ceilings routinely. For vaulted or very tall ceilings, tell us the height so we bring the right ladder and price it correctly."),
            ("My fan wobbles. Can you fix it?", "Often, yes. A wobble usually comes from loose blade screws, a bent blade holder or an unbalanced set of blades. If the box itself is loose, we'll fix that first."),
        ],
        "cta_band": ("Ready for a new ceiling fan?", "Send a photo of the room and the ceiling box, and we'll get back to you with a clear price."),
        "related": ["services/lights-and-fixtures.html", "blog/light-fixture-or-electrician.html", "services/general-repairs.html"],
    },
    {
        "slug": "mirror-installation", "parent": "general-repairs", "icon": "i-level",
        "name": "Mirror installation",
        "card": "Bathroom, full-length and heavy decorative mirrors hung level on hardware rated for the weight.",
        "title": "Mirror Installation in Lexington, KY",
        "seo_title": "Mirror Installation & Hanging in Lexington, KY | Busy Beaver",
        "meta": "Mirror hanging and installation in Lexington and Central Kentucky: bathroom, full-length and heavy mirrors hung level on rated hardware. Free estimates.",
        "lede": "Bathroom mirrors, full-length mirrors and heavy decorative mirrors hung level and secure, on hardware chosen for the weight and the wall.",
        "summary": "A big mirror is heavy, awkward and unforgiving: if it isn't level, everyone notices, and if the hardware is wrong, it can come down. Busy Beaver hangs mirrors in homes, apartments and offices across Lexington and nearby towns, from a simple bathroom mirror to a large framed piece over a mantel or a console.",
        "sections": [
            {"title": "Mirrors we hang", "list": [
                "Bathroom vanity mirrors, framed or frameless, including replacements when you update a bathroom",
                "Full-length mirrors on walls and doors",
                "Large framed mirrors over mantels, dressers, consoles and beds",
                "Mirror groupings and gallery-style arrangements, measured out before any holes go in",
                "Medicine cabinets that mount on the wall surface",
            ]},
            {"title": "Hardware matched to the weight", "paras": [
                "Small mirrors hang fine on picture hooks. Heavier ones need more: screws into studs where possible, rated toggle anchors where there's no stud, or a French cleat, which is two interlocking strips that spread the weight along the wall and make the mirror easy to level.",
                "We weigh or estimate the mirror and choose the hardware before drilling. If your mirror came with D-rings or a wire, we'll tell you whether that's strong enough or whether a cleat is the better choice.",
            ]},
            {"title": "Tile, plaster and other tricky walls", "paras": [
                "Bathroom tile, plaster and brick take different drill bits and anchors than drywall. We bring them, drill slowly, and tell you upfront if a harder wall changes the time involved.",
            ]},
        ],
        "faq": [
            ("How heavy a mirror can you hang?", "Most household mirrors, including large framed ones, can be hung safely with the right hardware. Very heavy pieces may need two people, and we'll plan for that once we know the size."),
            ("Can you hang a mirror on tile?", "Yes. We drill tile carefully with the right bit to avoid cracking it, and use anchors meant for the wall behind the tile."),
            ("Can you remove an old builder mirror glued to the wall?", "Often, yes, with care. Glued mirrors can break when they come off, so we tape them first and talk through the risks before we start. The wall behind may need a patch."),
            ("Will you help pick the height?", "Yes. We'll hold it up or mark it out so you can see the placement before we drill."),
        ],
        "cta_band": ("Have a mirror to hang?", "Send the size, a rough weight and a photo of the wall, and we'll send a clear price."),
        "related": ["services/shelf-installation.html", "services/curtain-rod-installation.html", "services/general-repairs.html"],
    },
    {
        "slug": "shelf-installation", "parent": "general-repairs", "icon": "i-shelf",
        "name": "Shelf installation",
        "card": "Floating shelves, wall shelves and closet shelving mounted level into studs or rated anchors.",
        "title": "Shelf Installation in Lexington, KY",
        "seo_title": "Shelf Installation & Floating Shelves in Lexington, KY",
        "meta": "Floating shelf, wall shelf and closet shelving installation in Lexington and Central Kentucky. Level, secure and sized for the load. Free estimates.",
        "lede": "Floating shelves, wall shelves and closet shelving installed level and secure, with hardware chosen for what the shelves will hold.",
        "summary": "Shelves look simple until one sags, tilts or pulls out of the wall. Busy Beaver installs shelving in kitchens, living rooms, bathrooms, offices, garages and closets across Lexington and nearby towns. We plan the layout with you, find the studs, and use hardware rated for the load.",
        "sections": [
            {"title": "Shelving we install", "list": [
                "Floating shelves with hidden brackets, in kitchens, living rooms and bathrooms",
                "Bracket shelves and rail-and-bracket systems for offices, pantries and garages",
                "Closet shelving and rods, including wire systems",
                "Bookcases and tall shelving units anchored to the wall",
                "Small shelves around a mounted TV",
            ]},
            {"title": "Floating shelves need the most care", "paras": [
                "A floating shelf has no visible bracket, so all of its strength comes from the hidden bracket and how well it's fastened. We install the bracket into studs wherever the layout allows and set it level across its full length before the shelf goes on.",
                "Our project gallery shows a set of three wood floating shelves we installed: the hidden brackets first, then the finished shelves.",
            ]},
            {"title": "Planning the layout", "paras": [
                "Tell us what the shelves will hold, like dishes, books or decor, and roughly where you want them. We'll mark the positions on the wall so you can see the spacing before we drill, and let you know if stud locations suggest a small shift.",
            ]},
        ],
        "faq": [
            ("How much weight can a floating shelf hold?", "It depends on the bracket, the shelf depth and what it's fastened into. A shelf fastened into studs holds far more than one on anchors. Tell us what it will hold and we'll choose hardware to match."),
            ("Can you install shelves I bought online?", "Yes. Most of the shelving we install was bought by the homeowner. We'll check the included hardware and swap it for something stronger if needed."),
            ("Can you install shelves on brick or tile?", "Yes, with masonry or tile bits and the right anchors. It takes longer than drywall, and we'll include that in the price."),
            ("Do you install closet systems?", "Yes, standard wire and laminate closet systems. Send the brand or a link and a photo of the closet."),
        ],
        "cta_band": ("Ready for new shelves?", "Send a photo of the wall and what the shelves will hold, and we'll send a clear price."),
        "related": ["services/mirror-installation.html", "projects/floating-shelves.html", "services/furniture-assembly.html"],
    },
    {
        "slug": "curtain-rod-installation", "parent": "general-repairs", "icon": "s-door",
        "name": "Curtain rod and blind installation",
        "card": "Curtain rods, blinds and shades hung level across one window or the whole house.",
        "title": "Curtain Rod & Blind Installation in Lexington, KY",
        "seo_title": "Curtain Rod & Blind Installation in Lexington, KY",
        "meta": "Curtain rod, blind and shade installation in Lexington and Central Kentucky. Level, centered and secure, one window or the whole house. Free estimates.",
        "lede": "Curtain rods, blinds and shades hung level, centered and secure, whether it's one window or every window in a new home.",
        "summary": "Hanging window treatments is the move-in job that never seems to get done. Each window means measuring, marking, drilling and leveling, and doing it on a ladder over and over. Busy Beaver installs curtain rods, blinds and shades in homes, apartments and rentals across Lexington and nearby towns, usually as part of a list.",
        "sections": [
            {"title": "What we install", "list": [
                "Curtain rods and double rods, including long spans with a center support",
                "Inside-mount and outside-mount blinds",
                "Roller shades, cellular shades and Roman shades",
                "Tension rods, café rods and sidelight rods for doors",
                "Replacing broken or bent blinds and old hardware",
            ]},
            {"title": "Getting the look right", "paras": [
                "Hanging a rod a little higher and wider than the window makes it look larger and lets the curtains clear the glass when open. We'll suggest a height and width, mark it, and let you approve before drilling.",
                "Inside-mount blinds need careful measuring of the window opening. If you haven't ordered yet, we can measure first so you buy the right size.",
            ]},
            {"title": "Plaster, trim and metal frames", "paras": [
                "Older homes often have plaster walls and deep wood trim, and some newer windows have little room above the frame. We use the right anchors for each and avoid splitting trim.",
            ]},
        ],
        "faq": [
            ("Can you hang curtains for the whole house in one visit?", "Yes. That's one of the most common move-in jobs. Tell us how many windows and what kind of rods or blinds, and we'll price it all together."),
            ("Do you supply the rods and blinds?", "Most people buy their own so they get exactly the style they want. We install what you choose."),
            ("Can you mount a rod on plaster?", "Yes, with anchors meant for plaster and a careful drill so the wall doesn't crack."),
            ("Can you cut blinds to size?", "We install blinds as purchased. Many stores cut blinds to size for free, and we can measure first so you know what to ask for."),
        ],
        "cta_band": ("Have windows waiting for curtains?", "Tell us how many windows and what you're hanging, and we'll send a clear price."),
        "related": ["services/mirror-installation.html", "services/shelf-installation.html", "services/furniture-assembly.html"],
    },
    {
        "slug": "mailbox-installation", "parent": "general-repairs", "icon": "i-home",
        "name": "Mailbox installation",
        "card": "Post-mounted and wall-mounted mailboxes installed at the right height, straight and solid.",
        "title": "Mailbox Installation in Lexington, KY",
        "seo_title": "Mailbox Installation & Replacement in Lexington, KY",
        "meta": "Mailbox and mailbox post installation and replacement in Lexington and Central Kentucky, set to USPS height and placement guidelines. Free estimates.",
        "lede": "New and replacement mailboxes and posts installed straight, solid and at the height and position the Postal Service asks for.",
        "summary": "A mailbox gets knocked by plows, trucks and the weather, and a leaning or broken one is easy to ignore until the carrier can't reach it. Busy Beaver installs and replaces post-mounted and wall-mounted mailboxes for homes across Lexington and nearby towns.",
        "sections": [
            {"title": "What we do", "list": [
                "Replacing a damaged mailbox on an existing post",
                "Installing a new mailbox post and box",
                "Straightening or resetting a leaning post",
                "Wall-mounted mailboxes and mail slots beside the door",
                "Adding house numbers that are easy to read from the street",
            ]},
            {"title": "Height and placement", "paras": [
                "The Postal Service asks that curbside mailboxes sit about 41 to 45 inches from the road surface to the bottom of the box, with the front of the box set back about 6 to 8 inches from the curb or road edge. We set your box to those guidelines so your carrier can reach it from the truck.",
                "If you're in a neighborhood with an HOA, check whether they require a specific mailbox or post style before you buy.",
            ]},
            {"title": "Before we dig", "paras": [
                "Any new post hole means calling Kentucky 811 first so buried utility lines are marked. It's free and required before digging. We'll plan the visit around the marking, which usually takes a few business days.",
            ]},
        ],
        "faq": [
            ("Do you supply the mailbox?", "Most people choose their own box and post. We install what you pick, or we can tell you what to buy."),
            ("My post was hit by a plow. Can you fix it?", "Often the post can be reset or the box replaced on the same post. If the post is broken at the ground, we'll replace it."),
            ("Do you set posts in concrete?", "Yes, when the post style calls for it. Some posts are designed to be set without concrete so they give way if hit; we follow the manufacturer's instructions."),
            ("Do you install cluster or apartment mailboxes?", "Locking cluster boxes are controlled by the Postal Service and need their approval. For apartments, ask your property manager or local post office first."),
        ],
        "cta_band": ("Mailbox seen better days?", "Send a photo of the old mailbox and post, and we'll send a clear price."),
        "related": ["services/fence-repair.html", "services/general-repairs.html", "blog/mailbox-height-rules.html"],
    },
    {
        "slug": "fence-repair", "parent": "general-repairs", "icon": "s-wrench",
        "name": "Fence and gate repair",
        "card": "Loose boards and pickets, sagging gates, broken latches and hinges fixed.",
        "title": "Fence & Gate Repair in Lexington, KY",
        "seo_title": "Fence & Gate Repair in Lexington, KY | Busy Beaver",
        "meta": "Small fence and gate repairs in Lexington and Central Kentucky: loose boards and pickets, sagging gates, latches and hinges. Free estimates from photos.",
        "lede": "Small fence and gate repairs: loose boards and pickets, sagging gates, broken latches and hinges, and rails that have pulled away from the posts.",
        "summary": "Most fence problems start small: a board that pops loose, a gate that drags, a latch that won't catch. Fixed early, they're quick repairs. Left alone, they turn into a section that needs replacing. Busy Beaver handles smaller wood fence and gate repairs for homes across Lexington and nearby towns.",
        "sections": [
            {"title": "Repairs we handle", "list": [
                "Re-securing loose boards, pickets and rails",
                "Replacing a few broken boards or pickets",
                "Fixing gates that sag, drag or won't latch",
                "Replacing hinges, latches and gate hardware",
                "Adding a gate stop or a self-closing hinge",
            ]},
            {"title": "Sagging gates", "paras": [
                "A gate sags when its frame racks out of square or its hinges loosen. Depending on the cause, we tighten or replace hinges with longer screws, add an anti-sag kit, or adjust the latch so it catches cleanly again.",
            ]},
            {"title": "What's outside our scope", "paras": [
                "We focus on repairs, not new fence lines. Replacing long runs of fence, installing new posts along a property line or building a new fence is a job for a fence contractor, and we'll tell you if that's what your fence needs.",
                "If a repair requires a new post hole, we call Kentucky 811 first so buried lines are marked before anyone digs.",
            ]},
        ],
        "faq": [
            ("Do you repair vinyl or chain-link fences?", "Our main fence work is wood fences and gates. For vinyl or chain-link, send a photo and we'll tell you honestly if it's something we can fix."),
            ("Can you match new boards to my old fence?", "We can match the size and style. New wood will look lighter than weathered boards until it ages or is stained."),
            ("Can you fix a leaning post?", "Sometimes a post can be braced or reset. If it's rotted at the ground, it needs replacing, which means digging, so we'll plan around Kentucky 811 marking."),
            ("Do you build new fences?", "No. We stick to repairs and gates, and we'll point you to a fence contractor for new fence lines."),
        ],
        "cta_band": ("Fence or gate need fixing?", "Send a photo of the problem area, and we'll send a clear price."),
        "related": ["services/mailbox-installation.html", "services/general-repairs.html", "services/fence-repair.html"],
    },
    {
        "slug": "commercial-handyman-services", "parent": "general-repairs", "icon": "i-building",
        "name": "Commercial handyman services",
        "card": "Repairs, installs and upkeep for offices, small shops and other commercial spaces.",
        "title": "Commercial Handyman Services in Lexington, KY",
        "seo_title": "Commercial Handyman Services in Lexington, KY",
        "meta": "Commercial handyman services for offices, small shops and rental properties in Lexington and Central Kentucky: repairs, installs, TVs and upkeep.",
        "lede": "Repairs, installations and upkeep for offices, small shops, studios and other commercial spaces in Lexington and nearby towns.",
        "summary": "Businesses have the same small jobs homes do, just with more people waiting on them: a door that won't close, a hole in the wall, a TV for the conference room, shelving for the stockroom. Busy Beaver handles that kind of commercial handyman work for small offices, shops and other businesses around Lexington and nearby towns.",
        "sections": [
            {"title": "Work we do for businesses", "list": [
                "Drywall repairs and touch-up painting in offices and common areas",
                "Door adjustments, closers, handles and lock hardware",
                "TV and monitor mounting in conference rooms, lobbies and waiting areas",
                "Shelving, whiteboards, signs, mirrors and artwork hung securely",
                "Office furniture assembly: desks, chairs, filing cabinets and shelving",
                "Light fixture and ceiling fan swaps on existing wiring",
                "Punch-list items after a move or a refresh",
            ]},
            {"title": "One list, one quote", "paras": [
                "Send everything you need done as a list, with photos where you can. We'll price it as one job and tell you how long it should take, so you can plan around your staff and customers.",
            ]},
            {"title": "What we refer out", "paras": [
                "Licensed trade work like new electrical circuits, plumbing lines, fire systems and structural changes goes to the right licensed contractor. We'll tell you when something on your list falls into that category.",
            ]},
        ],
        "faq": [
            ("Do you work for property managers and landlords?", "Yes. See our property manager page for turnovers, work orders and ongoing maintenance."),
            ("Can you mount TVs in a conference room?", "Yes. We mount TVs and displays level and tidy the cables with surface raceway. See Office & Rental TV Installation for details."),
            ("Do you invoice businesses?", "Yes. We take commercial maintenance jobs and invoice the business. Tell us who should receive the estimate and the itemized invoice when you send the request."),
            ("Do you handle commercial work orders?", "Yes. Send work orders for retail stores, restaurants, offices or managed properties with photos, and we price each one for approval before any work."),
            ("Do you do large commercial build-outs?", "No. We handle handyman-scale repairs and installs, not construction projects."),
        ],
        "cta_band": ("Have a list for your business?", "Send your list and a few photos, and we'll send one clear quote."),
        "related": ["property-managers.html", "services/office-tv-installation.html", "property-managers/commercial-property-maintenance.html"],
    },
]

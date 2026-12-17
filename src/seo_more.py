# Second round of SEO pages, from the owner's list of services to cover. Original copy.
# MORE_SERVICES -> services/<slug>.html (same shape as EXTRA_SERVICES)
# MORE_PM       -> property-managers/<slug>.html (same shape as PM_SERVICES, plus seo_title/meta)
# MORE_CITY     -> service-areas/<town>/<slug>.html (same shape as CITY_SERVICES)
# Scope follows the rest of the site: existing wiring only (no new circuits or outlets, nothing run
# inside walls), no plumbing lines, no gas lines, no roofing, no decks.

MORE_SERVICES = [
    # ---------- TV mounting ----------
    {
        "slug": "100-inch-tv-mounting", "parent": "tv-mounting", "icon": "i-tv-large",
        "name": "100 inch TV mounting",
        "card": "98 to 100 inch screens: weight checked, mount sized to the framing and a planned two-person lift.",
        "title": "100 Inch TV Mounting in Lexington, KY",
        "seo_title": "100 Inch TV Mounting in Lexington, KY | Busy Beaver",
        "meta": "Mounting 98 and 100 inch TVs in Lexington and Central Kentucky: weight and wall checked first, a rated mount into the framing, and a planned lift.",
        "lede": "A 98 or 100 inch screen is a different job from a regular TV install. We check the weight, the wall and the route into the room before we quote, then mount it level and secure.",
        "summary": "Screens this size have gone from rare to common in Kentucky living rooms and basements, and most of the problems start before the drill comes out: a mount that is rated by screen size but not by weight, a wall with only two studs in reach, or a box that does not fit around the stair landing. We plan a 100 inch install from the model number and photos, so the day itself is calm.",
        "sections": [
            {"title": "What we check before we quote", "list": [
                "The exact model number, so we know the real weight without the stand",
                "The mount's weight rating and how wide its wall plate is",
                "Where the studs are and how many the mount can reach",
                "The route from the front door to the wall, including stairs and tight corners",
                "Where the outlet and your devices are, and how far the cables have to go",
                "How far the seats are from the wall, which sets the mounting height",
            ]},
            {"title": "Why weight matters more than the number on the box", "paras": [
                "Depending on the model, a 98 to 100 inch TV can weigh somewhere around 90 to 150 pounds without its stand, and some heavier still. Two mounts sold for \"up to 100 inches\" can have very different weight ratings, so we match the mount to your TV's weight, not its size.",
                "A wider wall plate also matters. Most homes here have studs 16 inches apart, and a screen this size should be carried by as many of them as the mount can reach.",
            ]},
            {"title": "The lift", "paras": [
                "A screen this size is always a two-person lift, and we'll confirm how the lift will be handled when we schedule. We plan it ahead: where the TV rests while the brackets go on, and how it gets hooked onto the wall plate without twisting the panel. Large panels are thin and can be damaged by pressing on the middle, so we only handle them by the frame.",
            ]},
            {"title": "Height and viewing distance", "paras": [
                "With a 100 inch screen, mounting height makes a bigger difference than with a smaller TV. Most people are happiest with the middle of the screen a little above seated eye level and seats roughly 10 to 14 feet back. If the only wall is above a fireplace, read our fireplace page first, because a tilting mount becomes more important at this size.",
            ]},
            {"title": "What we do not do", "paras": [
                "We do not add outlets or run power inside the wall. If you want a recessed outlet behind the TV, that's an electrician's job; we can tidy the cables in a paintable channel on the wall instead.",
            ]},
        ],
        "faq": [
            ("Can my wall hold a 100 inch TV?", "Most drywall-over-stud walls can, with a mount rated for the weight and fastened into enough studs. Brick and concrete can too, with the right anchors. Send a photo of the wall and the model number and we'll tell you before you book."),
            ("Do I need to buy the mount?", "You can buy your own or ask us to recommend one. Either way, we check its weight rating against your TV before the visit."),
            ("Will it fit through my door?", "The TV usually does, but the box can be awkward on stairs and turns. If you're worried, tell us the route and we'll plan for unboxing in another room."),
            ("Is this priced like a normal TV install?", "No. Screens this size take more planning, more time and a two-person lift, so they get their own quote. You get the price before any work starts."),
        ],
        "cta_band": ("Mounting a 98 or 100 inch TV?", "Send the model number and a photo of the wall, and we'll get back to you with a clear plan and price."),
        "related": ["services/large-tv-mounting.html", "services/fireplace-tv-mounting.html", "services/tv-wire-hiding.html", "blog/tv-mounting-walls.html"],
    },
    {
        "slug": "brick-tv-mounting", "parent": "tv-mounting", "icon": "i-fireplace",
        "name": "TV mounting on brick and concrete",
        "card": "Masonry anchors drilled into solid brick, stone, block or concrete, in the right spot, not the mortar.",
        "title": "TV Mounting on Brick, Stone & Concrete in Lexington, KY",
        "seo_title": "TV Mounting on Brick & Concrete | Lexington, KY",
        "meta": "TV mounting on brick, stone, block and concrete walls in Lexington and Central Kentucky. Masonry anchors in solid material, level and secure. Free estimates.",
        "lede": "Brick fireplaces, stone accent walls and concrete basement walls can hold a TV very well. The trick is the anchor, the drill bit and where exactly the holes go.",
        "summary": "Masonry walls are common around Lexington: painted brick fireplaces in older ranch homes, stacked stone in newer builds, and poured or block concrete in basements turned into TV rooms. People often assume they can't mount on them, or try with drywall anchors and regret it. With a hammer drill, masonry anchors and a little planning, a TV on brick or concrete is as solid as any install we do.",
        "sections": [
            {"title": "How a masonry install works", "list": [
                "We look at the wall first: solid brick, brick veneer, natural stone, block or poured concrete",
                "We mark the mount so the anchors land in solid brick or stone, not in a soft mortar joint",
                "Holes are drilled with a hammer drill and masonry bits sized for the anchor",
                "Sleeve or wedge anchors rated for masonry hold the wall plate, never plastic drywall plugs",
                "The TV is hung level, checked for tilt and swing, and the dust is cleaned up",
            ]},
            {"title": "Brick veneer and drywall over block", "paras": [
                "Not every brick wall is solid brick. Veneer is a single layer on the outside of a framed wall, and some basement walls are drywall fastened over concrete block. Each needs a different anchor and a different drilling plan, which is why we ask for a photo, and sometimes a photo of the edge of the wall, before we quote.",
            ]},
            {"title": "Fireplaces and heat", "paras": [
                "Most masonry TV installs are above a fireplace. Before drilling, we check how high the screen would end up, how far the mantel sticks out and how warm the wall gets. If it gets too warm to rest your hand on comfortably after a fire, that wall is a poor spot for a TV and we'll say so.",
            ]},
            {"title": "Hiding the cables on masonry", "paras": [
                "We don't cut channels into brick or stone. Cutting masonry is loud, dusty and can't be undone. Instead we run the cables in a slim surface channel, painted to match where possible, or route them down the side of the chimney breast or mantel.",
            ]},
        ],
        "faq": [
            ("Is it safe to mount a TV on brick?", "Yes, when the anchors go into solid brick and are rated for masonry. Old, crumbling brick or soft mortar needs a closer look, and we'll tell you if a wall isn't suitable."),
            ("Will you drill into the mortar or the brick?", "Usually the brick, because it holds better. Mortar is easier to patch, so for some lighter installs or very old brick we may use the joints. We decide after seeing the wall."),
            ("Can you mount on a stone fireplace?", "Often, yes. Natural stone varies a lot, so we look for solid, flat stones in the right place. Send a photo of the stone and the TV size."),
            ("What about concrete basement walls?", "Poured and block concrete both work with the right anchors. Block walls are hollow inside, so we use anchors made for that."),
        ],
        "cta_band": ("Mounting on brick, stone or concrete?", "Send a photo of the wall and the TV size, and we'll get back to you with a clear price."),
        "related": ["services/fireplace-tv-mounting.html", "services/tv-mounting.html", "projects/tv-over-fireplace.html", "blog/tv-mounting-walls.html"],
    },
    # ---------- Furniture assembly ----------
    {
        "slug": "ikea-furniture-assembly", "parent": "furniture-assembly", "icon": "s-box",
        "name": "IKEA furniture assembly",
        "card": "PAX wardrobes, dressers, beds, bookcases and BESTÅ units built square and anchored to the wall.",
        "title": "IKEA Furniture Assembly in Lexington, KY",
        "seo_title": "IKEA Furniture Assembly in Lexington, KY | Busy Beaver",
        "meta": "IKEA furniture assembly in Lexington and Central Kentucky: PAX wardrobes, dressers, beds, KALLAX and BESTÅ, built square and anchored to the wall.",
        "lede": "Flat-pack furniture built square, tight and anchored to the wall, from a single bookcase to a full PAX wardrobe system. Boxes broken down when we're done.",
        "summary": "The nearest IKEA stores are in Louisville and Cincinnati, so flat-pack furniture in Lexington usually arrives by delivery or after a long drive, as a stack of boxes in the hallway. We build it in place, follow the instructions properly, and fit the wall anchors that come in the box, which is the step most often skipped. We're an independent handyman and not affiliated with IKEA.",
        "sections": [
            {"title": "What we assemble most", "list": [
                "PAX wardrobes, including doors, drawers and interior fittings",
                "MALM, HEMNES and other dressers and chests of drawers",
                "Bed frames, including storage beds and bunk or loft beds",
                "KALLAX, BILLY and other bookcases and shelving units",
                "BESTÅ TV and storage units, including wall-hung units",
                "Desks, office chairs, kitchen tables and dining chairs",
            ]},
            {"title": "Anchoring is part of the job", "paras": [
                "Tall and heavy flat-pack pieces come with a wall restraint for a reason: a dresser or wardrobe can tip over if drawers are opened together or a child climbs it. We fasten the restraint into a stud or with an anchor that suits your wall, every time, unless you tell us not to.",
                "Wall-hung units like BESTÅ need a rail fastened into the studs and set perfectly level. We plan the height around your TV and the outlets before we drill.",
            ]},
            {"title": "Built square, so doors line up", "paras": [
                "Wardrobe and cabinet doors only close evenly when the frame underneath is square and the floor is accounted for. We check the frame with a tape measure corner to corner, shim it if the floor is uneven and adjust the hinges at the end so the gaps are even.",
            ]},
            {"title": "Before we arrive", "paras": [
                "Have the boxes in or near the room where the furniture will live, and check that all the boxes arrived; PAX systems in particular come in many cartons. Tell us the article names or send a photo of the order, and we can estimate the time and price ahead.",
            ]},
        ],
        "faq": [
            ("How long does a PAX wardrobe take?", "It depends on the width, the doors and the interior fittings. Send us the list from your order and we'll estimate it before the visit."),
            ("Do you take away the boxes?", "We break the boxes down and stack them for your recycling. If you need them hauled away, ask about junk removal."),
            ("Can you fix furniture someone else assembled?", "Often, yes: wobbly frames, doors that don't line up and drawers that stick can usually be adjusted or partly rebuilt."),
            ("Do you pick up from the store?", "No, we assemble on site. Have the boxes delivered or bring them home, and we'll take it from there."),
        ],
        "cta_band": ("Boxes waiting in the hallway?", "Send a photo of your order or the item names, and we'll get back to you with a clear price."),
        "related": ["services/furniture-assembly.html", "blog/anchor-tall-furniture.html", "service-areas/lexington-ky/furniture-assembly.html", "services/shelf-installation.html"],
    },
    {
        "slug": "office-furniture-assembly", "parent": "furniture-assembly", "icon": "i-building",
        "name": "Office furniture assembly",
        "card": "Desks, standing desks, filing cabinets, conference tables and chairs for home offices and small businesses.",
        "title": "Office Furniture Assembly in Lexington, KY",
        "seo_title": "Office Furniture Assembly in Lexington, KY | Busy Beaver",
        "meta": "Office furniture assembly in Lexington and Central Kentucky: desks, standing desks, cabinets, conference tables and chairs for home and business offices.",
        "lede": "Desks, standing desks, storage and chairs assembled for home offices and small business offices, with cables tidied and heavy pieces anchored where they need to be.",
        "summary": "A new office is usually a pile of boxes and a deadline: a remote job starting Monday, a new hire, or a small business moving into a suite off Nicholasville Road or downtown. We assemble office furniture on site, set it up where it belongs and leave the room ready to work in.",
        "sections": [
            {"title": "What we assemble", "list": [
                "Desks, L-shaped desks and electric standing desks",
                "Filing cabinets, lateral files and storage cabinets",
                "Bookcases, shelving and wall-mounted shelves",
                "Conference and meeting tables",
                "Office chairs and guest seating",
                "Reception desks and simple workstations",
            ]},
            {"title": "Standing desks", "paras": [
                "Electric standing desks are mostly simple, but they come with a frame, motors, a control box and cables that need to be routed so nothing catches when the desk rises. We assemble the frame, attach the top, set the height limits if the desk has them, and run the cables so they move with the desk.",
            ]},
            {"title": "For businesses", "paras": [
                "For an office fit-out we can work through a list of pieces, room by room, and hang whiteboards, TVs for meetings, shelves and artwork in the same visit. We'll work around your hours where we can. If you need a written estimate for approval, we send one before any work starts.",
            ]},
            {"title": "What we do not do", "paras": [
                "We don't install modular cubicle systems that need electrical or data wiring run through the panels, and we don't run network cables inside walls. Freestanding desks and furniture are what we do.",
            ]},
        ],
        "faq": [
            ("Can you assemble several desks in one visit?", "Yes. Send us the list of pieces and the number of each, and we'll price the whole job."),
            ("Do you mount TVs and whiteboards in offices too?", "Yes, on drywall, brick and most commercial walls. We'll ask about the wall type when you send your request."),
            ("Can you work after business hours?", "Ask when you book. We'll try to work around your schedule and tell you honestly what's possible."),
            ("Do you move furniture between floors?", "We can move pieces within the office as part of the setup. Large moves between buildings are a job for movers."),
        ],
        "cta_band": ("Setting up an office?", "Send a list of the furniture and a photo of the space, and we'll get back to you with a clear price."),
        "related": ["services/furniture-assembly.html", "services/commercial-handyman-services.html", "services/office-tv-installation.html", "services/shelf-installation.html"],
    },
    {
        "slug": "exercise-equipment-assembly", "parent": "furniture-assembly", "icon": "s-box",
        "name": "Exercise equipment assembly",
        "card": "Treadmills, bikes, rowers, home gyms, power racks and wall-mounted storage put together and checked.",
        "title": "Exercise Equipment Assembly in Lexington, KY",
        "seo_title": "Exercise Equipment Assembly in Lexington, KY | Busy Beaver",
        "meta": "Home gym and exercise equipment assembly in Lexington and Central Kentucky: treadmills, bikes, rowers, home gyms, racks and wall-mounted storage.",
        "lede": "Treadmills, bikes, rowers, multi-gyms and power racks assembled where they'll be used, bolted tight and checked before your first workout.",
        "summary": "Exercise equipment arrives heavy, in big boxes, with more bolts than any piece of furniture. It also has to be right: a loose bolt on a bench or a rack matters more than one on a bookshelf. We assemble home gym equipment in the basement, garage or spare room, tighten everything to the manual and walk through the setup with you.",
        "sections": [
            {"title": "What we assemble", "list": [
                "Treadmills and walking pads",
                "Exercise bikes, spin bikes and connected bikes",
                "Rowing machines and ellipticals",
                "Multi-station home gyms with cables and pulleys",
                "Power racks, squat stands and benches",
                "Wall-mounted racks, plate storage and pull-up bars",
            ]},
            {"title": "Wall-mounted racks and pull-up bars", "paras": [
                "Folding racks and pull-up bars put a lot of force on the wall. They have to go into solid framing or masonry with the fasteners the manufacturer specifies. We find the studs, check the spacing against the rack, and tell you before we drill if your wall isn't suitable.",
            ]},
            {"title": "Getting it into the room", "paras": [
                "A treadmill box can weigh well over 200 pounds. Ideally the delivery company brings it to the room where it will live. If it was left in the garage or at the front door, tell us when you book so we can plan to unpack and carry the parts in, which is often easier than moving the whole box.",
            ]},
            {"title": "What we do not do", "paras": [
                "We assemble and set up equipment; we don't repair motors, consoles or electronics, and warranty repairs go through the manufacturer. Equipment that needs a dedicated circuit needs an electrician to add one.",
            ]},
        ],
        "faq": [
            ("Can you assemble a treadmill in the basement?", "Yes. Tell us about the stairs and the route when you book, so we can plan to carry parts rather than the full box if needed."),
            ("Do you anchor power racks to the floor?", "Racks that are designed to be bolted down need the right anchors for your floor. Ask, and we'll look at the manual and the floor together."),
            ("Will assembly affect my warranty?", "Some manufacturers prefer their own installers. Check your warranty terms; if it allows third-party assembly, we follow the manual step by step."),
            ("Can you move equipment I already have?", "Moving pieces within the house, and taking them apart and putting them back together to get them through a door, is something we can quote."),
        ],
        "cta_band": ("New equipment in the box?", "Send the make and model, and where it's going, and we'll get back to you with a clear price."),
        "related": ["services/furniture-assembly.html", "services/ikea-furniture-assembly.html", "services/shelf-installation.html", "blog/anchor-tall-furniture.html"],
    },
    {
        "slug": "outdoor-furniture-assembly", "parent": "furniture-assembly", "icon": "s-leaf",
        "name": "Outdoor furniture assembly",
        "card": "Patio sets, outdoor sectionals, umbrellas, soft-top gazebos, sheds kits and grills assembled.",
        "title": "Outdoor & Patio Furniture Assembly in Lexington, KY",
        "seo_title": "Patio & Outdoor Furniture Assembly | Lexington, KY",
        "meta": "Outdoor furniture assembly in Lexington and Central Kentucky: patio sets, sectionals, umbrellas, gazebos and propane grills, put together and checked.",
        "lede": "Patio dining sets, outdoor sectionals, umbrellas, gazebos and propane grills put together on your patio or porch, tightened and ready for the first warm evening.",
        "summary": "Spring in Central Kentucky brings a rush of outdoor furniture deliveries, and most of it arrives as dozens of parts in heavy boxes. We assemble it where it will sit, so you don't have to carry finished pieces around the house, and we use the right hardware so nothing loosens after a few weeks of weather.",
        "sections": [
            {"title": "What we assemble", "list": [
                "Patio dining tables and chairs",
                "Outdoor sectionals, sofas and lounge chairs",
                "Market and cantilever umbrellas and their bases",
                "Soft-top and hard-top gazebo kits on a patio or level ground",
                "Propane grills and grill carts",
                "Storage benches, deck boxes and planters",
            ]},
            {"title": "Gazebos and wind", "paras": [
                "A gazebo kit is a big sail. Hard-top gazebos especially need to be anchored to the patio or into the ground as the manual describes. We check what your kit calls for and use anchors that suit your surface, so it stays put in a spring storm.",
            ]},
            {"title": "Grills", "paras": [
                "We assemble propane grills, connect the tank and check the connection for leaks the way the manual describes. Natural gas grills that need a gas line connected are a job for a licensed plumber or gas fitter.",
            ]},
            {"title": "What we do not do", "paras": [
                "We don't build or repair decks. If your furniture is going on a deck, we assemble it there, but deck boards, railings and framing are outside what we take on.",
            ]},
        ],
        "faq": [
            ("Do you assemble storage sheds?", "Small resin and metal shed kits on a prepared, level base, yes. The base or foundation needs to be ready before we come."),
            ("Can you anchor an umbrella or gazebo?", "Yes, with anchors that suit your patio or ground and the kit's instructions. If digging is involved, Kentucky 811 needs to mark utility lines first."),
            ("How long does a patio set take?", "A dining set is usually quick; sectionals and gazebos take longer. Send the product names and we'll estimate it."),
            ("Do you take away the packaging?", "We break the boxes down and stack them. Hauling it away can be added; ask about junk removal."),
        ],
        "cta_band": ("Patio furniture still in the box?", "Send a list of what you bought, and we'll get back to you with a clear price."),
        "related": ["services/furniture-assembly.html", "services/pergola-assembly.html", "services/junk-removal.html", "blog/spring-storm-prep.html"],
    },
    {
        "slug": "pergola-assembly", "parent": "furniture-assembly", "icon": "s-leaf",
        "name": "Pergola assembly",
        "card": "Wood and aluminum pergola kits assembled square and anchored to an existing patio or prepared footings.",
        "title": "Pergola Kit Assembly in Lexington, KY",
        "seo_title": "Pergola Kit Assembly in Lexington, KY | Busy Beaver",
        "meta": "Pergola kit assembly in Lexington and Central Kentucky: wood and aluminum kits built square, level and anchored to your patio. We don't build decks.",
        "lede": "Wood and aluminum pergola kits assembled square and level, anchored to your concrete patio or prepared footings the way the kit calls for.",
        "summary": "Pergola kits look simple in the photos, but the posts are tall, the beams are long and the whole thing only looks right if it's square and plumb. We assemble freestanding pergola kits for patios around Lexington, check every post with a level and anchor it so it stays put in wind.",
        "sections": [
            {"title": "What the job includes", "list": [
                "Checking the patio or footings and marking the post positions",
                "Assembling posts, beams and rafters per the kit instructions",
                "Squaring the frame by measuring corner to corner",
                "Plumbing each post and anchoring it to concrete with suitable anchors",
                "Fitting louvers, shade panels or canopies that come with the kit",
                "Clearing away packaging and leftover hardware",
            ]},
            {"title": "What it needs to sit on", "paras": [
                "Most pergola kits are designed to be bolted to a solid concrete patio or to concrete footings. A paver patio or bare ground usually isn't enough on its own. Send us a photo of where it's going and the kit name, and we'll tell you whether the surface will work before you book.",
                "Pouring new concrete pads or footings isn't part of this service. If your kit needs them, we'll say so up front.",
            ]},
            {"title": "Freestanding only, no decks", "paras": [
                "We assemble freestanding pergolas. Pergolas attached to the house, and any pergola built on or into a deck, are outside what we take on. Some attached structures also need a permit, so check with your city or county if yours is attached.",
            ]},
        ],
        "faq": [
            ("Do you build custom pergolas?", "No, we assemble kits. A custom-built pergola is a carpentry project for a contractor."),
            ("Can you put a pergola on pavers?", "Usually not by itself, because pavers aren't designed to hold anchors in wind. Check the kit's instructions; we'll look at your patio and tell you honestly."),
            ("How many people does a pergola take?", "Tall posts and long beams need at least two people to lift and hold while bolting. We plan for that when we schedule."),
            ("Do I need a permit?", "Freestanding kits often don't, but rules vary by city and county. If in doubt, check with your local planning office before you buy."),
        ],
        "cta_band": ("Got a pergola kit?", "Send the kit name and a photo of your patio, and we'll get back to you with a clear price."),
        "related": ["services/outdoor-furniture-assembly.html", "services/furniture-assembly.html", "services/permanent-outdoor-lighting.html", "blog/spring-storm-prep.html"],
    },
    # ---------- Lights and fixtures ----------
    {
        "slug": "christmas-light-installation", "parent": "lights-and-fixtures", "icon": "i-star",
        "name": "Christmas light installation",
        "card": "Roofline, porch and window lights hung with clips, plugged into outdoor outlets, and taken down after the season.",
        "title": "Christmas Light Installation in Lexington, KY",
        "seo_title": "Christmas Light Installation in Lexington, KY | Busy Beaver",
        "meta": "Christmas light installation in Lexington and Central Kentucky: roofline, porch and window lights hung with clips on your outdoor outlets, plus takedown.",
        "lede": "Gutter and roofline lights, porch and window lights, wreaths and garland hung with clips, plugged into your outdoor outlets, and taken down again in January.",
        "summary": "Hanging holiday lights is the one ladder job a lot of people dread every year. We hang lights on the roofline and gutters we can reach safely from a ladder, around porches, windows and doors, and on shrubs, using clips instead of nails or staples so nothing gets damaged. Your lights or new ones you buy, on a timer if you like.",
        "sections": [
            {"title": "What we hang", "list": [
                "Roofline and gutter lights on clips, reachable from a ladder",
                "Porch railings, columns, doors and windows",
                "Wreaths, garland and bows",
                "Shrubs and small trees",
                "Outdoor timers and smart plugs on existing outdoor outlets",
                "Takedown after the season, with the lights coiled for storage",
            ]},
            {"title": "Clips, not staples", "paras": [
                "Nails and staples damage gutters, shingles and trim, and they make next year harder. We use plastic clips made for gutters and shingles, so the lights hang in straight lines and come down cleanly.",
            ]},
            {"title": "Power and safety", "paras": [
                "Lights plug into your existing outdoor outlets, which should be GFCI protected. We check the plug-in points, use outdoor-rated extension cords where they're needed and don't overload a single outlet. If you don't have an outdoor outlet where you need one, adding it is an electrician's job.",
            ]},
            {"title": "What we don't take on", "paras": [
                "We work from ladders. Steep roofs, three-story rooflines and anything that would mean walking the roof are not something we do; tell us about your house and we'll be honest about what we can reach.",
            ]},
        ],
        "faq": [
            ("Do I need to buy the lights?", "You can use your own lights or buy new ones. Tell us the length of the roofline and we'll help you work out how many strands you need."),
            ("When should I book?", "November and early December are busy. Booking early gives you the best choice of dates."),
            ("Do you take the lights down?", "Yes, takedown can be booked with the install. We coil the strands and leave them ready to store."),
            ("Can you hang lights on a two-story house?", "Often, where the gutters can be reached safely from a ladder. Send a photo of the front of the house and we'll tell you."),
        ],
        "cta_band": ("Want the lights up without the ladder?", "Send a photo of the front of your house and what you'd like lit, and we'll get back to you with a clear price."),
        "related": ["services/permanent-outdoor-lighting.html", "services/lights-and-fixtures.html", "services/gutter-cleaning.html", "blog/fall-home-checklist.html"],
    },
    {
        "slug": "permanent-outdoor-lighting", "parent": "lights-and-fixtures", "icon": "s-bulb",
        "name": "Permanent outdoor lighting",
        "card": "Plug-in permanent LED track lights under the eaves, and low-voltage path and landscape lights.",
        "title": "Permanent Outdoor Lighting Installation in Lexington, KY",
        "seo_title": "Permanent Outdoor Lighting Install | Lexington, KY",
        "meta": "Permanent outdoor lighting installation in Lexington and Central Kentucky: plug-in LED track lights under the eaves and low-voltage landscape lights.",
        "lede": "Plug-in permanent LED track lighting mounted under the eaves, plus low-voltage path and landscape lights, installed neatly on your existing outdoor outlets.",
        "summary": "Permanent eave lighting has become a popular alternative to hanging Christmas lights every year: a slim track under the roofline holds LEDs you control from an app, for holidays, game days or just a soft light at night. Many of these systems are sold as plug-in kits. We install them, along with low-voltage landscape lights, using your existing outdoor outlets.",
        "sections": [
            {"title": "What we install", "list": [
                "Plug-in permanent LED track kits mounted under eaves and soffits",
                "Low-voltage path, step and garden lights with a plug-in transformer",
                "Outdoor smart plugs and timers on existing outlets",
                "Replacement porch and exterior wall lights on existing wiring",
                "App setup and schedules once the lights are up",
            ]},
            {"title": "How the track goes up", "paras": [
                "We plan the runs before we start: where each one begins and ends, where it turns corners and where it reaches power. The track is fastened under the eave or to the fascia in straight runs, the controller sits near the outlet, and the cable is tucked along the trim so it isn't hanging.",
            ]},
            {"title": "Power: what we can and can't do", "paras": [
                "We connect to existing outdoor outlets. Systems that need to be hardwired, a new outlet in the soffit or a new circuit, need a licensed electrician. If your kit needs one of those, we'll tell you before you buy, or we can install everything else once the electrician has added the outlet.",
            ]},
            {"title": "Landscape lighting", "paras": [
                "Low-voltage landscape lights run from a transformer that plugs into an outdoor outlet. The cable is shallow-buried or tucked under mulch. Even shallow digging is safer after a Kentucky 811 call to mark buried utility lines.",
            ]},
        ],
        "faq": [
            ("Do I need to buy the lighting kit?", "Most people choose their own kit. Send us the product name before you buy and we'll check it suits your roofline and power."),
            ("Can permanent lights be installed in winter?", "Usually yes, as long as the eaves are dry and safe to work on from a ladder."),
            ("Will the track damage my soffit or fascia?", "It's fastened with small screws or clips, depending on the kit. If you remove it later, the holes are small and easy to fill."),
            ("Do you install on two-story houses?", "Where the eaves can be reached safely from a ladder. Send a photo of the house and we'll tell you honestly."),
        ],
        "cta_band": ("Thinking about permanent lights?", "Send the kit name and a photo of your roofline, and we'll get back to you with a clear price."),
        "related": ["services/christmas-light-installation.html", "services/lights-and-fixtures.html", "services/smart-home-installation.html", "services/soffit-repair.html"],
    },
    {
        "slug": "smart-home-installation", "parent": "lights-and-fixtures", "icon": "i-cable",
        "name": "Smart home installation",
        "card": "Video doorbells, smart locks, thermostats, smart switches and cameras installed on existing wiring and set up.",
        "title": "Smart Home Device Installation in Lexington, KY",
        "seo_title": "Smart Home Installation in Lexington, KY | Busy Beaver",
        "meta": "Smart home installation in Lexington and Central Kentucky: video doorbells, smart locks, thermostats, smart switches and cameras installed and set up.",
        "lede": "Video doorbells, smart locks, smart thermostats, switches and cameras installed on your existing wiring and connected to your Wi-Fi and app before we leave.",
        "summary": "Smart devices are sold as easy installs, and some are. Others turn into an afternoon of mismatched wires, a doorbell that won't charge or a lock that won't line up with the door. We install the devices you bought, connect them to your network and walk you through the app, so they work on day one.",
        "sections": [
            {"title": "Devices we install", "list": [
                "Video doorbells, wired to an existing doorbell or battery powered",
                "Smart deadbolts and keypad locks on existing doors",
                "Smart thermostats replacing an existing low-voltage thermostat",
                "Smart light switches and dimmers replacing existing switches",
                "Indoor and outdoor cameras, battery or plug-in, mounted and aimed",
                "Smart plugs, hubs and Wi-Fi extenders, set up in your app",
            ]},
            {"title": "Before we come: two quick checks", "paras": [
                "For a smart thermostat, send a photo of the wires behind your current thermostat. Many smart models need a \"C\" wire for power, and older systems don't always have one. Some kits include an adapter; we'll tell you which applies.",
                "For smart switches, many models need a neutral wire in the switch box. Older homes don't always have one. We'll check, and recommend a model that works with your wiring if needed.",
            ]},
            {"title": "Existing wiring only", "paras": [
                "Everything we install replaces something that's already there or runs on battery or a plug. New circuits, new outlets for cameras and running cable inside walls are a job for an electrician or a low-voltage installer, and we'll say so if your plan needs one.",
                "Line-voltage thermostats for baseboard heaters work at higher voltage and are also a job for an electrician.",
            ]},
            {"title": "Set up, not just screwed on", "paras": [
                "We connect each device to your Wi-Fi, add it to your app, test it, and show you the basics: who gets notifications, how to share access with family and how to change the schedule. You keep the account and the passwords; we don't keep any login details.",
            ]},
        ],
        "faq": [
            ("Can you install a video doorbell without existing wiring?", "Yes, a battery model. A wired model needs an existing doorbell circuit, or an electrician to add one."),
            ("Will a smart lock fit my door?", "Most fit a standard deadbolt hole. Send a photo of your current deadbolt and the door edge and we'll check."),
            ("Do you set up the apps?", "Yes. We connect the devices and show you how to use them. You create and keep the account."),
            ("Can you install cameras on brick?", "Yes, with masonry anchors. The camera needs a power source within reach, such as a battery, a plug-in outlet or a solar panel accessory."),
        ],
        "cta_band": ("Got smart devices to install?", "Send a list of the devices and a photo of where they're going, and we'll get back to you with a clear price."),
        "related": ["services/lights-and-fixtures.html", "services/doors-and-locks.html", "services/permanent-outdoor-lighting.html", "blog/light-fixture-or-electrician.html"],
    },
    # ---------- General repairs ----------
    {
        "slug": "bathroom-accessory-installation", "parent": "general-repairs", "icon": "s-drop",
        "name": "Bathroom accessory installation",
        "card": "Towel bars, toilet paper holders, grab bars, shower rods, hooks and medicine cabinets, solidly fixed.",
        "title": "Bathroom Accessory Installation in Lexington, KY",
        "seo_title": "Bathroom Accessory Installation | Lexington, KY",
        "meta": "Bathroom accessory installation in Lexington and Central Kentucky: towel bars, grab bars, shower rods, hooks and medicine cabinets on drywall or tile.",
        "lede": "Towel bars, grab bars, shower rods, robe hooks, shelves and medicine cabinets installed level and solid, on drywall or through tile without cracking it.",
        "summary": "A towel bar that pulls out of the wall is one of the most common small repairs we see, because bathroom drywall gets damp and cheap anchors give up. We install bathroom accessories into studs where we can, use anchors that suit the wall when we can't, and drill tile with the right bits so it doesn't crack.",
        "sections": [
            {"title": "What we install", "list": [
                "Towel bars, towel rings and robe hooks",
                "Toilet paper holders and spare-roll holders",
                "Grab bars by the toilet, tub and shower",
                "Straight and curved shower curtain rods",
                "Surface-mounted medicine cabinets and bathroom mirrors",
                "Over-the-toilet shelves and wall shelves",
            ]},
            {"title": "Grab bars need solid backing", "paras": [
                "A grab bar has to hold a person's weight when they slip. That means fastening into studs, into blocking behind the wall or with anchors specifically rated for grab bars. A towel bar is not a grab bar, and we won't install one as a substitute.",
            ]},
            {"title": "Drilling through tile", "paras": [
                "Tile cracks when it's drilled with the wrong bit or too much pressure. We use diamond or carbide tile bits, start slowly and seal around the screws where water could get behind the tile.",
            ]},
            {"title": "Fixing pulled-out bars", "paras": [
                "When a towel bar or holder has pulled out and left a torn hole, we patch the drywall and reinstall the bar into solid backing or with a stronger anchor, sometimes moving it slightly to reach a stud.",
            ]},
        ],
        "faq": [
            ("Can you install grab bars on tile?", "Yes. We find the studs behind the tile or use anchors rated for grab bars, and drill the tile with the right bits."),
            ("Do you replace faucets and toilets too?", "Like-for-like faucet and toilet swaps can be booked as general repairs. New plumbing lines are for a licensed plumber."),
            ("Can you recess a medicine cabinet?", "Recessed cabinets mean cutting into the wall, where pipes and wires may run. We install surface-mounted cabinets; ask us about recessed ones and we'll look at the wall."),
            ("Do I need to buy the accessories?", "Usually, yes. If you're not sure what will fit, send a photo of the bathroom and we'll suggest sizes."),
        ],
        "cta_band": ("Bathroom fixtures to put up?", "Send a photo of the wall and what you'd like installed, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "services/mirror-installation.html", "services/senior-home-maintenance.html", "services/drywall-repair.html"],
    },
    {
        "slug": "crawl-space-door-repair", "parent": "general-repairs", "icon": "s-door",
        "name": "Crawl space door repair",
        "card": "Rotted, broken or missing crawl space doors and access hatches repaired or replaced, latched and sealed.",
        "title": "Crawl Space Door Repair & Replacement in Lexington, KY",
        "seo_title": "Crawl Space Door Repair in Lexington, KY | Busy Beaver",
        "meta": "Crawl space door and access hatch repair in Lexington and Central Kentucky: rotted or broken doors replaced, frames repaired, latched and sealed against pests.",
        "lede": "Broken, rotted or missing crawl space doors replaced, frames repaired and latches fitted, so pests, leaves and cold air stay out of the space under your house.",
        "summary": "Crawl space doors live low to the ground, in the splash zone, and get forgotten until one falls off or an animal moves in. Many houses around Lexington have a small wood or metal access door on the foundation wall, or a hatch in a closet floor. We repair or replace them so they close tight and stay closed.",
        "sections": [
            {"title": "What we fix", "list": [
                "Rotted or broken wood crawl space doors",
                "Rusted metal and vinyl access doors",
                "Doors that won't latch or have lost their hinges",
                "Damaged frames around the opening",
                "Gaps that let pests, leaves or drafts in",
                "Interior crawl space hatches in floors and closets",
            ]},
            {"title": "Repair or replace?", "paras": [
                "If the frame is sound, a new door cut to fit, or a ready-made access door, usually solves it. If the frame around the opening has rotted, we replace that wood first so the new door has something solid to close against. We use treated or rot-resistant materials because this part of the house stays damp.",
            ]},
            {"title": "Keeping animals out", "paras": [
                "A gap around a crawl space door is an open invitation. We close the gaps and fit a door that latches firmly. If an animal is already living under the house, call a wildlife removal service first; we'll seal the door once they confirm the space is clear.",
            ]},
            {"title": "What this isn't", "paras": [
                "We repair the door and frame. Crawl space encapsulation, moisture problems, mold and foundation repair are specialist work, and we'll tell you if what we see points to one of those.",
            ]},
        ],
        "faq": [
            ("Can you insulate the crawl space door?", "Yes, rigid foam insulation can be fitted to the back of most doors to cut drafts."),
            ("Do you replace crawl space vents?", "Damaged foundation vent covers can usually be replaced at the same visit. Send a photo."),
            ("What size are crawl space doors?", "They vary a lot. Measure the opening, or send a photo with a tape measure in it, and we'll match it or build to fit."),
            ("Will you go into the crawl space?", "We work on the door and frame from outside or at the hatch. Work deep inside a crawl space depends on the space and the job; ask us."),
        ],
        "cta_band": ("Crawl space door falling apart?", "Send a photo of the door and the opening, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "services/soffit-repair.html", "services/doors-and-locks.html", "blog/fall-home-checklist.html"],
    },
    {
        "slug": "soffit-repair", "parent": "general-repairs", "icon": "i-home",
        "name": "Soffit repair",
        "card": "Damaged soffit panels, small fascia sections and vents replaced, and animal entry gaps closed.",
        "title": "Soffit Repair in Lexington, KY",
        "seo_title": "Soffit Repair in Lexington, KY | Busy Beaver Handyman",
        "meta": "Soffit repair in Lexington and Central Kentucky: damaged vinyl, aluminum or wood soffit panels and small fascia sections replaced, vents and gaps fixed.",
        "lede": "Sagging, cracked or chewed soffit panels replaced, small rotted fascia sections repaired and gaps closed, on vinyl, aluminum and wood soffits we can reach from a ladder.",
        "summary": "The soffit under your roof overhang keeps weather and animals out of the attic and lets air move through it. When a panel sags, cracks or gets chewed, birds, squirrels and wasps move in quickly. We repair damaged sections so the eave is closed and vented again, matching the existing material as closely as we can.",
        "sections": [
            {"title": "What we repair", "list": [
                "Loose, sagging or fallen soffit panels",
                "Cracked or chewed vinyl and aluminum soffit",
                "Rotted wood soffit boards",
                "Short sections of rotted fascia board behind gutters",
                "Soffit vents that are damaged or blocked",
                "Gaps where animals or insects are getting in",
            ]},
            {"title": "Matching the existing soffit", "paras": [
                "Vinyl and aluminum soffit comes in a handful of profiles and colors, and older panels fade. We match the profile and get as close as we can on color; on wood soffit we prime and paint the new piece. Expect a repaired section to look right from the ground, and to blend more as it weathers.",
            ]},
            {"title": "When it's more than a soffit", "paras": [
                "Soffit and fascia rot usually starts with water: overflowing gutters, a leaking roof edge or missing drip edge. We'll point out what we see. Roof leaks and roofing work are for a roofer, and we don't work on the roof itself.",
                "If animals are living in the attic, call a wildlife removal service before the gap is closed, so nothing gets trapped inside.",
            ]},
            {"title": "Reach and height", "paras": [
                "We repair soffits we can reach safely from a ladder, which covers most one-story and many two-story eaves. Send a photo of the area and tell us how high it is.",
            ]},
        ],
        "faq": [
            ("Can you replace just one soffit panel?", "Usually, yes. Vinyl and aluminum panels slide in and out of their channels, so a damaged section can often be replaced without redoing the whole eave."),
            ("Do you repair fascia too?", "Short sections of rotted fascia, yes. A whole house of fascia, or fascia that's part of a roofing job, is for a contractor."),
            ("Do you clean gutters while you're up there?", "Gutter cleaning can be added to the visit, and clogged gutters are one of the common causes of fascia rot."),
            ("Will you deal with the wasps?", "We won't work next to an active nest. Have it treated first, then we'll close the gap."),
        ],
        "cta_band": ("Damaged soffit or fascia?", "Send a photo of the damage and how high it is, and we'll get back to you with a clear price."),
        "related": ["services/gutter-cleaning.html", "services/general-repairs.html", "services/crawl-space-door-repair.html", "blog/spring-storm-prep.html"],
    },
    {
        "slug": "move-in-move-out-repairs", "parent": "general-repairs", "icon": "s-truck",
        "name": "Move-in and move-out repairs",
        "card": "Patch and paint, take down mounts, swap locks, hang TVs and shelves: a home ready to leave or to live in.",
        "title": "Move-In & Move-Out Repairs in Lexington, KY",
        "seo_title": "Move-In & Move-Out Repairs in Lexington, KY",
        "meta": "Move-in and move-out repairs in Lexington and Central Kentucky: patching, touch-up paint, mounts removed, locks swapped, TVs and shelves hung.",
        "lede": "Patch the nail holes, take down the TV mount, touch up the paint and fix what broke during the move, or get the new place set up with locks swapped and everything hung.",
        "summary": "Moving week leaves a list on both ends: the place you're leaving needs to look like you were never there, and the new one needs locks, curtains, shelves and a TV on the wall. We take care of both lists, often in one visit each. This page is for people who are moving; landlords preparing units between tenants can see our rental turnover page.",
        "sections": [
            {"title": "Moving out", "list": [
                "Filling nail and anchor holes and patching larger dents",
                "Touch-up paint with your paint or a matched color",
                "Taking down TV mounts, shelves and curtain rods and patching the holes",
                "Fixing doors, hinges, cabinet doors and blinds damaged in the move",
                "Reinstalling original fixtures if you're taking your own with you",
                "A list of anything you might want to fix before the final walkthrough",
            ]},
            {"title": "Moving in", "list": [
                "Swapping or replacing exterior door locks",
                "Mounting TVs and soundbars",
                "Hanging curtain rods, blinds, shelves, mirrors and artwork",
                "Assembling beds, dressers and other furniture",
                "Replacing smoke and CO detectors",
                "Childproofing and anchoring tall furniture",
            ]},
            {"title": "Security deposits", "paras": [
                "A clean, patched wall is one of the easiest ways to avoid deductions. We can't promise what a landlord will decide, but we can make sure the common items, holes, scuffs and loose fixtures, are dealt with properly before the walkthrough.",
            ]},
            {"title": "Timing", "paras": [
                "Moving dates are fixed, so tell us your dates when you send the request. We'll tell you honestly what we can fit in, and you can send photos of each room so we can price the work before the visit.",
            ]},
        ],
        "faq": [
            ("Can you match the paint?", "If you have the original paint or the color name, it's straightforward. If not, we can get a close match, but touch-ups on old paint can show, and painting a full wall is sometimes the cleaner option."),
            ("Do you clean?", "No, we do repairs. Many people book a cleaner for after we finish."),
            ("Can you take down a TV mount and patch it?", "Yes. That's one of the most common move-out jobs we do."),
            ("Do you change locks?", "We replace locks with new ones you choose, and can swap deadbolts for smart locks."),
        ],
        "cta_band": ("Moving soon?", "Send photos of the rooms and your moving dates, and we'll get back to you with a clear price."),
        "related": ["property-managers/rental-turnovers.html", "services/drywall-repair.html", "services/vinyl-plank-flooring-installation.html", "services/doors-and-locks.html"],
    },
    {
        "slug": "pre-sale-home-repairs", "parent": "general-repairs", "icon": "i-clipboard",
        "name": "Pre-sale home repairs",
        "card": "The fix list before listing, and the inspection repair list after an offer, worked through in one go.",
        "title": "Pre-Sale & Inspection Repairs in Lexington, KY",
        "seo_title": "Pre-Sale & Inspection Repairs in Lexington, KY",
        "meta": "Pre-sale home repairs in Lexington and Central Kentucky: fix lists before listing and home inspection repair lists, with photos of the finished work.",
        "lede": "Small repairs before listing, and the home inspection repair list after an offer, worked through in as few visits as possible, with photos of the finished work.",
        "summary": "When a house goes on the market, small things suddenly matter: sticking doors, stained ceilings, missing outlet covers, a loose handrail. Buyers notice them in photos and inspectors write them down. We work through pre-listing fix lists and inspection repair lists for sellers around Lexington, and we tell you clearly which items need a licensed trade instead.",
        "sections": [
            {"title": "Before you list", "list": [
                "Drywall patches and touch-up or full-wall painting",
                "Doors that stick, don't latch or are missing hardware",
                "Cabinet doors, drawer fronts and hinges",
                "Caulk around tubs, sinks and windows",
                "Light fixture and ceiling fan swaps on existing wiring",
                "Loose handrails, missing outlet covers, worn door stops",
            ]},
            {"title": "After the inspection", "paras": [
                "Send us the inspection report, or the list of items you agreed to repair. We'll go through it and tell you which items we can do, which need a licensed electrician, plumber or HVAC technician, and which need a roofer or other specialist. Then we price our part.",
                "When we're done, we send photos of each finished item, which you or your agent can pass on to the buyer's side.",
            ]},
            {"title": "What we won't do", "paras": [
                "We don't sign off on work as a licensed trade, and we don't cover up problems. If an item on the list points to a bigger issue, such as active water damage, we'll tell you so you can decide how to handle it.",
            ]},
            {"title": "Working with your agent", "paras": [
                "If your house is vacant or you've already moved, we can coordinate access with you or your agent. See our page for realtors for how we work with listing agents.",
            ]},
        ],
        "faq": [
            ("Can you work from an inspection report?", "Yes. Send the report or the agreed repair list, and we'll mark which items are ours and price them."),
            ("Do you give receipts and photos for the buyer?", "Yes. You get an itemized invoice and photos of the finished work."),
            ("Can you do everything on the list?", "Often most of it. Electrical panel, plumbing, HVAC and roofing items need licensed contractors, and we'll say which those are."),
            ("How fast can you finish an inspection list?", "It depends on the list and our schedule. Tell us your closing date when you send the report and we'll be honest about timing."),
        ],
        "cta_band": ("Getting ready to sell?", "Send your fix list or the inspection report, and we'll get back to you with a clear price."),
        "related": ["services/realtor-handyman-services.html", "services/flooring-installation-repair.html", "services/painting.html", "blog/handyman-list-one-visit.html"],
    },
    {
        "slug": "realtor-handyman-services", "parent": "general-repairs", "icon": "i-home",
        "name": "Handyman for realtors",
        "card": "Listing prep and inspection repairs for agents, with photo updates and invoices sent where you need them.",
        "title": "Handyman Services for Realtors in Lexington, KY",
        "seo_title": "Handyman for Realtors in Lexington, KY | Busy Beaver",
        "meta": "Handyman services for real estate agents in Lexington and Central Kentucky: listing prep, inspection repairs, vacant homes, photo updates and itemized invoices.",
        "lede": "A handyman agents can hand a list to: listing prep, inspection repairs and vacant-home fixes, with photo updates and itemized invoices for your seller.",
        "summary": "Agents need a handyman who answers the phone, shows up when the lockbox says, and sends proof when it's done. We help listing and buyer's agents around Lexington with pre-listing fix lists, inspection repair addenda and the small things that hold up closings, and we keep you and your client in the loop.",
        "sections": [
            {"title": "How we work with agents", "list": [
                "Send the list, the inspection report or photos, and the address",
                "We price the items we can do and flag those that need a licensed trade",
                "Your seller approves the estimate before work starts",
                "Access by lockbox or meeting, arranged with you",
                "Photos of the finished work, item by item",
                "Itemized invoice to the seller or to you, as arranged",
            ]},
            {"title": "Typical jobs", "paras": [
                "Most agent requests are a mix of small items: patching and painting, door and lock fixes, light fixtures, caulk, handrails, closet doors, missing hardware, and taking down TV mounts and shelves before photos. We can also assemble staging furniture and hang artwork for showings.",
            ]},
            {"title": "Vacant and out-of-town sellers", "paras": [
                "When the seller has already moved, we work from the lockbox and send photos at the end of each visit, so nobody has to drive over to check. If we find something unexpected, we message before doing extra work.",
            ]},
            {"title": "Honest about scope", "paras": [
                "Inspection lists often include items that need a licensed electrician, plumber, HVAC technician or roofer. We say which those are up front, so you can line up the right people early instead of finding out the week of closing.",
            ]},
        ],
        "faq": [
            ("Who gets the invoice?", "The seller, the agent or the brokerage, whichever you tell us. You get an estimate for approval first and an itemized invoice when the work is done."),
            ("Do you work on vacant listings?", "Yes, with lockbox access arranged through you or the seller. We send photos when we finish."),
            ("Can you help with staging?", "We can assemble furniture, hang artwork, mirrors and curtains, and mount TVs for staging. We don't supply the furniture."),
            ("Do you do inspection repair re-checks?", "We send photos of every finished item. If the buyer's inspector wants to re-inspect, the photos and invoice help."),
        ],
        "cta_band": ("Have a listing that needs work?", "Send the list or inspection report and the address, and we'll get back to you with a clear price."),
        "related": ["services/pre-sale-home-repairs.html", "property-managers.html", "services/general-repairs.html", "blog/quote-from-photos.html"],
    },
    {
        "slug": "senior-home-maintenance", "parent": "general-repairs", "icon": "i-shield",
        "name": "Senior home maintenance",
        "card": "Grab bars, handrails, brighter lights and small fixes that help older homeowners stay safe at home.",
        "title": "Home Maintenance for Seniors in Lexington, KY",
        "seo_title": "Senior Home Maintenance in Lexington, KY | Busy Beaver",
        "meta": "Home maintenance for seniors in Lexington and Central Kentucky: grab bars, handrails, lighting, trip hazards and small repairs. Family can book and get photos.",
        "lede": "Grab bars, sturdy handrails, brighter lighting, trip hazards fixed and the small repairs that pile up, for older homeowners and the families who look out for them.",
        "summary": "Staying in a house you've lived in for decades often comes with a list of things that have started to matter more: a loose stair rail, a dark hallway, a tub that's hard to get out of. Whether you're the homeowner or an adult child looking out for a parent, we make those changes carefully and patiently, and keep the family updated if you'd like.",
        "sections": [
            {"title": "Safety-minded changes", "list": [
                "Grab bars by the toilet, tub and shower, fastened into solid backing",
                "Handrails on stairs and porch steps, and loose railings tightened",
                "Brighter light fixtures and motion-sensor lights on existing wiring",
                "Lever door handles in place of round knobs",
                "Thresholds and carpet edges that catch feet fixed or secured",
                "Smoke and CO detectors replaced and tested",
            ]},
            {"title": "Everyday upkeep", "paras": [
                "Beyond the safety items, we take care of the jobs that used to be done on a ladder or on hands and knees: changing high bulbs, replacing HVAC filters, fixing drippy faucets with like-for-like parts, cleaning gutters, moving heavy furniture, and hanging pictures at a comfortable height.",
            ]},
            {"title": "For families who live away", "paras": [
                "You can send the request, approve the estimate and pay, and we'll arrange the visit with your parent. We send photos of the finished work so you can see what was done. If we notice something that concerns us, we'll tell you.",
            ]},
            {"title": "What we are and aren't", "paras": [
                "We're a handyman, not an occupational therapist or a care provider, and we don't make medical recommendations. If a therapist has recommended specific changes, send us their list and we'll work from it. Larger accessibility projects, such as ramps or walk-in shower conversions, are for a remodeling contractor.",
            ]},
        ],
        "faq": [
            ("Can I book for my parent?", "Yes. Give us your contact details and your parent's, and tell us who should approve the estimate."),
            ("Will you explain what you're doing?", "Always. We take the time to walk through the work before we start and when we finish."),
            ("Can you come regularly?", "Yes, many homeowners like a visit every few months for the list that builds up. Ask us about setting one up."),
            ("Do you install stair lifts or ramps?", "No. Those are specialist installs. We do handrails, grab bars and smaller accessibility changes."),
        ],
        "cta_band": ("Making a home safer for a parent?", "Send the list or a few photos, and we'll get back to you with a clear price."),
        "related": ["services/bathroom-accessory-installation.html", "services/general-repairs.html", "services/honey-do-list.html", "services/lights-and-fixtures.html"],
    },
]


# ---------- property managers and businesses ----------
MORE_PM = [
    {
        "slug": "retail-store-maintenance", "icon": "i-building",
        "name": "Retail store maintenance",
        "card": "Fixtures, shelving, signage, doors and wall repairs for shops, kept up around your opening hours.",
        "title": "Retail Store Maintenance in Lexington, KY",
        "seo_title": "Retail Store Maintenance in Lexington, KY | Busy Beaver",
        "meta": "Retail store maintenance in Lexington and Central Kentucky: shelving, fixtures, signage, doors, ceiling tiles and wall repairs, scheduled around your hours.",
        "lede": "Shelving, fixtures, signage, doors and wall repairs for retail stores, scheduled around your opening hours so customers see a store that looks cared for.",
        "summary": "In a shop, small problems are on display: a scuffed wall behind the register, a stained ceiling tile, a front door that drags, or a shelf that's been leaning for weeks. We look after the repair and install list for independent stores and local chains around Lexington, one work order at a time or on a regular schedule.",
        "sections": [
            {"title": "What we handle", "list": [
                "Shelving, slatwall, gridwall and display fixtures installed or adjusted",
                "Non-illuminated signs, artwork, mirrors and TVs hung",
                "Door closers, hinges, handles and thresholds adjusted or replaced",
                "Drop ceiling tiles replaced and light fixture swaps on existing wiring",
                "Drywall repairs and repainting of walls and trim",
                "Fitting room hooks, benches, mirrors and curtain rods",
            ]},
            {"title": "Working around your hours", "paras": [
                "Noise and ladders aren't great with customers in the aisles. Tell us your hours and when the store is quietest, and we'll plan the work for then wherever our schedule allows.",
            ]},
            {"title": "Work orders and invoices", "paras": [
                "Send work orders by email or through our estimate form with photos. We price each one, wait for approval, and send photos and an itemized invoice when it's done, so whoever approves spending has the paperwork.",
            ]},
            {"title": "What's for other trades", "paras": [
                "Illuminated sign wiring, new circuits, storefront glass, roof leaks and HVAC are for licensed contractors. We'll tell you if an item on your list needs one.",
            ]},
        ],
        "faq": [
            ("Do you work before or after store hours?", "Ask when you send the request. We'll try to fit around your hours and tell you honestly what's possible."),
            ("Can you handle several locations?", "Yes, within our service area. Send each location's list and we'll price them separately."),
            ("Do you install store fixtures from a planogram?", "Freestanding and wall fixtures, yes. Send the layout and the fixture list and we'll quote it."),
            ("Can you hang signage?", "Non-illuminated signs, banners and graphics on walls, yes. Lit signs need an electrician."),
            ("Do you invoice the store or the company?", "Yes. We invoice the business, the store or the property manager, whichever you tell us, with an itemized list and photos of the finished work."),
        ],
        "cta_band": ("Store repairs piling up?", "Send the list and a few photos, and we'll get back to you with a clear price."),
    },
    {
        "slug": "restaurant-maintenance", "icon": "i-building",
        "name": "Restaurant maintenance",
        "card": "Doors, closers, tables, booths, shelving, wall panels and dining room fixes for restaurants and cafés.",
        "title": "Restaurant Maintenance & Repairs in Lexington, KY",
        "seo_title": "Restaurant Maintenance & Repairs in Lexington, KY",
        "meta": "Restaurant maintenance in Lexington and Central Kentucky: doors and closers, wobbly tables, booths, shelving, wall panels and dining room repairs.",
        "lede": "Wobbly tables, sagging booths, dragging doors, loose shelving and scuffed walls fixed for restaurants and cafés, at times that don't get in the way of service.",
        "summary": "Restaurants are hard on buildings: doors swing hundreds of times a day, chairs get dragged, walls get bumped by carts and the back of house never really stops. We take care of the general repairs that keep a dining room and back of house in shape, and leave equipment, gas and plumbing to the specialists.",
        "sections": [
            {"title": "Front of house", "list": [
                "Wobbly tables leveled and table bases tightened",
                "Booth seats re-secured and loose chair joints fixed",
                "Artwork, menus boards, mirrors and TVs hung",
                "Door hinges, closers, handles and kick plates",
                "Wall repairs and repainting in dining areas and restrooms",
                "Restroom accessories, grab bars and baby-changing tables",
            ]},
            {"title": "Back of house", "list": [
                "Wire shelving and wall shelving installed or re-secured",
                "FRP wall panels and corner guards replaced in damaged spots",
                "Door sweeps and thresholds on back doors",
                "Drop ceiling tiles replaced",
            ]},
            {"title": "Before service, not during it", "paras": [
                "Tell us when you're closed or quietest. We'll plan noisy or messy work then where we can, and clean up before the doors open.",
            ]},
            {"title": "What we don't touch", "paras": [
                "Kitchen equipment, refrigeration, hoods and fire suppression, gas lines and plumbing lines are for licensed, specialist contractors. We'll tell you if something on your list is one of those.",
            ]},
        ],
        "faq": [
            ("Can you fix wobbly tables?", "Yes, by adjusting or replacing glides, tightening bases or fitting levelers. A dining room of wobbly tables is a common request."),
            ("Do you repair kitchen equipment?", "No. Equipment, refrigeration and gas appliances need a specialist technician."),
            ("Can you work early in the morning?", "Ask when you book. We'll try to fit around your service times."),
            ("Can you set up a regular maintenance visit?", "Yes. Many businesses keep a running list and have us work through it on a set schedule."),
            ("Do you invoice the restaurant?", "Yes. You get an estimate for approval first, then an itemized invoice to the business when the work is done."),
        ],
        "cta_band": ("Restaurant repairs to sort out?", "Send the list and a few photos, and we'll get back to you with a clear price."),
    },
    {
        "slug": "airbnb-property-maintenance", "icon": "i-home",
        "name": "Airbnb and short-term rental maintenance",
        "card": "Repairs between guests, setup for new listings, smart locks and photo updates for hosts who aren't nearby.",
        "title": "Airbnb & Short-Term Rental Maintenance in Lexington, KY",
        "seo_title": "Airbnb & Short-Term Rental Maintenance | Lexington",
        "meta": "Airbnb and short-term rental maintenance in Lexington and Central Kentucky: repairs between guests, new listing setup, smart locks and photo updates.",
        "lede": "Repairs between guests, setup for new listings and the upkeep that keeps reviews good, for Airbnb and VRBO hosts around Lexington, with photo updates when you're not nearby.",
        "summary": "Short-term rentals around Lexington see heavy use during Keeneland meets, UK game weekends and the Bourbon Trail season, and a broken blind or a wobbly bed frame can turn into a bad review. We help hosts set up new listings and keep them in shape between guests, with photos so you know it's done.",
        "sections": [
            {"title": "Setting up a new listing", "list": [
                "Furniture assembly for bedrooms, living areas and patios",
                "TVs mounted and devices set up",
                "Smart locks and keypad locks installed",
                "Curtains, blinds, mirrors, artwork and shelves hung",
                "Safety items: smoke and CO detectors, fire extinguisher brackets",
                "Childproofing and anchoring tall furniture",
            ]},
            {"title": "Between guests", "list": [
                "Drywall dings and scuffs patched and touched up",
                "Broken blinds, curtain rods and towel bars replaced",
                "Doors, locks and cabinet hardware fixed",
                "Furniture tightened or repaired",
                "Bulbs, filters and batteries replaced",
            ]},
            {"title": "Hosts who aren't nearby", "paras": [
                "Many hosts live out of town. Send the request with photos from your cleaner or your last guest, approve the estimate, and give us access the way you give it to guests. We send photos when we finish, and message before doing anything extra.",
            ]},
            {"title": "What we don't do", "paras": [
                "We don't clean, restock or handle guest communication. Those are best left to your cleaner and co-host. We're the repair and install side of keeping a listing running.",
            ]},
        ],
        "faq": [
            ("Can you work between same-day checkouts and check-ins?", "Sometimes. Send the checkout and check-in times when you book and we'll tell you honestly whether the job fits in the gap."),
            ("Do you install smart locks for hosts?", "Yes, on existing doors. We set up the lock and show you how to manage codes in the app."),
            ("Can my cleaner report issues to you directly?", "Yes, if you'd like. We still send the estimate to you for approval before any work."),
            ("Do you serve short-term rentals in Louisville?", "We serve Louisville by appointment and are best suited to a list of work there. See our Louisville page for details."),
        ],
        "cta_band": ("Running a short-term rental?", "Send the list and the address, and we'll get back to you with a clear price."),
    },
]


# ---------- town + service pages ----------
MORE_CITY = [
    {
        "town": "louisville-ky", "slug": "tv-mounting", "service": "tv-mounting", "icon": "s-tv",
        "name": "TV mounting in Louisville",
        "title": "TV Mounting in Louisville, KY",
        "seo_title": "TV Mounting in Louisville, KY | Busy Beaver Handyman",
        "meta": "TV mounting in Louisville, KY by appointment: large TVs, brick and plaster walls, above fireplaces. TV mounting starts at $99; travel quoted up front.",
        "lede": "TV mounting in Louisville by appointment: big screens, brick, plaster and above-fireplace installs, planned from photos so the visit is quick and clean.",
        "summary": "Louisville is a drive for us, so we schedule Louisville TV installs by appointment and plan them carefully from photos. They work best when there's more than one job: several TVs, or a TV plus shelves, mirrors or furniture assembly. Older Louisville homes in the Highlands, Crescent Hill and Old Louisville often have plaster walls and brick fireplaces, which we're used to.",
        "photos": [("images/installs/gas-fireplace-tv.webp", "TV mounted on a green wall above a white fireplace mantel"),
                   ("images/installs/wood-panel-wall-tv.webp", "TV mounted on a wood-paneled basement wall"),
                   ("images/installs/small-living-room-tv.webp", "TV mounted on a beige wall in a small living room")],
        "sections": [
            {"title": "How Louisville installs work", "list": [
                "Send photos of each wall, the TV sizes and the address",
                "We confirm the wall types, mounts and cable plan from the photos",
                "You get a clear price, including any travel, before booking",
                "We pick a date for Louisville and do the whole list in one visit",
            ]},
            {"title": "Plaster, brick and older homes", "paras": [
                "Plaster over lath is harder and more brittle than drywall and hides the studs. We find the framing carefully and drill so the plaster doesn't crack around the holes. Brick fireplaces and chimney breasts get masonry anchors in solid brick.",
            ]},
            {"title": "Make the trip count", "paras": [
                "Because of the distance, a single small TV is usually better value with a local installer. Two or more TVs, or a TV plus other jobs on your list, is where booking us makes sense. We'll tell you honestly if your job is small enough that a closer installer would serve you better.",
            ]},
        ],
        "faq": [
            ("How far do you travel in Louisville?", "Most of Louisville and Jefferson County, by appointment. Send your address and we'll confirm."),
            ("How much does TV mounting cost in Louisville?", "TV mounting starts at $99. The final price depends on the TV, the wall and the mount, plus any travel cost, and it's all in the price we send before you book."),
            ("Is there a travel charge?", "Any travel cost is included in the price we send you before you book, so there are no surprises."),
            ("Can you mount over a fireplace in an older home?", "Usually, yes. We check the wall, the heat and the viewing height from photos first."),
        ],
        "related": ["service-areas/louisville-ky/drywall-repair.html", "services/brick-tv-mounting.html", "services/fireplace-tv-mounting.html", "services/100-inch-tv-mounting.html"],
    },
    {
        "town": "richmond-ky", "slug": "tv-mounting", "service": "tv-mounting", "icon": "s-tv",
        "name": "TV mounting in Richmond",
        "title": "TV Mounting in Richmond, KY",
        "seo_title": "TV Mounting in Richmond, KY | Busy Beaver Handyman",
        "meta": "TV mounting in Richmond, KY for homes, apartments and rentals near EKU: level, into the studs, cables tidied, patching on move-out. Starts at $99.",
        "lede": "TV mounting in Richmond for homes, apartments and rentals near EKU, mounted level into the studs with the cables tidied, and taken down and patched when it's time to move.",
        "summary": "Richmond is a quick run down I-75 from Lexington. With Eastern Kentucky University in town, a lot of Richmond housing is rented: students, families and landlords who'd rather have a TV mounted properly than have tenants try it themselves. Newer neighborhoods off the bypass have plenty of living room and bedroom walls waiting for a TV too.",
        "sections": [
            {"title": "Renting? Ask first, then mount right", "paras": [
                "Most leases say something about holes in the walls. Check with your landlord before booking; many agree when the TV is mounted into studs by a handyman and the holes are patched at move-out. We can take the mount down and patch and touch up the wall when you leave.",
            ]},
            {"title": "What we mount", "list": [
                "Living room and bedroom TVs on drywall",
                "TVs above fireplaces, with a tilting mount",
                "Large screens 65 inches and up",
                "Soundbars and streaming devices under the TV",
                "Raceway to hide the cables on the wall",
            ]},
            {"title": "For Richmond landlords", "paras": [
                "Landlords sometimes have TVs mounted in furnished units or shared living rooms. We mount them into studs with hardware rated for the TV, so it's secure for every tenant after. See our Richmond rental property maintenance page for turnover work.",
            ]},
        ],
        "faq": [
            ("How much does TV mounting cost in Richmond?", "TV mounting starts at $99. The final price depends on the TV size, the wall, the mount and the cable work, and you get it before any work begins."),
            ("Can you take down a TV mount and patch the wall?", "Yes. That's a common move-out job in Richmond. We fill, sand and touch up so the wall is ready for inspection."),
            ("Do I need to buy a mount?", "You can buy your own or ask us to recommend one for your TV and wall."),
            ("Do you serve Berea too?", "Yes. Berea is just south of Richmond; see our Berea page."),
        ],
        "related": ["service-areas/richmond-ky/rental-property-maintenance.html", "services/standard-tv-mounting.html", "services/tv-wire-hiding.html", "services/move-in-move-out-repairs.html"],
    },
    {
        "town": "georgetown-ky", "slug": "furniture-assembly", "service": "furniture-assembly", "icon": "s-box",
        "name": "Furniture assembly in Georgetown",
        "title": "Furniture Assembly in Georgetown, KY",
        "seo_title": "Furniture Assembly in Georgetown, KY | Busy Beaver",
        "meta": "Furniture assembly in Georgetown, KY: beds, dressers, wardrobes, desks, home gyms and patio sets built square and anchored. Free estimates from photos.",
        "lede": "Beds, dressers, wardrobes, desks, home gym equipment and patio sets assembled in Georgetown homes, built square and anchored to the wall where they should be.",
        "summary": "Georgetown keeps growing, and new houses mean new furniture. Families moving into newer subdivisions often need a house full of boxes turned into bedrooms, an office and a patio. We work through the whole list in one visit when we can.",
        "sections": [
            {"title": "What we assemble in Georgetown", "list": [
                "Beds, bunk beds and dressers for kids' rooms",
                "Wardrobes and closet systems",
                "Desks and office chairs for home offices",
                "Treadmills, bikes and home gym equipment",
                "Patio sets, umbrellas and gazebos",
                "Bookcases, TV stands and storage units",
            ]},
            {"title": "New homes, new walls", "paras": [
                "Newer houses have drywall over wood studs, which makes anchoring tall furniture straightforward. We fasten the tip-over restraints into studs where possible, especially in kids' rooms.",
            ]},
            {"title": "One visit for the list", "paras": [
                "Moving in usually means more than furniture. While we're there, we can mount TVs, hang curtain rods and shelves, and put up mirrors, so the house feels finished sooner.",
            ]},
        ],
        "faq": [
            ("How do you price furniture assembly?", "By the pieces and how complex they are. Send the product names or a photo of the boxes, and we'll get back to you with a price."),
            ("Do you anchor dressers to the wall?", "Yes, with the restraint that comes with the furniture, unless you ask us not to."),
            ("Do you also serve Sadieville and Stamping Ground?", "Often, yes. Send your address and we'll confirm."),
        ],
        "related": ["service-areas/georgetown-ky/tv-mounting.html", "services/ikea-furniture-assembly.html", "services/exercise-equipment-assembly.html", "services/outdoor-furniture-assembly.html"],
    },
    {
        "town": "nicholasville-ky", "slug": "drywall-repair", "service": "drywall-repair", "icon": "s-drywall",
        "name": "Drywall repair in Nicholasville",
        "title": "Drywall Repair in Nicholasville, KY",
        "seo_title": "Drywall Repair in Nicholasville, KY | Busy Beaver",
        "meta": "Drywall repair in Nicholasville, KY: holes, cracks, nail pops, water-stained patches and textured ceilings, patched smooth and ready to paint.",
        "lede": "Holes, cracks, nail pops and water-damaged patches repaired in Nicholasville homes and rentals, sanded smooth and blended so the repair doesn't show once it's painted.",
        "summary": "Nicholasville has plenty of homes built in the last few decades, and with them the classic drywall problems of growing neighborhoods: nail pops and seam cracks as houses settle, doorknob holes, and patches left after a plumber or electrician opened a wall. We fix them properly, with the texture matched where there is one.",
        "sections": [
            {"title": "Drywall repairs we do", "list": [
                "Doorknob and furniture holes",
                "Nail pops and screw pops along studs",
                "Cracks at seams and above doors and windows",
                "Patches where a plumber or electrician opened the wall",
                "Water-stained areas, once the leak has been fixed",
                "Ceiling patches with texture matched",
            ]},
            {"title": "Settling cracks", "paras": [
                "Hairline cracks above doors and along seams are common in newer houses as framing dries and settles. Filling them with paint or caulk usually doesn't last. We cut out loose material, tape, and finish the joint so it holds.",
            ]},
            {"title": "Paint after the patch", "paras": [
                "A patch only disappears when it's painted. If you have the paint, we can touch up; if the wall is older or faded, painting the whole wall corner to corner gives the cleanest result. We'll tell you which makes sense for your wall.",
            ]},
        ],
        "faq": [
            ("Can you fix a water-damaged ceiling?", "Yes, once the leak is fixed and the area is dry. If the drywall is soft or sagging, we replace that section."),
            ("Do you match popcorn or knockdown texture?", "We match common textures closely. Very old popcorn ceilings can contain asbestos; if your home was built before the 1980s, have it tested before any work."),
            ("Do you work in Wilmore too?", "Often, yes. Send your address and we'll confirm."),
        ],
        "related": ["service-areas/nicholasville-ky/home-repairs.html", "services/drywall-repair.html", "services/painting.html", "blog/drywall-repair-diy-or-hire.html"],
    },
]


# ---------- topics the competitor covers that match work already listed on our service pages ----------
MORE_SERVICES += [
    {
        "slug": "faucet-toilet-repair", "parent": "general-repairs", "icon": "s-drop", "estimate": "faucets-and-toilets",
        "name": "Faucet and toilet repair",
        "card": "Running toilets, drippy faucets and worn parts fixed, and like-for-like faucet and toilet swaps.",
        "title": "Faucet & Toilet Repair in Lexington, KY",
        "seo_title": "Faucet & Toilet Repair in Lexington, KY | Busy Beaver",
        "meta": "Faucet and toilet repair in Lexington and Central Kentucky: running toilets, drips, wobbly toilets and like-for-like faucet and toilet replacement.",
        "lede": "Running toilets, drippy faucets, wobbly toilets and worn-out fixtures repaired or swapped like for like, on the plumbing that's already there.",
        "summary": "A running toilet can waste a surprising amount of water, and a drip under the sink can quietly ruin a cabinet floor. These are small repairs that don't need a plumber's emergency rate. We fix and replace faucets and toilets on existing supply and drain lines, and tell you straight away if what we find is a job for a licensed plumber.",
        "sections": [
            {"title": "What we fix and replace", "list": [
                "Running toilets: flappers, fill valves and flush handles",
                "Wobbly toilets reset on a new wax ring",
                "Whole toilets replaced like for like",
                "Dripping kitchen and bathroom faucets repaired or replaced",
                "Showerheads, handheld showers and tub spouts",
                "Supply lines and shut-off valve handles that leak at the connection",
            ]},
            {"title": "Repair or replace?", "paras": [
                "Many drips and running toilets are fixed with a few inexpensive parts. When a faucet is old, corroded or parts aren't available any more, replacing it is often better value. We'll tell you which makes sense before we start, and you choose.",
            ]},
            {"title": "What a plumber should do", "paras": [
                "We work on existing fixtures and connections. New supply or drain lines, moving a fixture, water heaters, sewer problems, leaks inside walls and anything that needs the main shut off for long are for a licensed plumber. If we open a cabinet and find one of those, we'll say so and stop there.",
            ]},
        ],
        "faq": [
            ("Do I need to buy the faucet or toilet?", "Usually, yes. Send us a photo of the sink or the toilet and we'll tell you what to look for so the new one fits."),
            ("Can you fix a toilet that rocks?", "Yes. We pull it, check the flange, set it on a new wax ring and bolt it down so it's solid."),
            ("Do you take away the old toilet?", "Yes, we can haul away the old fixture. Mention it when you book."),
            ("Is this cheaper than a plumber?", "For simple repairs and swaps it often is. For anything beyond existing fixtures, a plumber is the right call, and we'll tell you."),
        ],
        "cta_band": ("Toilet running or faucet dripping?", "Send a photo and a short description, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "services/bathroom-accessory-installation.html", "services/caulking-weatherproofing.html", "services/ceiling-water-damage-repair.html"],
    },
    {
        "slug": "garage-door-repair", "parent": "doors-and-locks", "icon": "s-garage", "estimate": "garage-doors",
        "name": "Garage door repair",
        "card": "Openers, safety sensors, weather seals, hinges and rollers fixed so the door runs smooth and seals tight.",
        "title": "Garage Door Repair in Lexington, KY",
        "seo_title": "Garage Door Repair in Lexington, KY | Busy Beaver",
        "meta": "Garage door repair in Lexington and Central Kentucky: openers, safety sensors, bottom seals, weatherstripping, hinges and rollers. Free estimates from photos.",
        "lede": "Garage doors that won't close, reverse for no reason, scrape, rattle or let in water and leaves: openers, sensors, seals, hinges and rollers fixed.",
        "summary": "A garage door is the biggest moving thing in most houses, and it's often the main way in. When it starts reversing halfway, grinding or leaving a gap at the bottom, it's worth fixing before it gets worse. We handle the common garage door repairs and opener installs for homes around Lexington.",
        "sections": [
            {"title": "What we repair", "list": [
                "Safety sensors that are misaligned or dirty, so the door reverses",
                "Garage door opener replacement and remote or keypad setup",
                "Bottom seals and side and top weatherstripping",
                "Worn hinges, rollers and loose hardware",
                "Doors that are noisy or jerky on the track",
                "Dents or damaged sections assessed for repair or replacement",
            ]},
            {"title": "Springs and cables", "paras": [
                "Spring and lift cable work isn't part of this service. Garage door springs hold a lot of stored energy, and a broken torsion or extension spring or a frayed cable should be handled by a garage door spring specialist. If we notice a spring or cable problem while we're working on the door, we'll point it out.",
            ]},
            {"title": "Openers", "paras": [
                "We replace openers where there's an existing outlet on the ceiling for it, set the travel limits and force, align the safety sensors and program remotes and keypads. Adding an outlet for an opener is an electrician's job.",
            ]},
        ],
        "faq": [
            ("Why does my garage door go down and then back up?", "Most often the safety sensors near the floor are misaligned, dirty or blocked. It can also be the opener's force or limit settings. Both are usually quick to fix."),
            ("Can you replace a garage door opener?", "Yes, where there's an existing outlet. You can buy the opener, or ask us to recommend one."),
            ("Do you replace broken springs?", "No. Spring and cable replacement isn't part of our garage door service; a garage door spring specialist should handle it. We take care of openers, sensors, seals, hinges and rollers."),
            ("Can you stop water and leaves getting under the door?", "Yes, a new bottom seal and fresh side weatherstripping usually fix it."),
        ],
        "cta_band": ("Garage door acting up?", "Send a photo or a short video of the problem, and we'll get back to you with a clear price."),
        "related": ["services/doors-and-locks.html", "services/caulking-weatherproofing.html", "services/smart-home-installation.html", "service-areas/lexington-ky/door-repair.html"],
    },
    {
        "slug": "caulking-weatherproofing", "parent": "general-repairs", "icon": "s-drop",
        "name": "Caulking and weatherproofing",
        "card": "Tubs, showers, sinks, windows and doors recaulked, and weatherstripping and door sweeps replaced.",
        "title": "Caulking & Weatherproofing in Lexington, KY",
        "seo_title": "Caulking & Weatherproofing in Lexington, KY | Busy Beaver",
        "meta": "Caulking and weatherproofing in Lexington and Central Kentucky: tubs, showers, sinks, windows and doors recaulked, weatherstripping and door sweeps replaced.",
        "lede": "Cracked, moldy or peeling caulk cut out and replaced around tubs, showers, sinks, windows and trim, and drafty doors sealed with new weatherstripping and sweeps.",
        "summary": "Caulk is a small thing that protects big things. When it cracks around a tub, water gets behind the tile; when it fails around a window, drafts and moisture get in. Kentucky's swings between humid summers and freezing winters are hard on it. We remove the old caulk properly and lay a clean, even bead that lasts.",
        "sections": [
            {"title": "What we seal", "list": [
                "Tubs, showers and tile edges",
                "Kitchen and bathroom sinks, countertops and backsplashes",
                "Interior window and door trim before painting",
                "Exterior gaps around windows, doors and trim",
                "Weatherstripping around entry doors",
                "Door sweeps and threshold seals",
            ]},
            {"title": "Out with the old caulk first", "paras": [
                "Putting new caulk over old caulk is the most common reason it fails again. We cut out and scrape away the old bead, clean the joint, let it dry, and use a caulk made for the spot: mildew-resistant silicone in wet areas, paintable caulk on trim, and exterior-grade sealant outside.",
            ]},
            {"title": "Drafty doors", "paras": [
                "If you can see daylight around an entry door, or feel a draft at the bottom, new weatherstripping and a door sweep make a noticeable difference. We also adjust the strike and hinges so the door closes firmly against the seal.",
            ]},
        ],
        "faq": [
            ("How long before I can shower?", "It depends on the caulk; many silicone caulks need about 24 hours before getting wet. We'll tell you for the product we use."),
            ("Can you get rid of black mold in caulk?", "Mold that has grown into caulk can't be cleaned out. We remove it, clean the joint and recaulk. If there's mold behind the tile or on the wall, that's a bigger job."),
            ("Do you regrout tile?", "Yes. See our grout repair page for regrouting floors, backsplashes and showers."),
            ("Do you caulk outside?", "Yes, around windows, doors and trim we can reach safely from a ladder."),
        ],
        "cta_band": ("Caulk cracked or doors drafty?", "Send a photo of the area, and we'll get back to you with a clear price."),
        "related": ["services/grout-repair.html", "services/tile-installation-repair.html", "services/faucet-toilet-repair.html", "services/window-screen-repair.html"],
    },
    {
        "slug": "window-screen-repair", "parent": "general-repairs", "icon": "i-home",
        "name": "Window and screen repair",
        "card": "Torn screens rescreened, bent frames replaced, sticking windows freed and broken locks and cranks swapped.",
        "title": "Window Screen & Window Repair in Lexington, KY",
        "seo_title": "Window Screen Repair in Lexington, KY | Busy Beaver",
        "meta": "Window screen and window repair in Lexington and Central Kentucky: torn screens rescreened, sticking windows freed, locks, cranks and balances replaced.",
        "lede": "Torn or bent window screens repaired or replaced, sticking windows freed, and broken sash locks, cranks and balances swapped so windows open, close and lock again.",
        "summary": "Windows get ignored until spring, when the first warm day shows the torn screen and the sash that won't open. Most of these fixes are small: new screen mesh, a replacement crank, a sash lock or a balance. We repair what we can and tell you honestly when the window itself needs replacing.",
        "sections": [
            {"title": "What we fix", "list": [
                "Torn window and door screens rescreened",
                "Bent screen frames rebuilt or replaced",
                "Pet-resistant screen mesh fitted where you want it",
                "Sticking or painted-shut windows freed",
                "Broken sash locks, casement cranks and handles replaced",
                "Worn window balances and tilt latches on double-hung windows",
            ]},
            {"title": "Repair or replace?", "paras": [
                "Many window problems are hardware: a crank, a lock or a balance that can be replaced. Parts for older or uncommon windows can be hard to find, so a photo of the label on the window frame or of the broken part helps us find a match. If the frame is rotted or the glass seal has failed, that's a window replacement, and we'll say so.",
            ]},
            {"title": "What we don't do", "paras": [
                "We don't replace whole windows or glass units, and we don't install new windows in new openings. For broken insulated glass, a glass company or window installer is the right call.",
            ]},
        ],
        "faq": [
            ("Can you rescreen my existing frames?", "Yes, if the frame is straight. Bent frames are usually replaced with a new frame cut to size."),
            ("Do you fix sliding patio screen doors?", "Yes: new mesh, rollers and handles, and adjusting the door so it slides properly."),
            ("My window won't stay open. Can you fix it?", "That's usually a worn balance on a double-hung window. Send a photo of the window and any label on the frame."),
            ("Do you replace broken glass?", "No. Single-pane glass and insulated glass units are best handled by a glass company."),
        ],
        "cta_band": ("Screens torn or windows sticking?", "Send a photo of the window, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "services/caulking-weatherproofing.html", "services/curtain-rod-installation.html", "blog/spring-storm-prep.html"],
    },
    {
        "slug": "cabinet-repair", "parent": "general-repairs", "icon": "i-shelf",
        "name": "Cabinet repair",
        "card": "Sagging doors, loose hinges, broken drawer slides and new hardware for kitchen and bathroom cabinets.",
        "title": "Cabinet Repair in Lexington, KY",
        "seo_title": "Kitchen Cabinet Repair in Lexington, KY | Busy Beaver",
        "meta": "Cabinet repair in Lexington and Central Kentucky: sagging doors, stripped hinges, broken drawer slides, new knobs and pulls, and soft-close upgrades.",
        "lede": "Kitchen and bathroom cabinet doors that sag or won't close, stripped hinges, broken drawer slides and tired hardware fixed, adjusted or upgraded.",
        "summary": "Cabinets take a beating: doors opened dozens of times a day, drawers overloaded with pans, and hinge screws that slowly strip out of particleboard. Most cabinet problems can be fixed without replacing anything big, and a hardware refresh can make an older kitchen feel newer for very little.",
        "sections": [
            {"title": "What we fix", "list": [
                "Doors that sag, rub or don't line up",
                "Stripped hinge screw holes repaired",
                "Hinges replaced, including soft-close upgrades",
                "Broken or sticking drawer slides replaced",
                "Drawer boxes reglued and drawer fronts reattached",
                "New knobs and pulls, with templates so every one lines up",
            ]},
            {"title": "Stripped holes in particleboard", "paras": [
                "Particleboard and MDF don't hold screws well once the hole is stripped. A longer screw only buys time. We fill and redrill the hole, or use repair plates, so the hinge holds for good.",
            ]},
            {"title": "Hardware refresh", "paras": [
                "Swapping knobs and pulls is a quick update, but crooked hardware is very noticeable. We use a drilling template so every pull sits at the same height, and fill old holes when the new pulls have different spacing.",
            ]},
        ],
        "faq": [
            ("Can you add soft-close to my cabinets?", "Often, yes, with soft-close hinges or add-on dampers, depending on the hinge type. Send a photo of an open door showing the hinge."),
            ("Do you install new cabinets?", "We can hang individual wall cabinets and install simple storage cabinets. Full kitchen installs are a job for a kitchen contractor."),
            ("Can you fix a drawer that falls out?", "Yes, usually by replacing the slides or repairing the drawer box."),
            ("Do you paint cabinets?", "Cabinet painting is a bigger project. Ask, and we'll tell you whether it's something we can quote."),
        ],
        "cta_band": ("Cabinet doors sagging?", "Send a photo of the cabinets and the problem, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "services/shelf-installation.html", "services/caulking-weatherproofing.html", "services/pre-sale-home-repairs.html"],
    },
    {
        "slug": "ceiling-water-damage-repair", "parent": "drywall-repair", "icon": "s-drywall",
        "name": "Ceiling water damage repair",
        "card": "Stained, cracked or sagging ceiling drywall cut out, replaced, textured and painted after the leak is fixed.",
        "title": "Ceiling Water Damage Repair in Lexington, KY",
        "seo_title": "Ceiling Water Damage Repair in Lexington, KY",
        "meta": "Water-damaged ceiling repair in Lexington and Central Kentucky: stains sealed, soft drywall replaced, texture matched and painted once the leak is fixed.",
        "lede": "Brown stains, bubbling paint and sagging drywall repaired once the leak above has been fixed: damaged sections replaced, texture matched and painted.",
        "summary": "A water stain on the ceiling is a reminder of a leak, even after it's fixed: a toilet upstairs, an AC drain line, an ice dam or a roof leak. Paint alone won't cover a water stain, and soft drywall won't get stronger. We repair the ceiling properly so the stain doesn't bleed through and the patch doesn't show.",
        "sections": [
            {"title": "First, the leak", "paras": [
                "We repair the ceiling after the source has been found and fixed. If you're not sure where the water came from, we can look at the obvious suspects, like the toilet, tub or AC line above. Roof leaks need a roofer, and plumbing leaks inside walls need a plumber.",
            ]},
            {"title": "How we repair it", "list": [
                "Checking the drywall is dry and solid, with a moisture meter where needed",
                "Cutting out soft, sagging or crumbling sections back to sound material",
                "Fitting new drywall, taping and finishing the seams",
                "Matching the ceiling texture: smooth, knockdown, orange peel or popcorn",
                "Sealing remaining stains with a stain-blocking primer",
                "Painting the patch, or the whole ceiling for an even finish",
            ]},
            {"title": "Popcorn ceilings and asbestos", "paras": [
                "Some popcorn ceiling texture applied before the 1980s contains asbestos. If your home is from that era, have the texture tested before any cutting or scraping. We'll ask about the age of the house when you book.",
            ]},
        ],
        "faq": [
            ("Can't I just paint over the stain?", "Regular paint lets water stains bleed through. A stain-blocking primer first is what stops it, and soft or sagging drywall needs replacing."),
            ("Will the patch show?", "Matching texture and painting the whole ceiling, edge to edge, gives the most invisible result. Painting only the patch can show on an older, faded ceiling."),
            ("Is there mold?", "If the drywall stayed wet for a long time, there can be. We'll tell you if we see signs of it; large areas of mold need a remediation company."),
            ("Will insurance cover it?", "That depends on your policy and the cause. We can give you an itemized estimate and photos to send to your insurer."),
        ],
        "cta_band": ("Water stain on the ceiling?", "Send a photo of the stain and tell us whether the leak has been fixed, and we'll get back to you with a clear price."),
        "related": ["services/drywall-replacement.html", "services/drywall-repair.html", "services/painting.html", "service-areas/lexington-ky/drywall-repair.html"],
    },
    {
        "slug": "honey-do-list", "parent": "general-repairs", "icon": "i-clipboard",
        "name": "Honey-do list help",
        "card": "One visit for the list of small jobs that's been building up: repairs, installs and odd jobs together.",
        "title": "Honey-Do List Handyman in Lexington, KY",
        "seo_title": "Honey-Do List Handyman in Lexington, KY | Busy Beaver",
        "meta": "Honey-do list help in Lexington and Central Kentucky: small repairs, installs and odd jobs done together in one visit. Send the list for a free estimate.",
        "lede": "The list on the fridge, finally done: small repairs, installs and odd jobs worked through in one visit, priced up front from your list and a few photos.",
        "summary": "Most houses have one: a list of small jobs that are each too small to call someone about, and together never seem to get done. A loose towel bar, a sticking door, a light to swap, a shelf to hang, a screen to fix. Small jobs are most of what we do, and grouping them into one visit is the best value for you.",
        "sections": [
            {"title": "How it works", "list": [
                "Write the list down, one item per line, and add photos where you can",
                "We price the list, item by item or as a whole",
                "We bring the parts we've agreed on, or you buy specific items you want",
                "We work through the list in one visit, longest jobs first",
                "Anything that needs another trade, we tell you up front",
            ]},
            {"title": "Typical items", "paras": [
                "Doors that stick or don't latch, caulk around the tub, drywall holes, light fixtures and fans, curtain rods and blinds, shelves and pictures, furniture to assemble, a TV to mount, smoke alarms to replace, cabinet hinges, screens, weatherstripping, and the odd job that doesn't fit a category.",
            ]},
            {"title": "Make the list go further", "paras": [
                "Measurements, photos and product links save time on the day. If you're buying fixtures or hardware yourself, have them in the house before the visit. Our guide to getting more done in one visit has more tips.",
            ]},
        ],
        "faq": [
            ("Is there a minimum?", "Ask when you send the list. Grouping small jobs into one visit is usually the best value."),
            ("Do you charge by the hour or by the job?", "We give you the price for your list up front, before any work starts."),
            ("Can I add things on the day?", "Yes, if there's time. We'll tell you the price for the extra item before we do it."),
            ("Can you come back regularly?", "Yes. Some customers keep a running list and book a visit every few months."),
        ],
        "cta_band": ("Got a list?", "Send it with a few photos, and we'll get back to you with a clear price."),
        "related": ["services/general-repairs.html", "blog/handyman-list-one-visit.html", "services/senior-home-maintenance.html", "services/caulking-weatherproofing.html"],
    },
]

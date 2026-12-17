# City + service pages (service-areas/<town>/<slug>.html). Original copy, written for each town.
# Each page answers what that job looks like in that town: housing stock, typical requests, scheduling.
# "service" is the main service page it supports; "related" lists other pages by path from the site root.

CITY_SERVICES = [
    {
        "town": "lexington-ky", "slug": "tv-mounting", "service": "tv-mounting", "icon": "s-tv",
        "name": "TV mounting in Lexington",
        "title": "TV Mounting in Lexington, KY",
        "seo_title": "TV Mounting in Lexington, KY | Professional Installation",
        "meta": "Professional TV mounting in Lexington, KY: drywall, brick, plaster and over the fireplace. Level, into the studs, cables tidied. TV mounting starts at $99.",
        "lede": "Professional TV mounting anywhere in Lexington: on drywall, brick, plaster or above the fireplace, mounted level into the studs with the cables tidied.",
        "summary": "TV mounting is the job we do most in Lexington. Every house is different, from 1920s homes with plaster walls near downtown to new builds in Hamburg and Masterson Station with a fireplace wall made for a TV. We plan each install around your wall, your TV and where you sit, and you get the price before we start.",
        "photos": [("images/installs/gas-fireplace-tv.webp", "TV mounted on a green wall above a white fireplace mantel"),
                   ("images/installs/large-living-room-tv.webp", "Large TV mounted on a yellow living room wall"),
                   ("images/installs/wood-panel-wall-tv.webp", "TV mounted on a wood-paneled basement wall")],
        "sections": [
            {"title": "Lexington walls we mount on", "paras": [
                "Most Lexington homes built since the 1950s have drywall over wood studs, the simplest case: we find the studs, mount level and fasten the bracket into solid wood.",
                "Older homes in neighborhoods like Chevy Chase, Ashland Park and around Transylvania often have plaster and lath. Plaster is harder and more brittle, so we drill slowly with the right bit and still anchor into the studs behind it. Brick fireplaces and basement block walls get masonry anchors rated for the TV's weight.",
            ]},
            {"title": "Above the fireplace", "paras": [
                "A lot of Lexington living rooms are built around a fireplace, and that's where people want the TV. We check the mantel depth, the heat from the firebox and the viewing angle, and often suggest a tilting or pull-down mount so the screen isn't too high. Our TV over fireplace page explains the details.",
            ]},
            {"title": "Apartments and rentals near UK", "paras": [
                "Many apartments around campus and downtown have metal studs, which need toggle hardware rated for the load instead of wood screws. Check your lease first; most landlords allow mounting, and we can patch the holes when you move out.",
            ]},
        ],
        "faq": [
            ("How much does TV mounting cost in Lexington?", "TV mounting starts at $99. The final price depends on the TV size, the wall type, the mount and how you want the cables handled, and you'll have it before we start."),
            ("Can you mount my TV the same day?", "Sometimes. Lexington is our home base, so it's where we can usually schedule soonest. Send the details and we'll offer the next open time."),
            ("Do you hide the cables?", "We tidy them neatly with paintable surface raceway. We don't cut into walls; our wire hiding page explains why."),
        ],
        "related": ["services/tv-mounting.html", "services/fireplace-tv-mounting.html", "services/large-tv-mounting.html", "services/tv-wire-hiding.html"],
    },
    {
        "town": "nicholasville-ky", "slug": "tv-mounting", "service": "tv-mounting", "icon": "s-tv",
        "name": "TV mounting in Nicholasville",
        "title": "TV Mounting in Nicholasville, KY",
        "seo_title": "TV Mounting in Nicholasville, KY | Busy Beaver Handyman",
        "meta": "TV mounting in Nicholasville and Jessamine County: living rooms, bedrooms, fireplaces and bonus rooms. Level, secure, cables tidied. Starts at $99.",
        "lede": "TV mounting in Nicholasville and around Jessamine County, from new-build living rooms and bonus rooms to fireplace walls in established neighborhoods.",
        "summary": "Nicholasville has grown quickly, and many homes here are newer builds with open living rooms, bonus rooms over the garage and fireplace walls designed with a TV in mind. That makes TV mounting one of our most common Nicholasville jobs, often paired with shelves or furniture assembly in the same visit.",
        "photos": [("images/installs/gas-fireplace-tv.webp", "Flat-screen TV mounted on a green wall above a white fireplace mantel"),
                   ("images/installs/small-living-room-tv.webp", "TV mounted on a beige wall in a small living room")],
        "sections": [
            {"title": "Typical Nicholasville installs", "list": [
                "Living room TVs on drywall over wood studs, the most common setup in newer subdivisions",
                "TVs above gas fireplaces, with a check of mantel depth and heat",
                "Bonus room and basement TVs, including corner mounts on full-motion arms",
                "Bedroom TVs above a dresser, at a comfortable height from the bed",
                "Soundbars mounted under the TV and devices tucked out of sight",
            ]},
            {"title": "Pair it with your move-in list", "paras": [
                "If you've just moved into a new home in Nicholasville or Wilmore, it usually makes sense to do the TV, curtain rods, shelves and furniture assembly in one visit. Send the whole list and we'll price it together.",
            ]},
        ],
        "faq": [
            ("How much does TV mounting cost in Nicholasville?", "TV mounting starts at $99. The final price depends on the TV size, the wall, the mount and the cable work, and you get the full price before any work begins."),
            ("Do you mount TVs in Wilmore too?", "Yes, Wilmore and the rest of Jessamine County. Include your address and we'll confirm."),
            ("What mount should I buy?", "For most living rooms, a fixed or tilting mount is simplest. A full-motion arm makes sense for a corner or when you watch from more than one spot. We can bring a mount if you don't have one."),
            ("How long does it take?", "A standard install on drywall is usually one short visit. Fireplaces, very large screens and corner mounts take longer, and we'll tell you ahead of time."),
        ],
        "related": ["services/tv-mounting.html", "services/standard-tv-mounting.html", "services/soundbar-mounting.html", "service-areas/nicholasville-ky.html"],
    },
    {
        "town": "georgetown-ky", "slug": "tv-mounting", "service": "tv-mounting", "icon": "s-tv",
        "name": "TV mounting in Georgetown",
        "title": "TV Mounting in Georgetown, KY",
        "seo_title": "TV Mounting in Georgetown, KY | Busy Beaver Handyman",
        "meta": "TV mounting in Georgetown and Scott County: new homes, fireplaces, bonus rooms and apartments. Level, into the studs, cables tidied. Starts at $99.",
        "lede": "TV mounting in Georgetown and around Scott County, from new homes off Cherry Blossom Way to older houses near downtown and Georgetown College.",
        "summary": "Georgetown's growth means a lot of new homes, and new homes mean blank walls. TV mounting is one of the first jobs people call us for after they move in. We also mount TVs in older homes near downtown, in apartments and in small offices.",
        "photos": [("images/installs/wood-panel-wall-tv.webp", "TV mounted on a wood-paneled basement wall"),
                   ("images/installs/large-living-room-tv.webp", "Large TV mounted on a yellow living room wall")],
        "sections": [
            {"title": "What Georgetown installs usually involve", "paras": [
                "Newer homes here typically have drywall over wood studs and plenty of open wall space, which makes mounting straightforward. The decisions are about height, mount type and how to handle the cables neatly.",
                "Homes closer to downtown may have plaster or older framing, and we adjust the hardware and approach for those walls.",
            ]},
            {"title": "Shift-friendly scheduling", "paras": [
                "Many Georgetown households work shifts. Send your TV size and a photo of the wall any time, and we'll work out a visit time that fits your schedule.",
            ]},
        ],
        "faq": [
            ("Can you mount a TV over a fireplace in a new Georgetown home?", "Yes. Many new homes have a fireplace wall built for a TV. We check the mantel and heat first and suggest the best height and mount."),
            ("Do you mount TVs in apartments?", "Yes. Check your lease first. Many apartments use metal studs, and we bring hardware rated for them."),
            ("How much does TV mounting cost in Georgetown?", "TV mounting starts at $99. Send the TV size, the wall type and a photo through the estimate form, or call or text us, and you get the full price before any work begins."),
        ],
        "related": ["services/tv-mounting.html", "services/fireplace-tv-mounting.html", "services/tv-wire-hiding.html", "service-areas/georgetown-ky.html"],
    },
    {
        "town": "lexington-ky", "slug": "drywall-repair", "service": "drywall-repair", "icon": "s-drywall",
        "name": "Drywall repair in Lexington",
        "title": "Drywall Repair in Lexington, KY",
        "seo_title": "Drywall Repair in Lexington, KY | Busy Beaver Handyman",
        "meta": "Drywall and plaster repair in Lexington, KY: holes, cracks, nail pops, water spots and doorknob damage patched smooth and ready for paint. Free estimates.",
        "lede": "Holes, cracks, nail pops and doorknob dents patched smooth across Lexington, in drywall and in the plaster walls of older homes.",
        "summary": "Lexington has every kind of wall: drywall in newer neighborhoods, plaster and lath in older ones, and a lot of houses that have both after decades of remodeling. Busy Beaver patches all of it, so the repair disappears once it's painted.",
        "sections": [
            {"title": "Common drywall repairs in Lexington homes", "list": [
                "Doorknob holes behind doors without a stop",
                "Holes left after moving out, removing a TV mount or taking down shelves",
                "Nail pops and seam cracks in newer homes as they settle",
                "Cracks above doors and windows",
                "Water-stained or soft spots after a leak has been fixed",
                "Corner bead dents in hallways and stairwells",
            ]},
            {"title": "Plaster in older Lexington neighborhoods", "paras": [
                "Homes in neighborhoods like Chevy Chase, Bell Court, Kenwick and around downtown often have original plaster walls. Plaster cracks differently from drywall and needs different materials to patch well. We stabilize loose areas, fill and feather the repair, and match the surface texture so it blends with the wall around it.",
            ]},
            {"title": "Ready for paint, or painted", "paras": [
                "We can leave the repair primed and ready for your paint, or paint it ourselves. If you have leftover paint from the original job, have it handy; otherwise we can match the color as closely as possible.",
            ]},
        ],
        "faq": [
            ("Can you match the texture on my walls?", "Yes, most common textures, including smooth, light orange peel and knockdown. Plaster walls get a finish that matches the surrounding surface."),
            ("Do you fix water damage?", "We repair the wall after the leak is fixed and the area is dry. If the source of the water hasn't been found, have that checked first."),
            ("How long before I can paint?", "Small patches can often be painted the same day. Larger repairs may need more drying time between coats, and we'll tell you what to expect."),
        ],
        "related": ["services/drywall-repair.html", "services/painting.html", "service-areas/lexington-ky/interior-painting.html", "blog/drywall-repair-diy-or-hire.html"],
    },
    {
        "town": "louisville-ky", "slug": "drywall-repair", "service": "drywall-repair", "icon": "s-drywall",
        "name": "Drywall repair in Louisville",
        "title": "Drywall & Plaster Repair in Louisville, KY",
        "seo_title": "Drywall Repair in Louisville, KY | Busy Beaver Handyman",
        "meta": "Drywall and plaster repair in Louisville, KY by appointment: holes, cracks and older plaster walls patched to blend in. Send photos for a free estimate.",
        "lede": "Drywall and plaster repair in Louisville by appointment, with extra care for the older plaster walls in neighborhoods like the Highlands and Crescent Hill.",
        "summary": "Louisville is a longer drive from our Lexington base, so we book Louisville drywall and plaster work by appointment, usually as part of a bigger list. It's a good fit for older homes that need several walls patched, or a move-out list that needs finishing before a sale or a new tenant.",
        "sections": [
            {"title": "Older Louisville homes, older walls", "paras": [
                "Many houses in the Highlands, Crescent Hill, Germantown and Old Louisville were built with plaster over wood lath. Over time, plaster cracks along stress lines, loses its grip on the lath and gets patched again and again with mismatched materials.",
                "We repair plaster with materials suited to it, re-secure loose areas where needed and feather the patch into the surrounding wall, so the repair holds and doesn't show through paint.",
            ]},
            {"title": "Drywall in newer homes", "paras": [
                "In the East End and suburbs, most walls are drywall. Typical requests are doorknob holes, holes from moved shelves and TV mounts, nail pops and settling cracks along seams.",
            ]},
            {"title": "How to book a Louisville visit", "paras": [
                "Send your list and photos of each damaged area. We'll quote it all at once and tell you honestly when we can schedule it. Adding other small jobs to the same visit, like hanging shelves or mounting a TV, makes the trip more worthwhile for you.",
            ]},
        ],
        "faq": [
            ("Is there a minimum job size in Louisville?", "A single small patch usually isn't worth the drive on its own. Send everything on your list and we'll quote it together, or tell you if it isn't a fit."),
            ("Can you match old plaster walls?", "Yes. We match the surface so the patch blends in once painted."),
            ("Do you paint after the repair?", "We can leave the repair primed for your paint or paint it ourselves. Tell us which you prefer when you send the request."),
        ],
        "related": ["services/drywall-repair.html", "service-areas/louisville-ky.html", "services/painting.html", "blog/drywall-repair-diy-or-hire.html"],
    },
    {
        "town": "lexington-ky", "slug": "furniture-assembly", "service": "furniture-assembly", "icon": "s-box",
        "name": "Furniture assembly in Lexington",
        "title": "Furniture Assembly in Lexington, KY",
        "seo_title": "Furniture Assembly in Lexington, KY | Busy Beaver Handyman",
        "meta": "Furniture assembly in Lexington, KY: beds, dressers, desks, shelving and outdoor furniture built square and anchored to the wall. Free estimates.",
        "lede": "Beds, dressers, desks, bookcases, cribs and outdoor furniture assembled in your home in Lexington, built square and anchored where it should be.",
        "summary": "Flat-pack furniture takes longer than the box says, and a dresser that isn't anchored is a tipping risk. Busy Beaver assembles furniture in homes, apartments, dorm-style rentals and offices across Lexington, and anchors tall pieces to the wall as part of the job.",
        "sections": [
            {"title": "What we assemble", "list": [
                "Bed frames, bunk beds and cribs",
                "Dressers, nightstands and wardrobes",
                "Desks, office chairs and filing cabinets",
                "Bookcases, shelving units and entertainment centers",
                "Patio furniture and grills",
                "Exercise equipment and kids' play furniture",
            ]},
            {"title": "Tall furniture gets anchored", "paras": [
                "Dressers, bookcases and wardrobes can tip if a child climbs them or a drawer is pulled out too far. We secure tall pieces to the wall with the included anchor kit or a stronger one if needed. Our guide on anchoring tall furniture explains why.",
            ]},
            {"title": "Move-in days around Lexington", "paras": [
                "August and the weeks after closings are our busiest assembly times, especially around UK and in new neighborhoods on the edges of town. If you're moving, book early and send a list of the pieces with links or photos of the boxes.",
            ]},
        ],
        "faq": [
            ("Do you take the boxes away?", "We break down and stack the packaging so it's easy to recycle. Hauling it away can be added; ask when you book."),
            ("Can you assemble furniture from any store?", "Yes. IKEA, Wayfair, Amazon, Target and others. Send the product names or links so we can estimate the time."),
            ("What if a part is missing?", "We check the parts before we start. If something is missing, we'll help you order it and finish once it arrives."),
        ],
        "related": ["services/furniture-assembly.html", "blog/anchor-tall-furniture.html", "services/shelf-installation.html", "service-areas/lexington-ky.html"],
    },
    {
        "town": "lexington-ky", "slug": "door-repair", "service": "doors-and-locks", "icon": "s-door",
        "name": "Door repair in Lexington",
        "title": "Door Repair & Installation in Lexington, KY",
        "seo_title": "Door Repair in Lexington, KY | Busy Beaver Handyman",
        "meta": "Door repair and installation in Lexington, KY: sticking doors, latches, hinges, interior door replacement, handles and deadbolts. Free estimates.",
        "lede": "Doors that stick, rub, won't latch or swing open on their own, fixed across Lexington. Interior doors, handles, deadbolts and hardware installed.",
        "summary": "Lexington's humid summers and dry winters make wood doors swell and shrink, and older houses settle over time. The result is doors that stick in July, rattle in January or won't latch at all. Busy Beaver fixes the cause, not just the symptom.",
        "sections": [
            {"title": "Door problems we fix", "list": [
                "Doors that stick or rub at the top or side",
                "Latches that don't catch, and strike plates that need moving",
                "Loose or sagging hinges",
                "Doors that swing open or closed on their own",
                "Sliding closet and bypass doors that jump the track",
                "Worn weatherstripping and door sweeps on exterior doors",
            ]},
            {"title": "Installation and hardware", "paras": [
                "We replace interior doors (pre-hung or slab, where the frame is sound), install new handles, levers and deadbolts, and swap out lock sets when you need old keys to stop working. If you're updating hardware throughout a house, we can do every door in one visit.",
            ]},
            {"title": "Older Lexington homes", "paras": [
                "In older neighborhoods, doors are often original solid wood and frames have shifted over the decades. We adjust, shim and plane where needed, and keep as much of the original door and trim as we can.",
            ]},
        ],
        "faq": [
            ("Can you change my locks after I move in?", "Yes. We install new lock sets and deadbolts so old keys no longer work. Tell us how many doors and whether you want them keyed alike."),
            ("Do you install exterior doors?", "We handle many exterior door repairs and hardware. For a full exterior door replacement, send photos and measurements and we'll tell you if it's a fit for us."),
            ("Why does my door only stick in summer?", "Humidity makes wood swell. Tightening hinges or a light planing usually fixes it, and sealing the edge afterward keeps moisture out."),
        ],
        "related": ["services/doors-and-locks.html", "services/general-repairs.html", "service-areas/lexington-ky.html", "property-managers/door-hardware-repairs.html"],
    },
    {
        "town": "lexington-ky", "slug": "interior-painting", "service": "painting", "icon": "s-paint",
        "name": "Interior painting in Lexington",
        "title": "Interior Painting in Lexington, KY",
        "seo_title": "Interior Painting in Lexington, KY | Busy Beaver Handyman",
        "meta": "Interior painting in Lexington, KY: single rooms, accent walls, trim, doors and touch-ups after repairs. Clean lines and tidy work. Free estimates.",
        "lede": "Single rooms, accent walls, trim, doors and touch-ups after repairs, painted with clean lines across Lexington.",
        "summary": "Not every paint job needs a painting crew. A bedroom before a new baby, a hallway scuffed by years of traffic, trim that's yellowed or the patches left after a move are all handyman-sized painting jobs. Busy Beaver handles that kind of interior painting in homes and rentals across Lexington.",
        "sections": [
            {"title": "Painting jobs we take", "list": [
                "One or two rooms, walls and ceilings",
                "Accent walls",
                "Baseboards, door and window trim",
                "Interior doors",
                "Touch-ups after drywall repairs",
                "Rental turnover painting between tenants",
            ]},
            {"title": "Prep is most of the job", "paras": [
                "Good paint work starts with filling nail holes, patching dents, sanding glossy trim and protecting floors and furniture. We do that before we open a can, and we cut in by hand for clean lines at the ceiling and trim.",
            ]},
            {"title": "Older Lexington homes", "paras": [
                "In homes built before 1978, older layers of paint may contain lead. If your project involves sanding or scraping old paint in an older home, mention it when you send the request and we'll talk through the safest approach.",
            ]},
        ],
        "faq": [
            ("Do you supply the paint?", "Either way works. You can pick and buy your paint, or tell us the color and brand and we'll include it in the estimate."),
            ("Do you paint whole houses?", "We focus on rooms, trim and touch-ups. For a whole-house repaint, a dedicated painting crew is usually the better value, and we'll tell you so."),
            ("Can you paint after patching walls?", "Yes. Drywall repair and painting are often done in the same visit."),
        ],
        "related": ["services/painting.html", "services/drywall-repair.html", "service-areas/lexington-ky/drywall-repair.html", "property-managers/drywall-repairs-painting.html"],
    },
    {
        "town": "nicholasville-ky", "slug": "home-repairs", "service": "general-repairs", "icon": "s-wrench",
        "name": "Home repairs in Nicholasville",
        "title": "Home Repairs in Nicholasville, KY",
        "seo_title": "Home Repairs in Nicholasville, KY | Home Repair Services",
        "meta": "Home repair services in Nicholasville, KY: small repairs, drywall, doors, fixtures, railings and the rest of your list in one visit. Free estimates.",
        "lede": "Small home repairs in Nicholasville and Jessamine County, from loose railings and sticking doors to drywall patches and fixture swaps, handled in one visit.",
        "summary": "Most homes have a list: a cabinet door that hangs crooked, a towel bar that pulled out of the wall, a gate that won't latch, a nail pop over the stairs. None of it is big enough for a contractor, and all of it is easy to put off. In Nicholasville, that list is a lot of what we do.",
        "sections": [
            {"title": "Repairs we handle in Nicholasville homes", "list": [
                "Loose railings and banisters tightened or re-anchored",
                "Sticking or drifting doors adjusted, latches and hinges fixed",
                "Drywall patches, nail pops and settling cracks",
                "Towel bars, toilet paper holders and bathroom hardware re-secured",
                "Cabinet doors and drawers aligned, hinges and slides replaced",
                "Caulking around tubs, sinks and windows redone",
                "Light fixtures and ceiling fans swapped on existing wiring",
            ]},
            {"title": "Newer homes, early repairs", "paras": [
                "Many Nicholasville homes are newer, and the first few years bring a predictable set of repairs as the house settles: nail pops, seam cracks, doors that rub and trim that separates. We fix them neatly so you don't have to wait on a builder.",
            ]},
            {"title": "Send the whole list", "paras": [
                "A visit goes furthest when it covers several jobs. Write down everything, snap a photo of each item and send it through the estimate form. You'll get one clear price for the lot.",
            ]},
        ],
        "faq": [
            ("Is my job too small?", "Probably not. Small repairs are exactly what we do, and grouping a few makes the visit good value."),
            ("Do you fix plumbing leaks?", "We handle simple fixture swaps like faucets and toilet parts on existing lines. Leaks inside walls or new plumbing lines are work for a licensed plumber."),
            ("Do you work in Wilmore?", "Yes, Wilmore and the rest of Jessamine County."),
        ],
        "related": ["services/general-repairs.html", "service-areas/nicholasville-ky.html", "service-areas/nicholasville-ky/tv-mounting.html", "blog/handyman-list-one-visit.html"],
    },
    {
        "town": "lexington-ky", "slug": "property-maintenance", "service": "general-repairs", "icon": "i-building",
        "name": "Property maintenance in Lexington",
        "title": "Property Maintenance in Lexington, KY",
        "seo_title": "Property Maintenance in Lexington, KY | Busy Beaver",
        "meta": "Rental and apartment property maintenance in Lexington, KY: turnovers, work orders, repairs and preventive upkeep for landlords and property managers.",
        "lede": "Rental property maintenance for Lexington landlords and property managers: turnovers, work orders, repairs and preventive upkeep, with clear quotes.",
        "summary": "Lexington has a large rental market, from houses and duplexes near UK to apartment communities and single-family rentals across the city. Busy Beaver helps landlords and property managers keep units rent-ready and tenants happy, with clear pricing and photos when the work is done.",
        "sections": [
            {"title": "What we handle for Lexington rentals", "list": [
                "Turnover make-ready: patching, touch-up paint, hardware, fixtures and cleaning up the punch list",
                "Work orders from tenants: doors, locks, drywall, fixtures, cabinets and more",
                "Lock changes between tenants",
                "Preventive maintenance: caulking, weatherstripping, gutters and safety checks",
                "Junk removal from units and garages after move-out",
            ]},
            {"title": "Around the university", "paras": [
                "Student rentals near UK turn over on a tight summer schedule. Sending turnover lists early, with photos, lets us plan visits before move-in day.",
            ]},
            {"title": "How we work with property managers", "paras": [
                "Send work orders the way you already write them. We confirm the scope and price before starting, coordinate access with you or the tenant, and send photos when the job is done. Nothing extra is done without your approval.",
            ]},
        ],
        "faq": [
            ("Do you work with small landlords, or only management companies?", "Both. Whether you own one rental or manage many units, we price each job clearly."),
            ("Can you meet tenants for access?", "Yes, we coordinate with tenants directly if you'd like, or with you or your office."),
            ("Do you send photos?", "Yes. You get photos of the finished work, which helps with records and deposits."),
        ],
        "related": ["property-managers.html", "property-managers/rental-turnovers.html", "property-managers/maintenance-work-orders.html", "blog/rental-turnover-checklist.html"],
    },
    {
        "town": "richmond-ky", "slug": "rental-property-maintenance", "service": "general-repairs", "icon": "i-building",
        "name": "Rental property maintenance in Richmond",
        "title": "Rental Property Maintenance in Richmond, KY",
        "seo_title": "Rental Property Maintenance in Richmond, KY | Busy Beaver",
        "meta": "Rental and apartment maintenance in Richmond, KY for landlords near EKU: turnovers, repairs, painting, locks and junk removal between tenants.",
        "lede": "Turnovers, repairs, painting and lock changes for rental homes and apartments in Richmond, especially around Eastern Kentucky University.",
        "summary": "With Eastern Kentucky University in town, Richmond has a big rental market and a busy turnover season. Busy Beaver helps landlords and property managers get units ready between tenants and keep up with repairs during the lease.",
        "sections": [
            {"title": "A typical Richmond turnover", "list": [
                "Patching nail holes, dents and doorknob damage",
                "Touch-up or full-room painting",
                "Replacing broken blinds, towel bars and cabinet hardware",
                "New lock sets so previous keys no longer work",
                "Fixing doors that stick or don't latch",
                "Hauling away furniture and junk left behind",
            ]},
            {"title": "Plan around the school year", "paras": [
                "Most leases near campus end in late spring or summer. Getting your list to us early helps us schedule your units before new tenants arrive. Photos of each room make the quote quicker and more accurate.",
            ]},
            {"title": "During the lease", "paras": [
                "Tenant work orders, like a loose railing, a broken closet door or a fixture that stopped working, can be sent the same way. We confirm the price with you before doing anything.",
            ]},
        ],
        "faq": [
            ("Do you serve Berea rentals as well?", "Yes. We work in Berea too, and can often group Richmond and Berea units into the same trip."),
            ("Can you handle several units at once?", "Yes. Send the list for each unit and we'll quote them together."),
            ("Do you clean units?", "We focus on repairs, painting and hauling. Deep cleaning is best left to a cleaning service."),
        ],
        "related": ["property-managers/rental-turnovers.html", "service-areas/richmond-ky.html", "property-managers.html", "blog/rental-turnover-checklist.html"],
    },
]

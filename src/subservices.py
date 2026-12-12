# Detail pages behind the TV Mounting job-type cards (services/<slug>.html).
# Plain, practical text for someone reading carefully before booking.
# "price" is optional: when set (e.g. "Standard installs start at $___"), it shows in the summary box.

MOUNT_TEXT = [
    "No. Most people already have one, often in the box with the TV or bought alongside it. If yours is rated for your screen's size and weight, we'll use it.",
    "If you don't have one, or you're not sure which kind to buy, we can bring a mount rated for your TV and include it in your estimate. For most living rooms a fixed or tilting mount is the simplest and least expensive choice. A full-motion arm makes sense in a corner or when you watch from more than one spot.",
]

WALLS = [
    "Drywall over wood studs, the most common wall in Lexington homes",
    "Metal studs, common in apartments and newer buildings, using toggle hardware rated for the load",
    "Drywall over concrete or block, common in basements",
    "Brick, using masonry anchors",
    "Stone, with the anchor points chosen carefully",
    "Plaster and lath, found in older homes",
]
WALLS_NOTE = "Brick, stone and plaster take longer and need different hardware. If that changes the price, you'll hear it before we start, never after."

SUBSERVICES = [
    {
        "slug": "standard-tv-mounting", "parent": "tv-mounting", "icon": "s-tv",
        "name": "Standard TV mounting",
        "card": "Living room and bedroom TVs mounted level and fastened into the studs. Fixed or tilting mounts on most walls.",
        "title": "Standard TV Mounting in Lexington, KY",
        "lede": "Living room and bedroom TVs mounted level, fastened into the studs and tested before we leave. You get a clear price before any work begins.",
        "summary": "Busy Beaver mounts TVs in houses, apartments and rentals across Lexington and the towns nearby. A standard install covers most TVs on a regular wall with a fixed or tilting mount. The final price depends on the TV size, the type of wall, whether you already have a mount and how you'd like the cables handled.",
        "price": "TV mounting starts at $99. You get the full price before any work begins.",
        "included_title": "What is included in a standard install",
        "included_intro": "Every standard install includes the same careful steps. Nothing is left for you to finish.",
        "included": [
            "Finding and marking the studs, so the mount carries the weight properly",
            "Mounting the bracket level and square, checked with a level, not by eye",
            "Hanging the TV and making sure it's seated securely on the mount",
            "Turning the TV on and checking the picture before we leave",
            "Tidying the cables neatly down the wall",
            "Taking away the packaging and leaving the floor as we found it",
        ],
        "mount": True, "walls": True,
        "steps": [
            ("You send the details.", "The TV size, the type of wall and a photo of the wall if you can. That's usually enough for a clear price."),
            ("We send your price.", "It includes everything we talked about, so there are no surprises at the end of the job."),
            ("We pick a time.", "Same-day scheduling is often available. We'll confirm a time that works for you."),
            ("We install.", "A standard install on drywall is usually one short visit. Bigger screens, harder walls or hidden wiring take longer, and we'll tell you that ahead of time."),
        ],
        "ready": [
            "The TV out of its box, if you can do it safely. If not, we'll do it.",
            "The mount out of its box, if you already have one",
            "A rough idea of the height you'd like. We'll help you decide.",
            "Heavy furniture moved a couple of feet away from the wall",
            "Any device you want connected, like a soundbar or streaming box",
            "Pets settled in another room while we drill",
        ],
        "faq": [
            ("How high should my TV be?", "A good starting point is the middle of the screen close to eye level when you're sitting down, usually around 42 inches from the floor. We'll hold the mount up so you can see the height before we drill."),
            ("Will mounting damage my wall?", "We make a few small holes for the mount screws, plus one or two for cables if you choose that. If you move later, we can take the TV down and patch the holes."),
            ("Do I need to be home?", "Yes, please. Someone should be there to choose the final height and check the picture before we leave."),
            ("Can you mount a TV in an apartment or rental?", "Yes. Check your lease or ask your landlord first. Most allow it, and many apartments have metal studs, which we use special hardware for."),
            ("What if my TV is really big?", "Very large or heavy screens get extra planning and stronger hardware. See Large TV mounting for the details."),
            ("How do I get a price?", "Send us the TV size, the wall type and a photo of the wall through the estimate form, or call or text us."),
        ],
        "related": ["large-tv-mounting", "fireplace-tv-mounting", "tv-wire-hiding", "soundbar-mounting"],
    },
    {
        "slug": "large-tv-mounting", "parent": "tv-mounting", "icon": "i-tv-large",
        "name": "Large TV mounting",
        "card": "Big screens from 65 to 85 inches and beyond, mounted with hardware rated for the weight so they stay put.",
        "title": "Large TV Mounting in Lexington, KY",
        "lede": "Screens 65 inches and up need stronger hardware and careful handling. We mount big TVs level, secure and rated for the weight.",
        "summary": "We mount 65 inch screens and larger using mounts and hardware rated for your TV's weight, fastened into solid framing and checked for level with the TV on the wall. This page explains what changes with a big screen, so you know what to expect before we arrive.",
        "sections": [
            {"title": "Why big screens get their own quote", "paras": [
                "An 85 inch TV is not just a stretched 55 inch. Several things change together: the panel often weighs twice as much or more, the mount has to be wide enough to reach solid framing, and any tilt is far easier to see across a screen that size.",
                "A large panel is also easy to damage if it is twisted or pressed in the middle while it is being lifted. That is why we plan the lift before we start, and why a big install takes longer than a standard one.",
            ]},
            {"title": "Weight matters more than screen size", "paras": [
                "Mount boxes are labelled by screen size, but the number that really counts is the weight rating. A mount sold for \"up to 85 inches\" can still be too weak for a particular heavy 85 inch model.",
                "Before anything goes on the wall, we compare the mount's rating with your TV's actual weight. If the mount you bought is not rated for your TV, we tell you plainly instead of putting it up and hoping.",
            ]},
            {"title": "VESA, explained quickly", "paras": [
                "VESA is the pattern of the four screw holes on the back of your TV, measured in millimetres, for example 400 x 400. The mount has to match that pattern or come with an adapter. Big TVs often use wider patterns such as 600 x 400 or 800 x 400, so the mount plate and the position of the studs in your wall have to be planned together.",
            ]},
            {"title": "Can your wall hold it?", "intro": "Most walls can, when the right hardware is used.", "list": [
                "Drywall over wood studs holds a large TV well when the mount is fastened into two studs",
                "Metal studs need heavy duty toggle bolts rated for the load",
                "Brick and block are very strong and use masonry anchors",
                "Stone works too, but the anchor points are chosen around the stones rather than on a neat grid",
                "If the studs are in an awkward spot, a mount with a wider plate usually solves it",
            ], "after": [
                "If a wall really is not suitable for a heavy TV, we will tell you before we drill, not leave you with something we are not confident in.",
            ]},
            {"title": "How high a large TV should go", "paras": [
                "The most common mistake with a big screen is hanging it too high. A large TV is tall, so if you put it where a small TV used to be, the middle of the picture ends up well above your eyes and you watch with your head tipped back.",
                "A good starting point is to have the centre of the screen close to your eye level when you sit on the couch. For most living rooms that puts a big TV lower on the wall than people expect. We check the height with you before the bracket goes up.",
            ]},
            {"title": "Do you need a full motion mount?", "paras": [
                "Full motion mounts are popular for big TVs, but often they are not needed. They cost more, stick out further from the wall, and with a very heavy screen the arm has to be strong enough not to sag over time.",
                "If you watch from one couch facing the TV, a fixed or tilting mount looks cleaner and sits closer to the wall. A full motion mount makes sense when you watch from two very different spots, or need to reach the back of the TV often.",
            ]},
        ],
        "faq": [
            ("Can you mount an 85 inch TV?", "Yes. We check its weight against the mount, fasten into solid framing and plan the lift so the screen is not twisted or pressed in the middle."),
            ("Can you mount a 98 or 100 inch TV?", "Often, yes. Screens this size are very heavy, so send us the model number and a photo of the wall first. We will check the mount and the wall before we give you a price."),
            ("Does a large TV cost more to mount?", "Usually a little, because it takes more time and care. The price depends on the size and weight, the wall and the mount. You get the full price before any work begins."),
            ("Can you bring the mount for a large TV?", "Yes. If you do not have one, we can bring a mount rated for your TV's weight and include it in your price. If you already bought one, we check that it is rated for your TV."),
            ("What should I send you before booking?", "The TV size and model number, a photo of the wall, and the mount if you already have one. That is enough for us to give you a price."),
        ],
        "cta_band": ("Ready to get your big TV on the wall?", "Send us the TV size and a photo of the wall, and we will send you a price before any work begins."),
        "related": ["standard-tv-mounting", "fireplace-tv-mounting", "tv-wire-hiding", "soundbar-mounting"],
    },
    {
        "slug": "fireplace-tv-mounting", "parent": "tv-mounting", "icon": "i-fireplace",
        "name": "Mantel mounting",
        "card": "Above-fireplace installs with a tilting mount, so the screen angles down toward the couch instead of up at the ceiling.",
        "title": "TV Mounting Above a Fireplace in Lexington, KY",
        "lede": "Above-fireplace installs planned for the viewing angle, the heat and the wall behind the mantel, so the picture looks right from the couch.",
        "summary": "Above the fireplace is a popular spot, but it's higher than a TV usually sits and the wall can be brick, stone or drywall over masonry. Before drilling, we check the mantel height, how far you sit from the screen, what the wall is made of and how warm it gets above the firebox. Then we recommend the right mount and the cleanest way to handle the cables.",
        "included_title": "What is included in a fireplace install",
        "included_intro": "A fireplace install needs more planning than a regular wall. Here's what we do.",
        "included": [
            "Checking the mantel height and your seating distance to set the best height",
            "Finding out what the wall is made of behind the mantel",
            "Checking how warm the wall gets above the firebox",
            "Recommending a fixed, tilting or pull-down mount for the angle",
            "Mounting level into studs or with masonry anchors",
            "Cables run in a slim paintable channel down the wall or around the mantel",
            "Testing the TV and cleaning up",
        ],
        "mount": True, "walls": True,
        "steps": [
            ("You send the details.", "A photo of the fireplace and the wall above it, the TV size and where the nearest outlet is."),
            ("We send your price.", "We'll mention anything special, like brick or stone, before you book."),
            ("We pick a time.", "Same-day scheduling is often available. Please don't use the fireplace for a few hours before we come."),
            ("We install.", "We check the height with you, mount the bracket, hang the TV and handle the cables."),
        ],
        "ready": [
            "The fireplace off and cool for a few hours before we arrive",
            "The mantel cleared of decorations",
            "The TV and the mount, if you already have one",
            "A rough idea of where you want the cables to go",
        ],
        "faq": [
            ("Is it safe to put a TV above a fireplace?", "Often, yes. Heat is the main concern. We check how warm the wall gets above the firebox. If it gets too hot, we'll tell you honestly and suggest another spot. It's also worth checking what your TV's maker says about heat."),
            ("Won't the TV be too high?", "It sits higher than usual, so a tilting mount angles the screen down toward you. For a very high mantel, a pull-down mount can bring the TV down to eye level when you're watching."),
            ("Can you hide the wires in a brick or stone wall?", "We don't cut into walls or masonry. We use a slim channel that can be painted to match, or run the cables around the side of the mantel."),
            ("Does it matter if it's a gas or wood fireplace?", "Both can work. Wood fireplaces often send more heat and smoke up the wall, so we look at that wall closely."),
            ("Can you mount into stone?", "Yes, with masonry anchors placed carefully in solid stone or mortar joints. Stone takes longer, and we'll tell you if it changes the price before we start."),
        ],
        "related": ["standard-tv-mounting", "large-tv-mounting", "tv-wire-hiding", "soundbar-mounting"],
    },
    {
        "slug": "tv-wire-hiding", "parent": "tv-mounting", "icon": "i-cable",
        "name": "Wire hiding",
        "card": "Cables run in a slim channel on the wall that can be painted to match. No loose cords hanging down.",
        "title": "TV Wire Hiding in Lexington, KY",
        "lede": "No more loose cords under the TV. We run the cables in a slim channel on the wall that can be painted to blend in.",
        "summary": "We hide TV cables with surface raceway: a slim channel fixed to the wall that carries the cables from the TV down to your equipment. Painted the same colour as the wall, it all but disappears. We do not cut into walls to run cables inside them, and this page explains why, so there are no surprises on the day.",
        "sections": [
            {"title": "What we do", "paras": [
                "Raceway is a plastic channel, usually about an inch wide, that is fixed to the wall and snaps shut over the cables. Run straight, with clean joints at the corners and painted to match, it looks like part of the wall rather than a bundle of wires.",
            ], "list": [
                "All the cables gathered and run together instead of hanging loose",
                "The channel cut to length and run straight down to your equipment",
                "Neat joints at the corners instead of a bent channel",
                "Painted to match your wall if you like, using your wall paint",
                "HDMI, power, soundbar and streaming device cables handled in one run",
            ]},
            {"title": "What we do not do, and why", "paras": [
                "We do not open up drywall to run cables inside the wall.",
                "Doing that properly means cutting the wall, using cable rated to sit inside a wall, fitting a recessed outlet behind the TV, working around fire blocks and insulation, and then patching and painting. On a wall shared with a bathroom or kitchen there can also be pipes you cannot see.",
                "That is a different trade from TV mounting, and we would rather be clear about it than do it halfway. If you specifically want the cables inside the wall, an electrician or a low voltage installer is the right person to call.",
            ]},
            {"title": "Most homes do not need in-wall wiring", "paras": [
                "A painted channel on a matching wall is much less noticeable than most people expect. From the couch, it mostly blends in. What really catches the eye is a black cable hanging down a light wall, and that is exactly what this fixes.",
                "It is also easy to undo. Nothing is cut, so if you move the TV, repaint or move out, the wall goes back to normal with very little work.",
            ]},
            {"title": "Brick, stone and masonry", "paras": [
                "Raceway works on masonry too, fixed with the right anchors. On brick and stone it is often the better choice, because cutting a channel into masonry is a big, dusty job that cannot be undone.",
            ]},
            {"title": "What it costs", "paras": [
                "Tidying and bundling the cables neatly is part of every TV install. A full raceway run is priced with the job, depending on how long the run is and what the wall is made of, and you get the price before we start.",
                "Painting the channel is simple if you have the wall paint. If you do not, white raceway usually looks fine on a light wall.",
            ]},
        ],
        "faq": [
            ("Can you hide the wires inside the wall?", "We don't cut into walls to run cables inside them. We use a slim channel on the wall that can be painted to match. If you want in-wall wiring, an electrician or low voltage installer is the right call."),
            ("Will the channel be noticeable?", "Much less than you might think. Painted the same colour as the wall, it mostly disappears from where you sit."),
            ("Can you paint it?", "Yes, if you have the wall paint. Let us know when you book. Without paint, white raceway usually looks fine on a light wall."),
            ("I rent. Is this OK?", "Yes. Nothing is cut into the wall, so it is a good fit for renters and easy to remove when you move out."),
            ("Can you do this for a TV that's already mounted?", "Yes. We can tidy and hide the cables for a TV that you or someone else already mounted."),
        ],
        "cta_band": ("Ready to get rid of loose cables?", "Send us a photo of the TV wall and tell us which devices you use, and we will send you a price before any work begins."),
        "related": ["standard-tv-mounting", "fireplace-tv-mounting", "soundbar-mounting", "large-tv-mounting"],
    },
    {
        "slug": "soundbar-mounting", "parent": "tv-mounting", "icon": "i-soundbar",
        "name": "Soundbar mounting",
        "card": "Soundbars mounted right under the TV for a finished look and clearer sound where you sit.",
        "title": "Soundbar Mounting & TV Device Setup in Lexington, KY",
        "lede": "Soundbars mounted under the screen, and streaming boxes and consoles tucked out of sight, connected and working.",
        "summary": "A soundbar looks best mounted just under the TV, centered and level. Small devices like streaming sticks and boxes can often hide behind the TV. We mount the soundbar, place your devices, connect the cables and make sure the picture and sound work together.",
        "included_title": "What is included",
        "included_intro": "Done on its own or together with your TV install.",
        "included": [
            "Mounting the soundbar centered and level under the TV",
            "Placing streaming boxes and small devices neatly, often behind the TV",
            "Connecting HDMI or optical cables between the TV and the soundbar",
            "Checking that the sound comes through and the remote works",
            "Tidying the cables and cleaning up",
        ],
        "mount": False, "walls": True,
        "steps": [
            ("You send the details.", "The soundbar model, the devices you use and a photo of the TV wall."),
            ("We send your price.", "We'll include a bracket if your soundbar didn't come with one."),
            ("We pick a time.", "It's easiest to do it on the same visit as the TV install."),
            ("We install.", "We mount, connect and test everything with you."),
        ],
        "ready": [
            "The soundbar and its wall bracket, if it came with one",
            "All your remotes",
            "Streaming devices and their power cables",
        ],
        "faq": [
            ("Can you do it on the same visit as the TV?", "Yes, and that's usually the best way, because we can plan the cables for both at once."),
            ("My soundbar didn't come with a wall bracket. What now?", "Many soundbars sell one separately, and there are universal brackets too. We can bring one that fits."),
            ("Can you hide my streaming box?", "Small boxes and sticks can often go behind the TV, out of sight. Larger devices usually stay on a shelf or stand below."),
            ("Do you set up apps and accounts?", "We connect the cables and make sure the picture and sound work. Signing into your apps and accounts stays with you."),
            ("Can you set up a full surround-sound system?", "We can mount speakers and run basic wiring. Detailed home theater calibration is a job for an audio specialist."),
        ],
        "related": ["standard-tv-mounting", "tv-wire-hiding", "large-tv-mounting", "fireplace-tv-mounting"],
    },
    {
        "slug": "office-tv-installation", "parent": "tv-mounting", "icon": "i-building",
        "name": "Office and business installs",
        "card": "Conference rooms, lobbies, waiting areas and menu screens, installed around your business hours.",
        "title": "Office & Rental TV Installation in Lexington, KY",
        "lede": "Conference rooms, waiting areas, menu screens and rental units. Mounted cleanly and scheduled around your hours.",
        "summary": "Businesses and property managers need screens that look tidy, stay secure and go up without disrupting the day. We plan the install with you, mount the screens level and consistent, handle the cables and let you know when it's done. For rental units we can also take old TVs down and patch the walls between tenants.",
        "included_title": "What is included",
        "included_intro": "The same careful work as at home, planned around your business.",
        "included": [
            "Planning screen positions and heights with you or your manager",
            "Secure mounting into studs or the right anchors for the wall",
            "Matching heights when you have more than one screen",
            "Tidy or hidden cables",
            "Testing each screen before we leave",
            "Cleaning up, and a short update when the job is done",
        ],
        "mount": True, "walls": True,
        "steps": [
            ("You send the details.", "The address, how many screens, their sizes and photos of the walls."),
            ("We send your price.", "One clear price for the whole job."),
            ("We schedule around you.", "Tell us your hours and we'll find a time that keeps disruption low."),
            ("We install and report back.", "We mount and test the screens and let you know when everything is done."),
        ],
        "ready": [
            "Access arranged, and a contact person on site",
            "The screens and mounts on site, if you already have them",
            "The spots for each screen marked or described",
        ],
        "faq": [
            ("Can you install several screens in one visit?", "Yes. Tell us how many and we'll plan the visit around it."),
            ("Can you work outside business hours?", "Tell us your hours when you book and we'll find a time that keeps disruption low."),
            ("Do you work with property managers?", "Yes. We mount, remove and replace TVs in rental units and patch the walls between tenants. See our Property Managers page."),
            ("Can you mount on commercial walls?", "Most offices have metal studs or block walls. We use hardware rated for the load on each."),
        ],
        "related": ["standard-tv-mounting", "large-tv-mounting", "tv-wire-hiding", "soundbar-mounting"],
    },
]


# Card order on the TV Mounting page
_ORDER = ["standard-tv-mounting", "large-tv-mounting", "tv-wire-hiding", "soundbar-mounting", "fireplace-tv-mounting", "office-tv-installation"]
SUBSERVICES.sort(key=lambda x: _ORDER.index(x["slug"]))

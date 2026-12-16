# Completed project pages (projects/<slug>.html), built only from our own real before/after photos.
# Descriptions say only what the photos show and the kind of work involved.
# "city" is left empty on purpose: fill it in (e.g. "Lexington, KY") only when you know where the job was.
# To add a project: put a before/after image in images/work/<slug>.webp and add an entry here.

PROJECTS = [
    {
        "slug": "slat-wall-tv-sconces", "image": "slat-wall-sconces", "city": "",
        "service": "TV mounting", "service_link": "services/tv-mounting.html",
        "title": "Slat Accent Wall with a Mounted TV and Sconces",
        "seo_title": "Slat Accent Wall, TV & Sconces | Project | Busy Beaver",
        "meta": "Before and after: a bare wall turned into a wood slat accent wall with a mounted TV and two wall sconces. A real Busy Beaver Handyman project.",
        "summary": "A plain wall became the focal point of the room: wood slat panels from floor to ceiling, a TV mounted in the center and a sconce on each side.",
        "paras": [
            "The before photo shows the wall partway through, with the first slat panels going up. The after photo shows the finished accent wall, the TV centered on it and two matching sconces framing the screen.",
            "A job like this is mostly about layout. The panels, the TV and the sconces all have to line up, so the center line and the mount height are planned before anything is fastened. The TV mount has to go into solid backing so it holds the weight.",
        ],
        "work": ["Wood slat panels installed across the wall", "TV mounted level and centered on the panels", "Two wall sconces placed symmetrically"],
        "related": ["services/tv-mounting.html", "projects/framed-tv-slat-wall.html", "services/tv-wire-hiding.html"],
    },
    {
        "slug": "framed-tv-slat-wall", "image": "slat-wall-tv", "city": "",
        "service": "TV mounting", "service_link": "services/tv-mounting.html",
        "title": "Framed TV on a Slat Wall",
        "seo_title": "Framed TV on a Slat Wall | Project | Busy Beaver Handyman",
        "meta": "Before and after: a slat wall with bare TV brackets and loose cables finished with a TV mounted inside a wood frame. A real Busy Beaver project.",
        "summary": "A slat wall with brackets and loose cables, finished with the TV mounted inside a wood frame and the wiring tucked away.",
        "paras": [
            "Before, the wall had its slat panels and TV brackets in place but cables hanging loose. After, the TV sits inside a wood frame that makes it look built in, and the cables are out of sight.",
            "Framing a TV on a slat wall takes careful measuring: the frame has to clear the screen evenly on every side and sit square with the slats behind it.",
        ],
        "work": ["TV mounted level on the slat wall", "Wood frame fitted around the screen", "Loose cables tucked away"],
        "related": ["services/tv-mounting.html", "projects/slat-wall-tv-sconces.html", "services/large-tv-mounting.html"],
    },
    {
        "slug": "tv-over-fireplace", "image": "tv-over-fireplace", "city": "",
        "service": "TV mounting", "service_link": "services/fireplace-tv-mounting.html",
        "compare": ("images/work/compare/tv-over-fireplace-before.webp", "images/work/compare/tv-over-fireplace-after.webp"),
        "title": "TV Mounted Above a Fireplace",
        "seo_title": "TV Mounted Above a Fireplace | Project | Busy Beaver",
        "meta": "Before and after: an empty wall above a fireplace mantel with a TV mounted securely in its place. A real TV mounting project by Busy Beaver Handyman.",
        "summary": "The empty wall above a fireplace mantel, now with a TV mounted level and centered over the fireplace.",
        "paras": [
            "The before photo shows a blank wall above the mantel. After, the TV is mounted centered over the fireplace. Our time-lapse video on the Our Work page shows an install like this from start to finish.",
            "Above-fireplace installs need a few extra checks: how far the mantel sticks out, how much heat reaches the wall and how high the screen ends up for the people watching it.",
        ],
        "work": ["Mount position checked against the mantel and viewing height", "Bracket fastened into the studs", "TV mounted level and centered", "Cables handled neatly"],
        "related": ["services/fireplace-tv-mounting.html", "service-areas/lexington-ky/tv-mounting.html", "blog/tv-mounting-walls.html"],
    },
    {
        "slug": "floating-shelves", "image": "floating-shelves", "city": "",
        "service": "Shelf installation", "service_link": "services/shelf-installation.html",
        "compare": ("images/work/compare/floating-shelves-before.webp", "images/work/compare/floating-shelves-after.webp"),
        "title": "Three Wood Floating Shelves",
        "seo_title": "Floating Shelf Installation | Project | Busy Beaver Handyman",
        "meta": "Before and after: hidden floating shelf brackets installed level, then three wood floating shelves set in place. A real Busy Beaver Handyman project.",
        "summary": "Three hidden shelf brackets fastened level on the wall, then three wood floating shelves slid on to finish the job.",
        "paras": [
            "The before photo shows the three hidden brackets already on the wall, evenly spaced. The after photo shows the finished wood shelves, with no visible hardware.",
            "With floating shelves, all of the strength comes from the hidden bracket. That's why the brackets go in first, level across their full length, before the shelves themselves go on.",
        ],
        "work": ["Shelf positions marked and spaced", "Three hidden brackets fastened level", "Wood shelves fitted over the brackets"],
        "related": ["services/shelf-installation.html", "services/mirror-installation.html", "blog/floating-shelf-weight.html"],
    },
    {
        "slug": "porch-handrail", "image": "porch-handrail", "city": "",
        "service": "General repairs", "service_link": "services/general-repairs.html",
        "compare": ("images/work/compare/porch-handrail-before.webp", "images/work/compare/porch-handrail-after.webp"),
        "title": "Front Step Handrail Installation",
        "seo_title": "Front Step Handrail Installation | Project | Busy Beaver",
        "meta": "Before and after: a front step with no railing, now with a black metal handrail by the door. A real safety upgrade by Busy Beaver Handyman.",
        "summary": "A front step with nothing to hold on to, now with a black metal handrail beside the door.",
        "paras": [
            "Before, the front step had no railing at all. After, a black metal handrail runs alongside the step, giving a solid grip on the way in and out.",
            "A handrail is one of the simplest safety upgrades for a home, especially for older family members and on icy Kentucky mornings. It has to be anchored firmly, because a railing that moves is worse than none.",
        ],
        "work": ["Railing positioned along the step", "Handrail anchored firmly", "Checked for a solid, steady grip"],
        "related": ["services/general-repairs.html", "services/fence-repair.html", "service-areas/nicholasville-ky/home-repairs.html"],
    },
    {
        "slug": "bedroom-tv-above-dresser", "image": "bedroom-tv", "city": "",
        "service": "TV mounting", "service_link": "services/standard-tv-mounting.html",
        "title": "Bedroom TV Mounted Above a Dresser",
        "seo_title": "Bedroom TV Mounted Above a Dresser | Project | Busy Beaver",
        "meta": "Before and after: a blank bedroom wall above a dresser with a TV mounted at a comfortable height for watching from bed. A real Busy Beaver project.",
        "summary": "A blank bedroom wall above a dresser, now with a TV mounted at a comfortable height to watch from bed.",
        "paras": [
            "Before, the wall above the dresser was empty. After, the TV is mounted above it, centered and level.",
            "Bedroom TVs usually sit a little higher than living room ones, because you're watching from the bed rather than a sofa. Mounting above a dresser also frees up the dresser top.",
        ],
        "work": ["Height chosen for viewing from bed", "Mount fastened into the studs", "TV centered above the dresser"],
        "related": ["services/standard-tv-mounting.html", "services/tv-mounting.html", "service-areas/nicholasville-ky/tv-mounting.html"],
    },
    {
        "slug": "living-room-tv", "image": "living-room-tv", "city": "",
        "service": "TV mounting", "service_link": "services/large-tv-mounting.html",
        "title": "Large Living Room TV Mount",
        "seo_title": "Large Living Room TV Mount | Project | Busy Beaver Handyman",
        "meta": "Before and after: an empty living room wall with a large TV mounted level and secure. A real large TV mounting project by Busy Beaver Handyman.",
        "summary": "An empty living room wall, now with a large TV mounted level and secure.",
        "paras": [
            "The before photo shows a bare living room wall. After, a large TV is mounted on it, level and centered on the seating area.",
            "Larger screens are heavier and less forgiving. They need a mount rated for the weight, solid fastening into the framing and usually two people to lift the TV onto the bracket safely.",
        ],
        "work": ["Mount rated for the TV's size and weight", "Bracket fastened into the studs", "TV lifted and seated securely", "Checked level from the seating area"],
        "related": ["services/large-tv-mounting.html", "service-areas/georgetown-ky/tv-mounting.html", "services/soundbar-mounting.html"],
    },
]

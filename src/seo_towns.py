# Extra city content for the service-area pages. Original copy, written per town.
# Only general, checkable facts about each town; no invented offices, projects or reviews.

# More towns we serve, same shape as TOWNS in content.py
NEW_TOWNS = [
    {
        "slug": "frankfort-ky", "name": "Frankfort", "county": "Franklin County", "distance": "About 28 miles west of Lexington",
        "title": "Handyman in Frankfort, KY",
        "intro": "Frankfort is a straight run west of Lexington on I-64. We help homeowners, landlords and small offices around the capital with repairs, installs and upkeep.",
        "local": [
            "Frankfort's older neighborhoods, like South Frankfort and the streets around downtown, are full of houses with real age on them: plaster walls, wood trim that has been painted many times, and doors that have shifted as the house settled. Those homes need careful, unhurried repair work rather than a quick patch.",
            "Newer subdivisions on the edges of town are a different story. There the calls are mostly for TV mounting, shelves, furniture assembly and the small fixes that pile up in the first few years.",
            "Frankfort also has plenty of rental homes and small offices. If you manage a property or run a small business, send your list as a work order and we'll price the whole thing at once.",
        ],
        "faqs": [
            ("Do you charge extra to drive to Frankfort?", "We price the job, not the mileage, for most visits. If a very small job in Frankfort would need a separate trip, we'll tell you upfront and suggest adding anything else on your list so the visit is worth it."),
            ("Can you work on older homes in South Frankfort?", "Yes. Plaster, old trim and settled doors take more care and the right materials, and we plan for that. We'll tell you before we start if an older wall changes the price."),
        ],
        "popular": ["drywall-repair", "doors-and-locks", "painting", "tv-mounting"],
        "nearby": ["versailles-ky", "lawrenceburg-ky", "georgetown-ky", "lexington-ky"],
    },
    {
        "slug": "lawrenceburg-ky", "name": "Lawrenceburg", "county": "Anderson County", "distance": "About 30 miles west of Lexington",
        "title": "Handyman in Lawrenceburg, KY",
        "intro": "Lawrenceburg sits west of Versailles on US-62, between Lexington and Frankfort. We take repair and installation jobs in town and across Anderson County.",
        "local": [
            "Lawrenceburg has grown steadily, and a lot of the homes here were built in the last twenty or thirty years. That usually means the jobs are about finishing and personalizing a house: mounting TVs, hanging shelves and mirrors, assembling furniture and swapping out builder-grade light fixtures.",
            "Homes out in the county bring their own list, like gutters under big trees, fence and gate repairs, and mailboxes knocked over by a plow or a passing truck.",
            "Because Lawrenceburg is a longer drive from Lexington, it helps to send the whole list at once. One well-planned visit gets more done than several short ones.",
        ],
        "faqs": [
            ("Do you go out into the county around Lawrenceburg?", "Often, yes. Put your address in the estimate request and we'll confirm before scheduling."),
            ("Can you replace a mailbox or fix a fence in Anderson County?", "Yes. We install post-mounted mailboxes and handle smaller fence and gate repairs. Any new post hole means calling Kentucky 811 first so buried lines are marked, and we plan around that."),
        ],
        "popular": ["general-repairs", "tv-mounting", "furniture-assembly", "lights-and-fixtures"],
        "nearby": ["versailles-ky", "frankfort-ky", "harrodsburg-ky"],
    },
    {
        "slug": "danville-ky", "name": "Danville", "county": "Boyle County", "distance": "About 35 miles southwest of Lexington",
        "title": "Handyman in Danville, KY",
        "intro": "Danville is a college town southwest of Lexington, home to Centre College and a well-kept historic downtown. We help homeowners and landlords there with repairs, installs and upkeep.",
        "local": [
            "Many houses near downtown Danville are older and full of character, with tall ceilings, original doors and plaster walls. Repairs in those homes are about keeping what's good and fixing what isn't: easing a door that sticks, patching plaster so it disappears, and swapping hardware without damaging old trim.",
            "With a college in town, Danville also has a steady market of rental houses and apartments. Between tenants they usually need the same things: patched walls, touch-up paint, working locks and fixtures, and a general once-over.",
            "Newer homes outside downtown tend to need the move-in list: TV mounting, furniture assembly, shelves and curtain rods.",
        ],
        "faqs": [
            ("Do you do rental turnovers in Danville?", "Yes. Send the make-ready list with photos and we'll price it in one quote. See our property manager page for how work orders go."),
            ("Can you hang curtain rods and blinds in an older Danville house?", "Yes. Old window trim and plaster need the right anchors and a careful drill, and we bring both."),
        ],
        "popular": ["general-repairs", "drywall-repair", "painting", "doors-and-locks"],
        "nearby": ["harrodsburg-ky", "nicholasville-ky", "lexington-ky"],
    },
    {
        "slug": "harrodsburg-ky", "name": "Harrodsburg", "county": "Mercer County", "distance": "About 32 miles southwest of Lexington",
        "title": "Handyman in Harrodsburg, KY",
        "intro": "Harrodsburg is down US-68 from Lexington and is known as the oldest town in Kentucky. We help homeowners across Harrodsburg and Mercer County with repairs and installations.",
        "local": [
            "A town this old has a wide range of houses, from historic homes near Main Street to farmhouses and newer builds outside town. Older homes often need doors rehung or adjusted, worn hardware replaced, and walls patched where plaster has cracked.",
            "Out in the county, the list tends to include exterior work: gutter cleaning, fence and gate repairs, mailbox replacement and porch railings that have worked loose.",
            "If you live near Herrington Lake or out toward Burgin, tell us your address with your request and we'll confirm scheduling.",
        ],
        "faqs": [
            ("Do you serve all of Mercer County?", "We take many jobs in and around Harrodsburg. Send your address and list, and we'll confirm before we book a time."),
            ("Can you tighten or replace a loose porch railing?", "Yes. A railing that moves is a safety issue, and it's one of the most common small repairs we do. Our project page shows a front-step handrail we installed."),
        ],
        "popular": ["general-repairs", "doors-and-locks", "gutter-cleaning", "drywall-repair"],
        "nearby": ["danville-ky", "lawrenceburg-ky", "versailles-ky", "nicholasville-ky"],
    },
    {
        "slug": "berea-ky", "name": "Berea", "county": "Madison County", "distance": "About 40 miles south of Lexington",
        "title": "Handyman in Berea, KY",
        "intro": "Berea is south of Richmond on I-75, home to Berea College and known for its arts and crafts. We help homeowners and landlords in Berea with repairs, installs and maintenance.",
        "local": [
            "Berea has a mix of older homes near the college and Old Town, newer neighborhoods off the interstate, and rental houses that turn over with the school year. That spread means the work ranges from careful repairs on older houses to quick installs in newer ones.",
            "For landlords, the busiest stretch is usually late spring and summer, when tenants move out. Getting the list to us early helps us plan the visit before the next lease starts.",
            "Homeowners call us for the usual mix: TV mounting, drywall patches, doors that won't latch, ceiling fan swaps and furniture assembly.",
        ],
        "faqs": [
            ("Do you cover Berea as well as Richmond?", "Yes. Berea is a little farther south than Richmond, so we try to group visits. Sending your whole list at once helps."),
            ("Can you swap a light for a ceiling fan in Berea?", "Often, yes, as long as the ceiling box is rated for a fan. We check the box first and tell you if it needs an electrician instead."),
        ],
        "popular": ["general-repairs", "drywall-repair", "lights-and-fixtures", "tv-mounting"],
        "nearby": ["richmond-ky", "lexington-ky", "danville-ky"],
    },
    {
        "slug": "mount-sterling-ky", "name": "Mount Sterling", "county": "Montgomery County", "distance": "About 33 miles east of Lexington",
        "title": "Handyman in Mount Sterling, KY",
        "intro": "Mount Sterling is east of Winchester on I-64. We take repair, installation and maintenance jobs in town and around Montgomery County.",
        "local": [
            "Mount Sterling has a historic downtown with older homes, neighborhoods built over the past several decades, and plenty of farmland around it. Older houses tend to need drywall and plaster patches, door adjustments and fixture updates. Newer ones are more about mounting, shelving and assembly.",
            "Homes outside town often have exterior items on the list too, like gutters, fence and gate repairs, and mailbox posts.",
            "Because it's a longer drive from Lexington, we try to make each visit count. Send your full list with photos and we'll plan it as one trip.",
        ],
        "faqs": [
            ("How far east do you go past Mount Sterling?", "Mount Sterling is about as far east as we usually travel. If you're farther out, send your address and we'll tell you honestly whether we can help."),
            ("Can you do several small jobs in one visit?", "Yes, and that's the best way to book us out here. A list of small jobs is exactly what a handyman visit is for."),
        ],
        "popular": ["general-repairs", "drywall-repair", "doors-and-locks", "tv-mounting"],
        "nearby": ["winchester-ky", "paris-ky", "lexington-ky"],
    },
    {
        "slug": "louisville-ky", "name": "Louisville", "county": "Jefferson County", "distance": "About 75 miles west of Lexington",
        "title": "Handyman in Louisville, KY",
        "meta": "Handyman in Louisville, KY by appointment: home repairs, TV mounting from $99, drywall, flooring, furniture assembly and commercial work orders.",
        "intro": "Home repairs, installs and commercial maintenance in Louisville and Jefferson County, by appointment. Send the whole list with photos and get one clear price, travel included, before anything is scheduled.",
        "local": [
            "Louisville's older neighborhoods, like the Highlands, Crescent Hill and Germantown, are full of homes built a century or more ago. Plaster walls, deep window trim and doors that have settled over the years are part of the charm, and they're also exactly the kind of work that takes patience to repair well.",
            "Newer homes in the East End and suburbs like St. Matthews and Jeffersontown tend to need installs: TV mounting, shelves, mirrors, curtain rods and furniture assembly.",
            "Louisville businesses book us too: offices, retail stores, restaurants and rental properties with a list of repairs, fixtures and installs. We work from your list or work order and invoice the business when the job is done.",
            "Flooring and drywall make good Louisville jobs on their own: a room or basement of vinyl plank, a tile repair, drywall replaced after a leak or a wall patched and painted before a sale.",
            "Because of the distance, the best way to book us in Louisville is to send the whole list with photos. We'll tell you honestly whether we can fit it in and when, and you'll have a clear price before anything is scheduled.",
        ],
        "faqs": [
            ("Do you really work in Louisville?", "Yes, by appointment. Louisville is about an hour and a quarter from our Lexington base, so we schedule Louisville visits around a full list of work. Send your address and list and we'll confirm."),
            ("Is there a minimum for Louisville jobs?", "A single small job usually doesn't justify the drive on its own. Add whatever else is on your list and we'll quote it all together. If it still isn't a fit, we'll say so."),
            ("Can you patch plaster in an older Louisville home?", "Yes. Plaster cracks and holes need different materials than drywall, and we match the surrounding wall so the repair blends in."),
            ("Do you take commercial jobs in Louisville?", "Yes. We handle repair and maintenance lists for offices, shops, restaurants and rental properties, and we invoice the business."),
        ],
        "popular": ["general-repairs", "tv-mounting", "drywall-repair", "furniture-assembly", "doors-and-locks", "lights-and-fixtures"],
        "nearby": ["frankfort-ky", "lawrenceburg-ky", "lexington-ky"],
    },
]

# Extra copy and questions for the original seven towns (keeps every page unique)
TOWN_EXTRA = {
    "lexington-ky": {
        "more": ["From Chevy Chase and Ashland Park to Hamburg, Masterson Station and the neighborhoods off Tates Creek, we take small home repairs and installs all over the city. Landlords and property managers with rentals near UK call us for turnovers and work orders too."],
        "faqs": [("Do you work near the University of Kentucky?", "Yes. We work in rentals and homes all around campus, and we handle turnover lists for landlords between tenants."),
                 ("Can you do small jobs, or only big projects?", "Small jobs are most of what we do. A loose railing, a hole in the drywall or a TV to hang is a perfectly good reason to call. Bundle a few and the visit goes further.")],
    },
    "nicholasville-ky": {
        "more": ["Brannon Crossing, the neighborhoods off Main Street and the newer subdivisions toward Keene and Wilmore all keep us busy. Newer homes usually mean TV mounting, shelving and furniture assembly; established ones mean drywall, doors and general repairs."],
        "faqs": [("Do you work in Wilmore?", "Yes, we take jobs in Wilmore and around Jessamine County. Include your address and we'll confirm."),
                 ("Can you finish a move-in list in a new Nicholasville home?", "Yes. TV mounting, curtain rods, shelves, mirrors and furniture assembly can usually be done in one visit.")],
    },
    "georgetown-ky": {
        "more": ["Georgetown's newer neighborhoods off Cherry Blossom Way and along the bypass are mostly move-in and upgrade work. Homes near Georgetown College and downtown lean toward repairs on older doors, trim and walls."],
        "faqs": [("Do you install TVs in new Georgetown homes?", "Yes, that's one of our most common Georgetown jobs. Send the TV size and a photo of the wall for a quick price."),
                 ("Can you do repairs after a builder's warranty ends?", "Yes. Nail pops, drywall cracks, sticking doors and loose hardware are common in the first few years, and we fix them.")],
    },
    "versailles-ky": {
        "more": ["Between the homes near Main Street, farmhouses on the roads out of town and newer neighborhoods, Versailles keeps a varied list going: gutters under big trees, doors that need adjusting, mailbox posts, fence repairs and fresh paint."],
        "faqs": [("Do you work on farmhouses outside Versailles?", "Yes, for the kinds of repairs and installs we do inside a home, plus gutters, mailboxes and small fence repairs. Send photos and we'll confirm."),
                 ("Can you clean gutters under big trees?", "Yes. Gutter cleaning is one of the most requested jobs around Versailles, especially in fall.")],
    },
    "winchester-ky": {
        "more": ["From the older homes around Main Street to newer neighborhoods off the bypass, we take the small jobs that are easy to put off: drywall patches, light fixtures, door hardware and TV mounting."],
        "faqs": [("Do you serve Clark County outside Winchester?", "Often, yes. Send your address and we'll confirm before scheduling."),
                 ("Can you swap old light fixtures in a Winchester house?", "Yes, like-for-like replacements on existing wiring. If a job needs new wiring, we'll tell you it's one for an electrician.")],
    },
    "richmond-ky": {
        "more": ["With Eastern Kentucky University in town, a lot of our Richmond work is for landlords: patching, painting, locks and fixtures between leases. Homeowners in neighborhoods around the bypass and out toward Berea call us for TV mounting, doors and everyday repairs."],
        "faqs": [("Do you work for Richmond landlords near EKU?", "Yes. Turnover lists, work orders and repairs between tenants are a big part of our Richmond work. See our property manager page for details."),
                 ("Can you remove junk left behind by a tenant?", "Yes, as part of a turnover or on its own. Tell us roughly how much there is, with a photo if you can.")],
    },
    "paris-ky": {
        "more": ["Older homes near downtown Paris and farmhouses across Bourbon County keep us patient and careful: plaster patches, settled doors, old fixtures and exterior repairs like gutters and fences."],
        "faqs": [("Do you work on historic homes in Paris?", "Yes. We take extra care with older trim, doors and plaster, and we tell you upfront if an older surface changes the job."),
                 ("Do you go out into Bourbon County?", "Yes, often. Include your address with your request and we'll confirm.")],
    },
}

# ZIP codes for the ZIP checker (new towns)
NEW_ZIPS = {
    "Frankfort": ["40601"],
    "Lawrenceburg": ["40342"],
    "Danville": ["40422"],
    "Harrodsburg": ["40330"],
    "Berea": ["40403"],
    "Mount Sterling": ["40353"],
    "Louisville": ["40202", "40203", "40204", "40205", "40206", "40207", "40208", "40209", "40210", "40211", "40212", "40213",
                   "40214", "40215", "40216", "40217", "40218", "40219", "40220", "40222", "40223", "40228", "40229", "40241",
                   "40242", "40243", "40245", "40258", "40272", "40291", "40299"],
}

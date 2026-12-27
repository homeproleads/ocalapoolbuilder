"""Site config for ocalapoolbuilder.com (Ocala / Marion County, Florida)."""

MARION_FAQ = ("Marion County Building Safety permitting FAQs", "https://www.marionfl.org/agencies-departments/departments-facilities-offices/building-safety/permitting-faqs")
MARION_BLDG = ("Marion County Building Safety", "https://www.marionfl.org/building")
OCALA_BLDG = ("City of Ocala Building Services", "https://www.ocalafl.gov/Business-and-Development/Building-Services")
DBPR = ("Florida DBPR license search", "https://www.myfloridalicense.com/")

UNINC = ("Because {n} is unincorporated, pool permits are handled by Marion County Building Safety rather than a city building department. "
         "Marion County lists swimming pool installations and repairs among the permits that require plan review, and it takes applications, plans, and inspection requests through its online Civic Access portal.")

CONFIG = dict(
  domain="ocalapoolbuilder.com",
  name="Ocala Pool Builder",
  city="Ocala", county="Marion County", state="Florida", state_abbr="FL",
  phone_display="", phone_tel="",
  form_subject="New Ocala pool lead",
  license_footer="Contractor licensing can be verified with the Florida Department of Business and Professional Regulation (DBPR).",
  license_verify_phrase="verify each contractor's Florida license with the DBPR",
  hero_lead="Tell us about your project and we'll connect you with licensed, insured local pool contractors who serve Ocala and nearby Marion County communities. Free quotes, no obligation.",
  home_services_h2="Pool Projects We Help Ocala Homeowners Plan",
  home_local_h2="What Makes Building a Pool Around Ocala Different",
  home_local_html="""<p>Marion County sits on the northern edge of what is often called Florida's "Sinkhole Alley." Much of western and central Marion has Ocala Limestone beneath a layer of sand, while the clay-rich Hawthorn Group thickens toward the east side of the county. That means ground conditions can vary from one neighborhood to the next, and it is worth asking a contractor what they found, or expect to find, when they dig.</p>
<p>Permitting depends on where the parcel is, not on the mailing address. Many homes with an Ocala address are outside city limits. Inside Ocala, the City of Ocala Building Services handles permits; in unincorporated Marion County, Marion County Building Safety does. Planned communities such as On Top of the World and The Villages may also require architectural review before construction.</p>
<p class="fine">Sources: <a href="https://floridageotechnicalservices.com/sinkhole-alley-florida/" rel="nofollow noopener" target="_blank">Florida Geotechnical Services, Sinkhole Alley explained</a>; <a href="https://www.marionfl.org/building" rel="nofollow noopener" target="_blank">Marion County Building Safety</a>; <a href="https://www.ocalafl.gov/Business-and-Development/Building-Services" rel="nofollow noopener" target="_blank">City of Ocala Building Services</a>.</p>""",
  cta_text="Send one request and get connected with a local pool contractor serving Ocala and Marion County.",
  hire_cards=[
    ("Check the license", "Florida licenses pool contractors through the Department of Business and Professional Regulation (DBPR). Ask for the license number and look it up on the DBPR website before signing."),
    ("Ask for proof of insurance", "Request a current certificate of general liability insurance, and workers' compensation coverage where it applies. Marion County Building Safety keeps an optional insurance database for contractors, but you can always ask the contractor directly."),
    ("Get the scope in writing", "Compare written quotes that spell out the pool size, finish, decking, equipment, any screen enclosure, permits, and payment schedule."),
    ("Confirm who pulls the permit", "In the Ocala area, pool permits come from the City of Ocala, Marion County Building Safety, or a smaller city's building division, depending on your address. Make sure the contract says who is responsible."),
  ],
  project_types=["New inground concrete / gunite pool", "New fiberglass pool", "New vinyl liner pool", "Pool + spa",
                 "Screen enclosure / lanai", "Pool remodel / resurfacing"],
  services=[
    ("Inground Concrete / Gunite Pools", "Built on site over a steel frame and sprayed with concrete, a gunite or shotcrete pool can be shaped to fit almost any yard, from a compact rectangle behind a patio home to a freeform design on acreage. It is the most flexible option, and usually the longest to build."),
    ("Fiberglass Pools", "A factory-made fiberglass shell arrives on a truck and is set into the excavation in a single day, so installation is typically faster than concrete. The trade-off is that you choose from the manufacturer's shapes and sizes, and the delivery truck needs a clear path into the yard."),
    ("Vinyl Liner Pools", "Vinyl liner pools use a framed wall structure lined with a fitted vinyl sheet and usually have the lowest upfront cost of the three main inground types. The liner wears over time and is replaced periodically."),
    ("Pool + Spa Combinations", "An attached or raised spa can share equipment with the pool or run on its own system. Adding a spa brings extra plumbing, electrical work, and often a heater, all of which should be shown on the permit plans."),
    ("Screen Enclosures / Lanais", "In North Central Florida, a screened enclosure keeps out leaves, pollen, and insects and cuts down on debris in the water. Enclosures are usually permitted separately from the pool and must meet wind-load requirements, so it helps to design the pool, deck, and enclosure together."),
    ("Pool Remodel / Resurfacing", "Older pools around Ocala may need a new interior finish, tile and coping, updated equipment, or a full remodel. Work that changes structure, electrical, or plumbing generally needs a permit; Marion County lists swimming pool repairs among the permits that require plan review."),
  ],
  services_title="Pool Services in Ocala, FL: Gunite, Fiberglass, Vinyl, Spas & Enclosures",
  services_desc="Compare inground concrete (gunite), fiberglass, and vinyl pools, pool and spa combos, screen enclosures, and resurfacing in Ocala and Marion County, FL. Get connected with licensed local pool contractors.",
  services_lead="A plain-language guide to the pool projects Ocala and Marion County homeowners commonly ask about. Ocala Pool Builder connects you with licensed, insured local contractors who do this work.",
  services_extra_html="""<section class="svc"><h2>Choosing a Pool Type for a Marion County Yard</h2>
<p>Lot size and access matter as much as style. A fiberglass shell needs room for a crane or truck to reach the backyard, which can be tight on smaller lots or behind fenced yards. Concrete pools are built in place, so access is less of a constraint, but the build takes longer. On larger rural parcels, check the locations of wells, septic tanks, and drain fields before settling on where the pool goes.</p></section>""",
  areas_title="Pool Builder Service Areas: Ocala, Belleview, Dunnellon & More",
  areas_desc="Pool contractor referrals for Ocala, Belleview, Dunnellon, Silver Springs Shores, On Top of the World, Marion Oaks, Summerfield and The Villages, and Reddick, Florida.",
  areas_lead="We connect homeowners in these Marion County communities with licensed, insured local pool contractors.",
  areas=[
    dict(slug="ocala", name="Ocala", county="Marion County",
      intro="Ocala is the Marion County seat and the center of Florida's horse country, with rolling pasture and oak canopy on the outskirts and established neighborhoods closer to downtown. Yards range from compact city lots to multi-acre properties, so pool plans here vary widely in size, access, and site preparation.",
      permit="Inside Ocala city limits, pool permits are handled by the City of Ocala Building Services, which accepts applications through its eTRAKiT portal or in person. The city's Building Services forms include a Residential Pool Safety form and a separate Pool Demolition Permit Packet. Many homes with an Ocala mailing address are actually in unincorporated Marion County, where Marion County Building Safety issues permits and lists swimming pool installations and repairs among the permits that require plan review.",
      permit_src=OCALA_BLDG,
      notes=["Confirm whether your parcel is inside Ocala city limits or in unincorporated Marion County before comparing quotes; the mailing address alone does not tell you.",
             "If your home is in one of the city's historic districts, ask Building Services about the separate review process for those areas.",
             "Mature oaks are common on older Ocala lots. Ask how the contractor will protect roots and whether tree removal or trimming needs approval."]),
    dict(slug="belleview", name="Belleview", county="Marion County",
      intro="Belleview is a small city south of Ocala along US-301 and US-441, surrounded by unincorporated neighborhoods that share the Belleview name and mailing address. That mix makes jurisdiction one of the first things to sort out for a pool project here.",
      permit="Pools on property inside Belleview city limits are permitted by the City of Belleview Building Division, which issues permits, reviews plans, inspects construction, and verifies contractor licensing and insurance. Properties outside city limits are permitted by Marion County Building Safety.",
      permit_src=("City of Belleview Building Division", "https://www.belleviewfl.org/149"),
      notes=["The City of Belleview has a FAQ on whether a property is inside city limits; check it or call the Building Division if you are unsure.",
             "Belleview notes that zoning permits are still required for some items, such as fences, even when a building permit exemption applies. Ask how the pool barrier will be handled.",
             "Belleview adjusted its permitting fees effective July 1, 2026, so older fee estimates may be out of date."]),
    dict(slug="dunnellon", name="Dunnellon", county="Marion County",
      intro="Dunnellon sits in western Marion County where the Rainbow River meets the Withlacoochee. Homes near the rivers and springs can have different drainage and flood considerations than inland lots, and riverfront properties may involve docks or seawalls as well.",
      permit="Pools inside Dunnellon city limits are permitted by the City of Dunnellon, which lists Pool among its permit applications by project type and accepts online applications through BS&amp;A. The city also lists a FEMA Substantial Improvement/Damage Form for improvements within a flood zone. Properties outside city limits are permitted by Marion County Building Safety.",
      permit_src=("City of Dunnellon Building Permits", "https://www.dunnellon.org/?navid=97"),
      notes=["If your lot is in a flood zone, ask the permitting office whether the FEMA Substantial Improvement/Damage Form applies to your project.",
             "Near the river, ask contractors whether groundwater could be encountered during excavation and how they would handle it.",
             "Dunnellon requires an Owner Authorization Form for permits where a contractor is hired."]),
    dict(slug="silver-springs-shores", name="Silver Springs Shores", county="Marion County (unincorporated)",
      intro="Silver Springs Shores is a large unincorporated community southeast of Ocala, laid out with residential streets and a mix of older and newer homes. Many lots are standard subdivision size, so pool placement, setbacks, and equipment location deserve early attention.",
      permit=UNINC.format(n="Silver Springs Shores"),
      permit_src=MARION_FAQ,
      notes=["On standard subdivision lots, ask the contractor to show setbacks from property lines and easements on the site plan.",
             "Plan where pool equipment will sit so it meets setback rules and keeps noise away from neighbors.",
             "If your section has deed restrictions or an association, check for design approval requirements."]),
    dict(slug="on-top-of-the-world", name="On Top of the World", county="Marion County (unincorporated)",
      intro="On Top of the World is a large 55+ master-planned community southwest of Ocala, made up of many neighborhoods with shared amenities. Private pools are less common in communities built around shared recreation centers, so homeowners planning one should expect both county permitting and community design review.",
      permit=UNINC.format(n="On Top of the World"),
      permit_src=MARION_BLDG,
      notes=["Ask your community association what approvals are needed before submitting plans, and build that review time into your schedule.",
             "Patio and villa-style homes may have limited yard space; a smaller pool or plunge pool may fit better than a standard design.",
             "Confirm equipment and enclosure placement against both setback rules and community guidelines."]),
    dict(slug="marion-oaks", name="Marion Oaks", county="Marion County (unincorporated)",
      intro="Marion Oaks is an unincorporated community southwest of Ocala, with a wide range of lot sizes from subdivision homesites to larger parcels. Larger lots can offer more freedom in pool size and layout, but they can also bring wells, septic systems, and longer runs for electrical service.",
      permit=UNINC.format(n="Marion Oaks"),
      permit_src=MARION_FAQ,
      notes=["Locate wells, septic tanks, and drain fields before choosing a pool location.",
             "Ask whether electrical service to pool equipment needs an upgrade or a long trench run.",
             "Larger lots may make fencing the whole yard impractical; discuss barrier options that enclose just the pool."]),
    dict(slug="summerfield", name="Summerfield / The Villages (Marion County)", county="Marion County (unincorporated)",
      intro="Summerfield is in southern Marion County along US-301, next to the Marion County portion of The Villages. Homes here include Villages neighborhoods as well as other subdivisions and rural properties around Summerfield, and design review rules differ between them.",
      permit="Most of this area is unincorporated, so pool permits are handled by Marion County Building Safety, which lists swimming pool installations and repairs among the permits that require plan review. The Villages Community Development Districts note that building permits are issued separately by the appropriate city or county building department.",
      permit_src=("The Villages Community Development Districts, Architectural Review", "https://www.districtgov.org/districts/committees/architectural-review/"),
      notes=["In The Villages, the Architectural Review Committee requires a Modification/Alteration Form for a pool addition. The districts state that ARC applications do not require payment, and warn that messages requesting payment are fraudulent.",
             "The Villages spans Marion, Sumter, and Lake counties; confirm which county your home is in, since that determines the building department.",
             "Submit community design approval and the county permit in the right order, and ask the contractor which they handle."]),
    dict(slug="reddick", name="Reddick", county="Marion County",
      intro="Reddick is a small town in northern Marion County along US-441, surrounded by farmland and horse properties. Many homes in the area sit on larger rural lots, where pool projects can involve wells, septic systems, and longer distances for equipment and material deliveries.",
      permit="Pools inside Reddick town limits are permitted by the Town of Reddick. Most properties in the surrounding area are unincorporated and permitted by Marion County Building Safety, which lists swimming pool installations and repairs among the permits that require plan review.",
      permit_src=MARION_FAQ,
      notes=["Check for wells, septic systems, and agricultural easements before finalizing the pool location.",
             "Ask contractors whether travel to northern Marion County affects scheduling or pricing.",
             "On open rural lots, plan the pool barrier early so it is ready before the final inspection."]),
  ],
  faq_title="Pool Building FAQ for Ocala & Marion County, FL: Permits, Ground Conditions, Costs",
  faq_desc="Answers about pool permits in Ocala and Marion County, limestone and soil conditions, how long a pool build takes, and published Florida pool cost ranges with sources.",
  faq_h1="Pool Building FAQ: Ocala &amp; Marion County",
  faq_lead="Common questions about permits, site conditions, timelines, and costs for inground pools in the Ocala area.",
  faqs=lambda D: [
    ("Who issues pool permits in the Ocala area?",
     "It depends on where the parcel is. Inside Ocala city limits, the City of Ocala Building Services handles permits. In unincorporated Marion County, Marion County Building Safety does, and it lists swimming pool installations and repairs among the permits that require plan review. Smaller cities such as Belleview and Dunnellon have their own building departments. A mailing address does not always match the jurisdiction, so confirm using the property record.",
     [OCALA_BLDG, MARION_FAQ]),
    ("Does Marion County review pool plans?",
     "Yes. Marion County Building Safety lists swimming pool installations and repairs among the most common permits that require plan review. Applications, plan submissions, and inspection scheduling are handled through the county's online Civic Access portal.",
     [MARION_FAQ, MARION_BLDG]),
    ("Could limestone or sinkhole conditions affect my pool?",
     "Possibly. Marion County is often described as the northern edge of Florida's Sinkhole Alley. Western and central Marion generally have Ocala Limestone under sand, while clay-rich cover thickens toward the east side of the county, so conditions vary by location. Ask contractors what they expect to encounter during excavation and how rock or unstable ground would be handled and priced.",
     [("Florida Geotechnical Services: Sinkhole Alley, Explained", "https://floridageotechnicalservices.com/sinkhole-alley-florida/")]),
    ("Do I need community approval in The Villages or other planned communities?",
     "Often, yes. The Villages Community Development Districts require a Modification/Alteration Form to the Architectural Review Committee for a pool addition, separate from the building permit issued by the city or county. Other planned communities may have their own review. Ask your association before finalizing plans.",
     [("The Villages Community Development Districts, Architectural Review", "https://www.districtgov.org/districts/committees/architectural-review/")]),
    ("How long does it take to build an inground pool in Florida?",
     "Published estimates vary by pool type. PriceAPool estimates about 12 to 22 weeks for gunite, 3 to 6 weeks for fiberglass, and 4 to 8 weeks for vinyl liner pools. Design, plan review, weather, inspections, and community approvals can extend the schedule.",
     [("PriceAPool: Florida pool cost", "https://priceapool.com/florida")]),
    ("Is Ocala Pool Builder a pool contractor?",
     "No. " + D + " We do not design, build, or repair pools, and we do not provide quotes ourselves. Contractors you are connected with set their own prices and terms.",
     []),
    ("How do I check that a pool contractor is licensed?",
     "Florida licenses pool and spa contractors through the Department of Business and Professional Regulation (DBPR). Ask any contractor for their license number and verify it, along with any disciplinary history, on the DBPR license search at myfloridalicense.com.",
     [DBPR]),
    ("What does it cost to use this referral service?",
     "Nothing. Requesting quotes through this site is free for homeowners.",
     []),
  ],
  cost_html="""
<section id="costs"><h2>Typical Pool Cost Ranges in Florida</h2>
<p>These are published third-party estimates for Florida as a whole, not quotes from this site or from any specific contractor, and not specific to Ocala. Your price depends on size, finishes, decking, site conditions, and add-ons.</p>
<div class="table-wrap"><table>
<thead><tr><th>Item</th><th>Published typical range or average</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Gunite / shotcrete inground pool</td><td>About $72,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Fiberglass inground pool</td><td>About $55,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Vinyl liner inground pool</td><td>About $44,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Screened pool enclosure (Florida)</td><td>Adds about $12,000&ndash;$45,000</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Florida pool permit fees</td><td>Typically about $1,000&ndash;$2,500</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
</tbody></table></div>
<p>PriceAPool also notes that rocky soil or a high water table can add roughly $10,000&ndash;$25,000 to a Florida pool build, which is one reason a site evaluation matters in limestone areas like parts of Marion County.</p>
</section>""",
)

"""Builds three Market Intel articles (Dec 21, 2026) from the offset article's shell."""
import re, html
ROOT = '/home/claude/website/'
tpl = open(ROOT + 'intel/offset-mortgage-strategy.html').read()
head_end = tpl.index('<main>')
foot_start = tpl.index('<!-- @footer -->')
HEAD = tpl[:head_end]
FOOT = tpl[foot_start:]

CAL = 'https://calendar.app.google/Dbp5daUcAbNquavv6'
DISC_RE = ('Joshua Gleason, Sales Representative, Sutton Group Incentive Realty Inc., Brokerage. '
           'Joshua Gleason, Mortgage Agent Level 2 (M19002343), DLC Yellow Brick Mortgages, FSRA Brokerage Lic. #13854.')

CARDS = {
 'barrie-fairgrounds-sale': ('Barrie development', "Barrie&#39;s most famous empty lot <em>sold for $14M less.</em>", 'Dec 21, 2026 · 7 min read'),
 'wasaga-beach-whats-coming': ('Wasaga Beach', "Wasaga Beach <em>won&#39;t look like this for long.</em>", 'Dec 21, 2026 · 7 min read'),
 'smith-manoeuvre-millionaire': ('Mortgage strategy', 'How your mortgage <em>could make you a millionaire.</em>', 'Dec 21, 2026 · 8 min read'),
 'offset-mortgage-strategy': ('Mortgage strategy', 'A 25-year mortgage, <em>paid off in 12.</em>', 'Dec 6, 2026 · 7 min read'),
 'barrie-soccer-stadium-2028': ('Big news · Barrie', 'Pro soccer is coming <em>to downtown Barrie.</em>', 'Dec 6, 2026 · 6 min read'),
 'whats-coming-to-barrie-2026': ('Barrie development', 'Everything coming <em>to Barrie by 2029.</em>', 'Dec 2, 2026 · 6 min read'),
}
def card(slug):
    k, h3, m = CARDS[slug]
    return (f'<a class="card" href="/intel/{slug}.html"><div class="ph" style="--img:url(/img/thumbs/{slug}.jpg)"></div>'
            f'<div class="kicker">{k}</div><h3>{h3}</h3><div class="m">{m}</div></a>')

def page(slug, title, desc, kicker, h1, dek, read, body, more):
    h = HEAD
    h = re.sub(r'<title>.*?</title>', f'<title>{title} | Joshua Gleason</title>', h, flags=re.S)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h)
    h = h.replace('/intel/offset-mortgage-strategy.html"', f'/intel/{slug}.html"')
    main = f'''<main>
  <section class="hero">
    <div class="wrap">
      <div class="kicker">{kicker}</div>
      <h1>{h1}</h1>
      <p class="dek">{dek}</p>
      <div class="meta"><span>By <b>Joshua Gleason</b></span><span>December 21, 2026</span><span>{read}</span></div>
    </div>
  </section>

  <article>
{body}
  </article>

  <section class="more">
    <div class="kicker">More Market Intel</div>
    <div class="more-grid">
      {''.join(card(s) for s in more)}
    </div>
  </section>
</main>

'''
    open(ROOT + f'intel/{slug}.html', 'w').write(h + main + FOOT)

# ---------------------------------------------------------------- Fairgrounds
fair = f'''    <figure class="fig"><img src="/img/intel/barrie-fairgrounds-illustration.jpg" alt="Illustration of the old Barrie Fairgrounds and raceway beside Highway 400" loading="lazy"><figcaption>AI illustration of the site in its fair and raceway days, not a historical photo.</figcaption></figure>

    <p>For decades, the old Barrie Fairgrounds at Essa Road and Highway 400 has been the city&#39;s most famous empty lot. In 2022 it sold for $48 million, with plans for thousands of homes and towers up to 40 storeys. In November 2025 it sold again, out of receivership, for $34.22 million. Nobody else bid. Here&#39;s what happened, and what it tells us about land in Barrie.</p>

    <h2>55 acres, empty for decades</h2>
    <p>The site covers about 55 acres at 175 to 199 Essa Road and 50 Wood Street. It was home to the Barrie Fair from 1961, and Barrie Raceway ran there from 1971 until a tornado destroyed it in 1985. The fair later moved to the Essa Agriplex near Thornton. Today the land is vacant except for the Barrie Curling Club.</p>

    <h2>The plan: thousands of homes</h2>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">When</th><th scope="col">What happened</th></tr></thead>
        <tbody>
          <tr><td>2025</td><td>Revised concept: about 3,000 homes, 25 to 30 storeys</td></tr>
          <tr><td>2023–24</td><td>A bigger plan: 4,000+ homes and a school block. Council asks Ontario to fast-track it.</td></tr>
          <tr><td>2023</td><td>Application for 2,828 homes in nine towers, plus retail on Essa Road</td></tr>
          <tr><td>April 2022</td><td>Green World Construction (Digram Developments) buys the site for $48M</td></tr>
        </tbody>
      </table>
    </div>
    <p>It would have been one of the biggest developments in Barrie&#39;s history.</p>

    <h2>What went wrong</h2>
    <p>On January 10, 2025, Ontario declined to fast-track the project, sending the rezoning back to city council. By spring, council was still waiting on a revised plan, and no rezoning vote took place. On May 20, 2025, a court appointed a receiver to take over the land. Court documents say Green World repeatedly defaulted on payments to the former owner, Osmington, and failed to find other financing.</p>

    <h2>Bought for $48M, mostly on credit</h2>
    <div class="stats">
      <div><div class="l">Seller financing</div><div class="v">$48.0M</div><div class="s">Vendor take-back mortgage from Osmington</div></div>
      <div><div class="l">Second lender</div><div class="v">$13.3M</div><div class="s">MarshallZehr mortgage</div></div>
      <div><div class="l">Owed to MarshallZehr</div><div class="v">~$16.7M</div><div class="s">By mid-2025</div></div>
    </div>
    <p>Osmington took back a mortgage for the full purchase price. Green World paid it down to about $31.4 million before defaulting. The problem with raw land is that it doesn&#39;t pay its own interest. Without a rezoning, there was nothing to build, sell or borrow against.</p>

    <h2>Six buyers looked. Nobody bid.</h2>
    <p>The court-supervised sale opened in September 2025 with a $34.2 million opening offer already on the table. Six parties signed confidentiality agreements and reviewed the data room. Three said no and three never responded. The October 13 bid deadline passed with zero offers, and the sale closed on November 4, 2025 at $34,220,000. The buyer was a numbered company tied to an investor in MarshallZehr&#39;s loan.</p>

    <h2>Who got paid</h2>
    <p>Osmington, the first lender, was repaid in full, about $31.9 million, two days after closing. MarshallZehr, the second lender, received about $1.25 million on a debt of more than $16 million. Nothing was left for anyone else, and the receiver was discharged on May 20, 2026.</p>

    <h2>Why no one else bid</h2>
    <p>Buyers didn&#39;t reject Barrie. They passed on unapproved land carrying a long list of unknowns, in a slow market.</p>
    <h3>No zoning</h3>
    <p>The rezoning was never approved. A buyer would be starting the approval process over and carrying the land for years before building anything.</p>
    <h3>The creek</h3>
    <p>Hotchkiss Creek runs through the Wood Street part of the site. The 2023–24 plan set that land aside for stormwater management and open space, and anything near the creek needs approval from the Lake Simcoe Region Conservation Authority, whose 2024 floodplain mapping for Hotchkiss Creek uses Hurricane Hazel as the design storm. That means more studies, more time and less buildable land than the acreage suggests.</p>
    <h3>Servicing</h3>
    <p>A project of 3,000 homes needs serious sewer capacity. Barrie has started an environmental assessment to expand its wastewater treatment plant to serve growth to 2051, with the study expected to finish in December 2027 and construction after that. That isn&#39;t a confirmed roadblock for this site, but it&#39;s another piece of timing a buyer has to bet on.</p>
    <h3>Financing</h3>
    <p>A decade-long build that depends on condo presales is hard to fund right now, and land doesn&#39;t pay its own carrying costs while you wait.</p>

    <h2>Does $34.22M reflect land values?</h2>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">Measure</th><th scope="col">2022</th><th scope="col">2025</th></tr></thead>
        <tbody>
          <tr><td>Price</td><td>$48M</td><td>$34.22M</td></tr>
          <tr><td>Per acre (about 55 acres)</td><td>about $873K</td><td>about $622K</td></tr>
          <tr><td>Per potential home (about 3,000, never approved)</td><td>about $16,000</td><td>about $11,400</td></tr>
        </tbody>
      </table>
    </div>
    <p>That&#39;s about $14 million less, a 29% drop in roughly three years. But it was a forced, court-supervised sale of unzoned land, to a buyer connected to a lender protecting its loan. It shows what unapproved land is worth in this market, not what approved land is worth, so I&#39;d be careful treating it as a benchmark.</p>

    <h2>So when does something get built?</h2>
    <p>I found no record of council voting on the rezoning before the receivership, and no public plans from the new owner as of December 2026. Any new plan goes back to council, with fresh applications and public meetings before shovels go in the ground.</p>

    <div class="take">
      <h2>My take</h2>
      <p>Land is only worth what you can build on it, and what you can finance while you wait. The 2022 price assumed the approvals would come. When they didn&#39;t, the value went with them. It&#39;s still one of the best-located infill sites in Barrie, and the right plan, with financing and servicing lined up, could deliver a lot of housing. It just won&#39;t be soon.</p>
    </div>

    <div class="cta">
      <h2>Buying or selling in Barrie?</h2>
      <p>I&#39;ll walk you through what&#39;s happening in your part of the city and what it means for your plans. No pressure, no cost.</p>
      <div class="row">
        <a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a call</a>
        <a class="btn ghost" href="/sell/#market">See the market numbers →</a>
      </div>
    </div>

    <div class="sources">
      <h3>Sources</h3>
      <ol><li>Ontario Superior Court of Justice receivership records, 2025–2026, including the Receiver&#39;s Second Report (Oct. 16, 2025), Third Report (Nov. 26, 2025) and Discharge Certificate (May 20, 2026).</li><li>City of Barrie planning file D12-451.</li><li><a href="https://storeys.com/digram-developments-barrie-fairgrounds-redevelopment-receivership/" target="_blank" rel="noopener">Storeys: Digram Developments Barrie Fairgrounds receivership</a>; <a href="https://urbantoronto.ca/news/2025/09/55-acre-barrie-site-essa-and-highway-400-offered-redevelopment.59418" target="_blank" rel="noopener">UrbanToronto: 55-acre Barrie site offered for redevelopment</a>; BarrieToday; CTV News Barrie; blogTO.</li><li><a href="https://barrietoday.com/local-news/barrie-curling-clubs-fairgrounds-talks-swept-into-new-year-7961464" target="_blank" rel="noopener">BarrieToday: Wood Street lands and Hotchkiss Creek in the proposed plan</a>.</li><li><a href="https://lsrca.on.ca/wp-content/uploads/2024/04/2023-Barrie-Hydraulics-FPM-Report-Body-AODA.pdf" target="_blank" rel="noopener">Lake Simcoe Region Conservation Authority: Barrie Creeks Regulatory Floodplain Report (2024)</a>.</li><li><a href="https://www.barrie.ca/planning-building-infrastructure/infrastructure/infrastructure-projects/wastewater-treatment-facility-expansion-upgrades-ea" target="_blank" rel="noopener">City of Barrie: Wastewater Treatment Facility Expansion &amp; Upgrades EA</a>.</li></ol>
      <p class="disc">As of December 21, 2026. Figures per court and public records; per-acre and per-home figures are my own estimates. Opinions are my own and not investment advice. {DISC_RE}</p>
    </div>'''
page('barrie-fairgrounds-sale',
     'Barrie&#39;s Fairgrounds Sold for $14M Less. Here&#39;s Why.',
     'The old Barrie Fairgrounds sold for $48M in 2022 and $34.22M out of receivership in 2025, with no other bids. What happened, and what it says about land in Barrie.',
     'Barrie development', 'Barrie&#39;s most famous empty lot <em>sold for $14M less.</em>',
     '$48 million in 2022. $34.2 million in 2025. Nobody else bid. Here&#39;s what happened to the old Barrie Fairgrounds, and what it tells us about land values, zoning and housing in Barrie.',
     '7 min read', fair, ['wasaga-beach-whats-coming', 'smith-manoeuvre-millionaire', 'whats-coming-to-barrie-2026'])

# ---------------------------------------------------------------- Wasaga
wasaga = f'''    <figure class="fig"><img src="/img/intel/wasaga-beach-concept-illustration.jpg" alt="AI illustration of the Destination Wasaga concept at Beach Area 1, drawn as blueprint buildings over the beach" loading="lazy"><figcaption>AI illustration based on the Destination Wasaga concept plan. Not an official rendering or an approved design.</figcaption></figure>

    <p>The old strip at Beach Area 1 is gone. A Costco just opened. A Marriott, a new boardwalk and a lot of debate are next. Wasaga Beach is trying to turn a summer day-trip beach into a four-season destination, and the next few years will decide whether it works.</p>

    <h2>A summer town going year-round</h2>
    <div class="stats">
      <div><div class="l">Population</div><div class="v">24,862</div><div class="s">Up 20.3% in five years (2021 census)</div></div>
      <div><div class="l">From Ontario</div><div class="v">$38M</div><div class="s">For Beach Drive, Nancy Island and the plan</div></div>
      <div><div class="l">The beach</div><div class="v">14 km</div><div class="s">The longest freshwater beach in the world</div></div>
    </div>
    <p>Wasaga is one of Canada&#39;s fastest-growing towns, and most new residents moved from elsewhere in Ontario. The goal now is a real downtown, with a hotel, events and year-round business. The town says it attracted $506 million in public and private investment over the last four years.</p>

    <h2>The Main End is gone</h2>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">When</th><th scope="col">What happened</th></tr></thead>
        <tbody>
          <tr><td>Spring 2025</td><td>The Funnel Tunnel, Shore Store, Bananas and the rest come down</td></tr>
          <tr><td>November 2024</td><td>Stonebridge wins the bid and agrees to pay $14M for five acres of the strip</td></tr>
          <tr><td>2018 and 2022</td><td>Two developer deals fall through</td></tr>
          <tr><td>2015</td><td>The town buys most of the beachfront businesses at Beach Area 1 for $13.8M</td></tr>
        </tbody>
      </table>
    </div>
    <p>Owning the strip wasn&#39;t cheap: about $11 million in loan payments and operating costs from 2015 to 2022, by the town&#39;s own count.</p>

    <h2>Under construction: a village and a raised road</h2>
    <figure class="fig"><img src="/img/intel/wasaga-stonebridge-rendering.jpg" alt="Rendering of Stonebridge's three-storey townhomes with shops on the ground floor near the beach in Wasaga Beach" loading="lazy"><figcaption>Rendering: Stonebridge Building Group. Proposed design; may change.</figcaption></figure>
    <h3>The village</h3>
    <p>Stonebridge is building about 150 homes and 31 shops: three-storey townhomes with rooftop access, some of them live-work units with a shop on the ground floor. Phase one of five started in 2025.</p>
    <h3>Beach Drive</h3>
    <p>Beach Drive is being raised about five feet to stop the flooding, with new pipes and storm sewers. The province is paying $10.9 million, and the town expects the work to be done in 2027.</p>

    <h2>A $60M Marriott on the beach</h2>
    <figure class="fig"><img src="/img/intel/wasaga-marriott-rendering.jpg" alt="Rendering of the proposed Marriott hotel on Beach Drive at Beach Area 1, Wasaga Beach" loading="lazy"><figcaption>Rendering of the proposed Marriott: Town of Wasaga Beach / Sunray Group. Proposed design; may change.</figcaption></figure>
    <p>The hotel would have about 160 rooms, plus a year-round restaurant, spa and event space. The budget has grown from a $45 million-plus plan at first to about $60 million.</p>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">When</th><th scope="col">Milestone</th></tr></thead>
        <tbody>
          <tr><td><strong>Now</strong></td><td><strong>After council amended the deal in September 2026: building permit by April 1, 2027, hotel done by September 2030</strong></td></tr>
          <tr><td>September 1, 2026</td><td>The original deadline to start construction</td></tr>
          <tr><td>October 2024</td><td>Sunray Group signs on to build at Beach Area 1</td></tr>
        </tbody>
      </table>
    </div>

    <h2>Already open: a Costco and a casino</h2>
    <div class="stats">
      <div><div class="l">Costco</div><div class="v">Nov. 2026</div><div class="s">$50M, about 370 jobs</div></div>
      <div><div class="l">Playtime Casino</div><div class="v">Nov. 2022</div><div class="s">$34.3M, 140 jobs</div></div>
    </div>
    <p>No more driving to Barrie for Costco: it opened at Highway 26 and Mosley Street to lineups that started at 3 a.m. The casino pays the town a share of its gaming revenue every quarter. Big retailers pick towns where they see long-term growth, which is a signal in itself.</p>

    <h2>Destination Wasaga: the 10-year vision</h2>
    <div class="stats">
      <div><div class="l">New boardwalk</div><div class="v">4.5 km</div><div class="s">Along the beach</div></div>
      <div><div class="l">Bike paths</div><div class="v">3.2 km</div><div class="s">New routes</div></div>
      <div><div class="l">Parkland</div><div class="v">250 ha</div><div class="s">New and improved</div></div>
    </div>
    <p>Ideas on the table include a music hall, a river marina, an amusement deck and more year-round events. Nancy Island, the War of 1812 site, is getting $25 million from the province. These are concepts, not approvals: each project still has to go to council one at a time.</p>

    <h2>Reality check: plans aren&#39;t promises</h2>
    <h3>The hotel slipped</h3>
    <p>Construction was supposed to start by September 2026. The deadline is now a building permit by April 2027.</p>
    <h3>The beach land is contested</h3>
    <p>Ontario took about 60 hectares out of the provincial park to hand to the town, and thousands of people objected.</p>
    <h3>It&#39;s in court</h3>
    <p>Environmental groups went to Federal Court over protection for the endangered piping plover.</p>
    <h3>Voters backed it</h3>
    <p>Mayor Brian Smith was re-elected in October 2026 with 51% of the vote.</p>

    <h2>The housing market: prices cooled while the town builds</h2>
    <div class="stats">
      <div><div class="l">Average price</div><div class="v">$691K</div><div class="s">Jan. to Sept. 2026</div></div>
      <div><div class="l">Median, 2024</div><div class="v">$714K</div><div class="s">Jan. to Aug.</div></div>
      <div><div class="l">Median, 2026</div><div class="v">$634K</div><div class="s">Jan. to Aug.</div></div>
    </div>
    <p>Buyers have more room to negotiate, and homes are taking longer to sell than two years ago.</p>

    <div class="take">
      <h2>My take</h2>
      <p>The town is changing faster than prices are. If the plans land, today could look like a good time to have bought. If they stall, you still own in a growing beach town. That&#39;s my opinion, not a prediction, and prices can go down as well as up.</p>
    </div>

    <div class="cta">
      <h2>Thinking about Wasaga?</h2>
      <p>Buying, selling or financing a place near the beach, I&#39;ll walk you through what&#39;s coming and what it could mean for you.</p>
      <div class="row">
        <a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a call</a>
        <a class="btn ghost" href="/buy/">Start your search →</a>
      </div>
    </div>

    <div class="sources">
      <h3>Sources</h3>
      <ol><li>Statistics Canada, 2021 Census.</li><li>Province of Ontario funding announcements (May 2025).</li><li>Town of Wasaga Beach: Beach Area 1, Beach Drive, Destination Wasaga Master Plan (Sept. 24, 2026), council agenda (Sept. 21, 2026) and updates, 2024–2026.</li><li>Stonebridge Building Group; Sunray Group; Gateway Casinos; OLG.</li><li>Hamilton Spectator (2017); Global News (2018); Cottage Life (Jan. 2025); CTV News Barrie (2025); CP24 (Nov. 21, 2026); Collingwood Today (Oct. 27, 2026); The Narwhal; Ontario Nature; Environmental Registry of Ontario.</li><li>TRREB Simcoe County Market Watch, Sept. 2026 (Wasaga Beach year to date); Locations North Wasaga Beach report, Aug. 2026 (year-to-date median).</li></ol>
      <p class="disc">As of December 21, 2026. Plans, dates and designs may change. Statistics based in whole or in part on MLS® System data owned by the Toronto Regional Real Estate Board (TRREB); not guaranteed accurate. Opinions are my own. {DISC_RE}</p>
    </div>'''
page('wasaga-beach-whats-coming',
     'Wasaga Beach Won&#39;t Look Like This for Long',
     'The old Wasaga Beach strip is gone, a Costco just opened, and a $60M Marriott, a new boardwalk and the Destination Wasaga plan are next. What is coming and what it means for buyers.',
     'Wasaga Beach', 'Wasaga Beach <em>won&#39;t look like this for long.</em>',
     'The old strip is gone. A Costco just opened. A $60 million Marriott, a new boardwalk and a lot of debate are next. Here&#39;s what&#39;s coming to Wasaga Beach, and what it could mean for buyers.',
     '7 min read', wasaga, ['barrie-fairgrounds-sale', 'smith-manoeuvre-millionaire', 'whats-coming-to-barrie-2026'])

# ---------------------------------------------------------------- Smith
smith = f'''    <figure class="fig"><img src="/img/intel/smith-manoeuvre-chart.jpg" alt="Chart over 30 years: the mortgage falls to zero around year 22, the HELOC investment loan rises to $500,000, and the investment portfolio grows to about $1.67 million" loading="lazy"><figcaption>Illustration: $500K mortgage, 7% assumed return. Assumptions below.</figcaption></figure>

    <h2>The best wealth tool most Canadians never use</h2>
    <p>In Canada, the interest on your home mortgage isn&#39;t tax deductible. You pay it with after-tax dollars and get nothing back at tax time. But the interest on money you borrow to earn income is deductible, under paragraph 20(1)(c) of the Income Tax Act. The Smith Manoeuvre slowly turns the first kind of debt into the second, and builds an investment portfolio along the way.</p>

    <h2>How it works</h2>
    <h3>1. Make your regular payment</h3>
    <p>Your normal mortgage payment. Nothing extra.</p>
    <h3>2. Room opens up</h3>
    <p>With a readvanceable mortgage (a mortgage and HELOC in one), the principal you just paid becomes available on your HELOC.</p>
    <h3>3. Invest it</h3>
    <p>Borrow that room and buy investments that pay income, like dividends or interest.</p>
    <h3>4. Write off the interest</h3>
    <p>Because you borrowed to earn income, the HELOC interest is tax deductible.</p>
    <h3>5. Put the refund on the mortgage</h3>
    <p>Your tax refund goes onto the mortgage as a prepayment, which opens up even more room.</p>
    <h3>6. Repeat</h3>
    <p>Every month, until the mortgage is gone. The total debt stays the same, but more and more of it becomes deductible.</p>

    <h2>The example</h2>
    <div class="stats">
      <div><div class="l">Mortgage</div><div class="v">$500K</div><div class="s">4.5%, 25-year amortization, $2,767/mo</div></div>
      <div><div class="l">Household</div><div class="v">$150K</div><div class="s">Two earners at $75K, 29.65% tax rate</div></div>
      <div><div class="l">Assumed return</div><div class="v">7%</div><div class="s">HELOC at 5.25%</div></div>
    </div>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">Year</th><th scope="col">Mortgage left</th><th scope="col">HELOC (deductible)</th><th scope="col">Tax refund</th><th scope="col">Portfolio</th><th scope="col">Net</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>$489K</td><td>$11K</td><td>$79</td><td>$12K</td><td>$350</td></tr>
          <tr><td>5</td><td>$437K</td><td>$63K</td><td>$860</td><td>$75K</td><td>$11K</td></tr>
          <tr><td>10</td><td>$351K</td><td>$149K</td><td>$2.1K</td><td>$205K</td><td>$56K</td></tr>
          <tr><td>15</td><td>$236K</td><td>$264K</td><td>$3.9K</td><td>$422K</td><td>$158K</td></tr>
          <tr><td>20</td><td>$81K</td><td>$419K</td><td>$6.2K</td><td>$774K</td><td>$355K</td></tr>
          <tr><td>25</td><td>$0</td><td>$500K</td><td>$7.8K</td><td>$1.19M</td><td>$690K</td></tr>
          <tr><td><strong>30</strong></td><td><strong>$0</strong></td><td><strong>$500K</strong></td><td><strong>$7.8K</strong></td><td><strong>$1.67M</strong></td><td><strong>$1.17M</strong></td></tr>
        </tbody>
      </table>
    </div>
    <p>The mortgage is paid off at 22 years and 2 months instead of 25, about 34 months early, because every refund goes against it. The portfolio passes $1 million in year 23. At year 30 you still owe the $500,000 on the HELOC, so the net is about $1.17 million.</p>

    <h2>The honest math</h2>
    <p>It isn&#39;t free. You pay the HELOC interest as you go. After your refund, that&#39;s about $170 a month in year 5, $764 a month in year 15 and $1,539 a month once the mortgage is gone.</p>
    <div class="stats">
      <div><div class="l">Same money, invested on its own</div><div class="v">$499K</div><div class="s">At year 30</div></div>
      <div><div class="l">With the Smith Manoeuvre</div><div class="v red">$1.17M</div><div class="s">At year 30, after repaying the HELOC</div></div>
    </div>
    <div class="callout"><p><strong>Fair comparison.</strong> In both cases the household spends exactly the same amount each month. One family just invests the money it would have spent on HELOC interest. The other runs the Smith Manoeuvre. The difference is about $670,000, before tax on investment income and gains.</p></div>

    <h2>Other ways to run it</h2>
    <h3>Own a rental? The cash flow dam</h3>
    <p>Put your rental income onto your home mortgage, which opens room on your HELOC. Then pay the rental&#39;s expenses from the HELOC. Because it&#39;s for an income property, that interest is deductible, and your home debt shrinks much faster than with payments alone.</p>
    <h3>Already have investments? The debt swap</h3>
    <p>Sell non-registered investments, pay down the mortgage, then borrow back and rebuy. Watch for capital gains when you sell.</p>

    <h2>Not a loophole. It&#39;s in the law.</h2>
    <div class="tbl">
      <table>
        <thead><tr><th scope="col">When</th><th scope="col">What</th></tr></thead>
        <tbody>
          <tr><td>2024</td><td>CRA updates its interest deductibility guidance (Folio S3-F6-C1). The rule still stands.</td></tr>
          <tr><td>2009</td><td>The Supreme Court of Canada (Lipson) calls that kind of interest deduction &ldquo;unimpeachable&rdquo;</td></tr>
          <tr><td>2001</td><td>The Supreme Court of Canada (Singleton) upholds deducting interest on money borrowed to invest</td></tr>
          <tr><td>1984</td><td>Canadian Fraser Smith puts the strategy to work. In use ever since.</td></tr>
        </tbody>
      </table>
    </div>
    <p>The courts tested the principle the strategy relies on, not the strategy by name. Set up properly, it works within the rules.</p>

    <h2>Do it right, or don&#39;t do it</h2>
    <h3>Invest for income</h3>
    <p>Choose dividend- or interest-paying investments. CRA&#39;s guidance says an expectation of capital gains alone doesn&#39;t count.</p>
    <h3>Keep it separate</h3>
    <p>The HELOC is for investing only. One personal purchase muddies the deduction.</p>
    <h3>You need equity</h3>
    <p>A readvanceable mortgage needs at least 20% equity in your home.</p>
    <h3>Leverage cuts both ways</h3>
    <p>Markets drop, and you owe the loan either way. This is a long-term strategy for people with steady income.</p>
    <h3>Build the right team</h3>
    <p>Work with an accountant and a licensed investment advisor. I set up the mortgage side.</p>

    <div class="take">
      <h2>My take</h2>
      <p>For the right household, this is one of the most powerful wealth tools in Canada, and it starts with the right mortgage. Most mortgages can&#39;t do it. If you have steady income, real equity and a long time horizon, it&#39;s worth seeing what it could look like with your numbers.</p>
    </div>

    <div class="cta">
      <h2>Could your mortgage do this?</h2>
      <p>I&#39;ll check whether your mortgage can be set up for it, and run what it could look like with your numbers. Free.</p>
      <div class="row">
        <a class="btn" href="{CAL}" target="_blank" rel="noopener">Book a call</a>
        <a class="btn ghost" href="/mortgages/">See mortgage options →</a>
      </div>
    </div>

    <div class="sources">
      <h3>Assumptions and sources</h3>
      <ol><li>$500,000 mortgage at 4.5%, 25-year amortization, semi-annual compounding, $2,767 a month.</li><li>HELOC at 5.25%; interest paid monthly from household cash flow; tax refund applied to the mortgage once a year.</li><li>$150,000 household income as two earners at $75,000; 29.65% combined federal and Ontario marginal rate (2026).</li><li>7% assumed average annual return, reinvested, before tax on investment income and gains. Rates held steady for the whole period, which they won&#39;t be.</li><li>Comparison: both households spend the same each month; the other household invests the after-tax HELOC interest instead.</li><li>Income Tax Act, paragraph 20(1)(c); CRA Income Tax Folio S3-F6-C1, Interest Deductibility; Singleton v. Canada, 2001 SCC 61; Lipson v. Canada, 2009 SCC 1; Fraser Smith, <em>The Smith Manoeuvre</em>.</li></ol>
      <p class="disc">For illustration only, not a guarantee. Returns are assumed, and investing with borrowed money can magnify losses as well as gains. Not tax or investment advice; speak with a qualified tax professional and a licensed investment advisor. Not a commitment to lend; all mortgages are subject to approval. {DISC_RE}</p>
    </div>'''
page('smith-manoeuvre-millionaire',
     'How Your Mortgage Could Make You a Millionaire: The Smith Manoeuvre',
     'The Smith Manoeuvre turns non-deductible mortgage interest into tax-deductible investment debt. How it works, the real numbers on a $500K mortgage, the honest cost and the rules.',
     'Mortgage strategy', 'How your mortgage <em>could make you a millionaire.</em>',
     'The Smith Manoeuvre has been around since 1984, and most Canadian homeowners have never heard of it. Here&#39;s how it works, the real numbers on a $500K mortgage, what it costs and who it&#39;s for.',
     '8 min read', smith, ['offset-mortgage-strategy', 'barrie-fairgrounds-sale', 'wasaga-beach-whats-coming'])
print('built')

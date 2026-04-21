"""Build all Palliser Grid pages."""
from pathlib import Path
from partials import head, nav_html, FOOTER_HTML

OUT = Path(__file__).resolve().parent.parent

def write(name: str, title: str, desc: str, active: str, body: str):
    html = head(title, desc) + "\n" + nav_html(active) + "\n<main id=\"main\">\n" + body + "\n</main>\n" + FOOTER_HTML
    (OUT / name).write_text(html, encoding="utf-8")
    print(f"wrote {name}: {len(html):,} bytes")


# ============================================================
# HOME
# ============================================================

INDEX = '''
<section class="hero" aria-label="Introduction">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="hero-bg-image" style="background-image:url('assets/img/hero-prairie.png')" aria-hidden="true"></div>
  <div class="hero-grid-overlay" aria-hidden="true"></div>
  <div class="hero-noise" aria-hidden="true"></div>
  <div class="container hero-inner">
    <div class="hero-eyebrow-row">
      <span class="eyebrow">Vulcan County · Alberta · Canada</span>
    </div>
    <h1>Low-Carbon AI,<br>Owned by Alberta Farmers.</h1>
    <p class="lead">Palliser Grid is building a 5&nbsp;GW renewable-powered AI data centre corridor in the Palliser Triangle — grounded in generational farmland, local water rights, and a grid position no one else in Alberta can replicate.</p>
    <div class="hero-cta-row">
      <a href="opportunity.html" class="btn btn-primary">Explore the Opportunity <span aria-hidden="true">→</span></a>
      <a href="founder.html" class="btn btn-outline">Meet the Founder</a>
    </div>
  </div>
</section>

<section aria-label="Key figures">
  <div class="container">
    <div class="hero-counters">
      <div class="counter reveal">
        <div class="counter-value tabular"><span data-count="400" data-suffix="">0</span><span class="unit">MW</span></div>
        <div class="counter-label">Phase 1 capacity</div>
      </div>
      <div class="counter reveal">
        <div class="counter-value tabular"><span data-count="5" data-suffix="">0</span><span class="unit">GW</span></div>
        <div class="counter-label">Corridor vision</div>
      </div>
      <div class="counter reveal">
        <div class="counter-value tabular"><span data-count="5500" data-suffix="">0</span><span class="unit">ac-ft</span></div>
        <div class="counter-label">BRID water amendment secured</div>
      </div>
      <div class="counter reveal">
        <div class="counter-value tabular"><span data-count="850" data-suffix="">0</span><span class="unit">acres</span></div>
        <div class="counter-label">Rezoning in progress</div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Why here, why now</span>
      <h2 class="section-title mt-4">Alberta has the AI power gap. Palliser Grid fills it.</h2>
    </div>
    <div class="grid-3 mt-16">
      <article class="card card-accent-top reveal">
        <h3>Alberta's AI power bottleneck.</h3>
        <p><strong>21.2&nbsp;GW</strong> of proposed data centre load sits in the AESO queue; only <strong>1,200&nbsp;MW</strong> was allocated in Phase 1. Palliser Grid is positioned for Phase 2 with a structurally stronger thesis.</p>
      </article>
      <article class="card card-accent-top reveal">
        <h3>A congestion-relief project, not another load.</h3>
        <p>The Cassils–Bowmanton–Whitla path is congested <strong>61% of hours</strong>, contributing to roughly <strong>1.5&nbsp;TWh/yr</strong> of renewable curtailment across southern Alberta. Palliser Grid absorbs curtailed energy and pays demand tariffs that fund transmission upgrades.</p>
      </article>
      <article class="card card-accent-top reveal">
        <h3>Bill 8 / Bill 12 ready.</h3>
        <p>Self-supplied generation design qualifies for queue priority under Bill 8 and the lower-end <strong>1–2% sliding-scale levy</strong> under Bill 12.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-sm" aria-label="Platform">
  <div class="container">
    <div class="split reveal">
      <div>
        <img class="split-img" src="assets/img/solar-sheep.png" alt="Solar panels on Alberta farmland — agrivoltaics design that keeps land productive.">
      </div>
      <div>
        <span class="eyebrow">The Platform</span>
        <h2 class="section-title mt-4">A full-stack clean energy &amp; compute platform.</h2>
        <div class="feature-list">
          <div class="feature-item"><h4>Renewable-powered compute</h4><p>Wind, solar, pumped hydro, and grid-forming LFP battery storage — integrated behind a single campus.</p></div>
          <div class="feature-item"><h4>Hybrid direct liquid cooling at 0.5&nbsp;L/kWh</h4><p>72% less water per kWh than the 1.8&nbsp;L/kWh industry average.</p></div>
          <div class="feature-item"><h4>5,500 ac-ft/yr water draw amendment secured</h4><p>Through the Bow River Irrigation District — ~6.78 billion litres/year, 3× Phase 1 projected consumption.</p></div>
          <div class="feature-item"><h4>240&nbsp;kV substation interconnection</h4><p>Speed-to-market ready. Up to 600&nbsp;MW DTS (N-1) and 200&nbsp;MW STS (N-0) per AltaLink pre-SASR.</p></div>
        </div>
      </div>
    </div>
  </div>
</section>

<img src="assets/img/transmission.png" alt="High-voltage transmission lines crossing Alberta prairie at golden hour." class="full-bleed-image reveal">

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Phased build</span>
      <h2 class="section-title mt-4">From 400 MW to 2 GW — three deliberate stages.</h2>
      <p class="lead mt-6">Click any phase to expand.</p>
    </div>
    <div class="phase-strip mt-16">
      <article class="phase-card reveal" tabindex="0" aria-label="Phase 1 — Hyperscale Foundation">
        <div class="phase-num">Phase · 01</div>
        <h3>First Hyperscale Foundation</h3>
        <p class="phase-summary">400&nbsp;MW AI data centre, 240&nbsp;kV substation, LFP BESS, thermal-management reservoir. First close target mid-2026; first power 2027.</p>
        <div class="phase-expand">
          <ul>
            <li>500 MW scenario already modelled with 100 MW recip gas + 1,600 MWh LFP BESS.</li>
            <li>Net DTS draw ~300–334 MW vs. 600 MW available.</li>
            <li>Hybrid direct liquid cooling at 0.5&nbsp;L/kWh.</li>
            <li>Targeted first close: June 15, 2026.</li>
          </ul>
        </div>
        <span class="phase-toggle"><span>Expand</span><span class="icon" aria-hidden="true">＋</span></span>
      </article>
      <article class="phase-card reveal" tabindex="0" aria-label="Phase 2 — AI Corridor Expansion">
        <div class="phase-num">Phase · 02</div>
        <h3>AI Corridor Expansion</h3>
        <p class="phase-summary">Scale to 1&nbsp;GW. Pumped hydro off BRID reservoir, expanded BESS, multi-tenant campuses, agrivoltaics.</p>
        <div class="phase-expand">
          <ul>
            <li>Pumped hydro using BRID reservoir elevation.</li>
            <li>Design solar projects that unlock agrivoltaics potential.</li>
            <li>Multi-tenant hyperscale campuses.</li>
            <li>~4.4 billion litres/year water consumption at 1 GW full buildout.</li>
          </ul>
        </div>
        <span class="phase-toggle"><span>Expand</span><span class="icon" aria-hidden="true">＋</span></span>
      </article>
      <article class="phase-card reveal" tabindex="0" aria-label="Phase 3 — Full Regional Clean Grid">
        <div class="phase-num">Phase · 03</div>
        <h3>Full Regional Clean Grid</h3>
        <p class="phase-summary">2&nbsp;GW AI ecosystem. 1–1.5&nbsp;GW long-duration storage. 1.5&nbsp;GW transmission. 4–5&nbsp;GW solar and wind.</p>
        <div class="phase-expand">
          <ul>
            <li>Integrated AI + clean-energy ecosystem at regional scale.</li>
            <li>Long-duration storage at 1–1.5 GW.</li>
            <li>1.5 GW of interconnected transmission across the corridor.</li>
            <li>4–5 GW of new solar and wind generation.</li>
          </ul>
        </div>
        <span class="phase-toggle"><span>Expand</span><span class="icon" aria-hidden="true">＋</span></span>
      </article>
    </div>
    <div class="mt-12 reveal"><a href="phases.html" class="arrow-link">See the full phased build</a></div>
  </div>
</section>

<section class="section" style="background:linear-gradient(180deg,#1A1A1C 0%,#222224 100%);">
  <div class="container">
    <div class="grid-2 reveal" style="grid-template-columns: 1.05fr 1fr; align-items:center;">
      <div class="card-quote">
        <span class="eyebrow">Community first</span>
        <h2 class="section-title mt-4">This is our home. The benefits stay here.</h2>
        <p class="mt-6">From day one we've walked the fence lines. Ongoing face-to-face meetings with landowners and local communities, a public hearing held April 1, 2026, and direct-concerns contact lines for neighbours. Local farmers get first right to invest in Round 1.</p>
      </div>
      <div>
        <div class="chip-row">
          <span class="chip"><span class="dot"></span>100–120 permanent FTE per 500 MW</span>
          <span class="chip"><span class="dot"></span>$18M+ combined annual impact per 500 MW</span>
          <span class="chip"><span class="dot"></span>Community Benefit Agreement</span>
        </div>
        <p class="mt-10 text-cloud">Current farmland tax on 850 acres: <strong>~$2,400/yr</strong>. Phase 1 combined local impact: <strong>over 5,300×</strong> that number. <a class="arrow-link" href="community.html" style="margin-left:8px;">Community impact</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Who this is for</span>
      <h2 class="section-title mt-4">A project built for three audiences.</h2>
    </div>
    <div class="tabs-group mt-12 reveal">
      <div class="tabs" role="tablist" aria-label="Audience">
        <button class="tab-btn active" data-tab="tenants" role="tab" aria-selected="true">Hyperscale Tenants</button>
        <button class="tab-btn" data-tab="investors" role="tab" aria-selected="false">Infrastructure Investors</button>
        <button class="tab-btn" data-tab="community" role="tab" aria-selected="false">Landowners &amp; Community</button>
      </div>
      <div class="tab-panels">
        <div class="tab-panel active" data-panel="tenants" role="tabpanel">
          <div>
            <h3>Shovel-ready low-carbon compute.</h3>
            <ul class="mt-6">
              <li>240 kV substation, 600 MW DTS under N-1, 200 MW STS under N-0.</li>
              <li>Secured 5,500 acre-feet/year water amendment — 3× Phase 1 need.</li>
              <li>Hybrid direct liquid cooling at 0.5 L/kWh WUE.</li>
            </ul>
            <a href="site.html" class="arrow-link mt-10" style="display:inline-flex;margin-top:32px;">Site &amp; infrastructure</a>
          </div>
          <img src="assets/img/datacenter.png" alt="Data centre aisle with amber accent lighting." class="split-img">
        </div>
        <div class="tab-panel" data-panel="investors" role="tabpanel">
          <div>
            <h3>A Phase-2 AESO thesis, de-risked early.</h3>
            <ul class="mt-6">
              <li>Round 1 seed: C$2.5M–$3.5M. First close target June 15, 2026.</li>
              <li>Prior package anchored at C$160M pre-money for the C$17M Round 2.</li>
              <li>HoldCo → ProjectCo structure; institutional-grade diligence materials underway.</li>
            </ul>
            <a href="invest.html" class="arrow-link" style="display:inline-flex;margin-top:32px;">Investor page</a>
          </div>
          <img src="assets/img/bess.png" alt="Rows of LFP battery storage racks." class="split-img">
        </div>
        <div class="tab-panel" data-panel="community" role="tabpanel">
          <div>
            <h3>Local profits. Local jobs. Local say.</h3>
            <ul class="mt-6">
              <li>100–120 permanent FTE per 500 MW via tenants; $7.5M–$12M+ annual payroll per step.</li>
              <li>Community Benefit Agreement shaped with adjacent local communities.</li>
              <li>Farmers first in Round 1. 100% Alberta-owned at formation.</li>
            </ul>
            <a href="community.html" class="arrow-link" style="display:inline-flex;margin-top:32px;">Community impact</a>
          </div>
          <img src="assets/img/irrigation.png" alt="Irrigation canal cutting through Alberta wheat fields." class="split-img">
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="split reveal">
      <div>
        <img src="assets/img/founder-eric.jpg" alt="Eric Steeves on family grassland in Vulcan County, Alberta, with sheep grazing in the background." class="split-img" style="aspect-ratio: 3/4;">
      </div>
      <div>
        <span class="eyebrow">Founder</span>
        <h2 class="section-title mt-4">Built by a farmer, for farming country.</h2>
        <div class="pull-quote mt-10">
          <p>"Rather than closing the door on this opportunity, I believe there's a sustainable way forward — one that powers the next generation of AI while giving farming communities a much-needed boost."</p>
          <cite>Eric Steeves · Founder, Palliser Grid</cite>
        </div>
        <a href="founder.html" class="arrow-link" style="display:inline-flex;margin-top:32px;">Read the full story</a>
      </div>
    </div>
  </div>
</section>

'''

# ============================================================
# OPPORTUNITY
# ============================================================

OPPORTUNITY = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">The Thesis</span>
    <h1 class="mt-6">Alberta's best-positioned AI data centre site.</h1>
    <p class="lead mt-6">Record demand. Constrained grid. Stranded renewables. Palliser Grid converts the friction into low-carbon compute — and into revenue that upgrades the transmission network.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split reveal">
      <div>
        <span class="eyebrow">01 · The Alberta window</span>
        <h2 class="section-title mt-4">21.2 GW in queue. 1,200 MW allocated.</h2>
        <p class="mt-8 text-cloud">AESO's Phase 1 data-centre allocation sits at just 1,200 MW — against a proposed pipeline of 21.2 GW. The gap is the thesis. We are building for Phase 2 with a site that solves more problems than it creates.</p>
      </div>
      <img class="split-img" src="assets/img/substation.png" alt="Electrical substation silhouetted at dusk.">
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="split reverse reveal">
      <div>
        <span class="eyebrow">02 · Southern Alberta advantage</span>
        <h2 class="section-title mt-4">300+ sunny days. Constant wind. Cool climate.</h2>
        <p class="mt-8 text-cloud">Our site sits next door to Canada's largest solar facility (<strong>Travers Solar, 465 MW</strong>) and 249 wind turbines spinning for <strong>795 MW</strong> of nameplate capacity. Four to five cold months deliver a natural free-cooling advantage that lowers PUE year-round.</p>
      </div>
      <img class="split-img" src="assets/img/wind.png" alt="Wind turbines on Alberta prairie at sunset.">
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">03 · Transmission as a feature</span>
      <h2 class="section-title mt-4">The CBW path is congested 61% of hours.</h2>
      <p class="lead mt-6">We convert curtailed renewable energy into AI compute and pay the demand tariffs that fund congestion relief for the region.</p>
    </div>
    <div class="table-wrap mt-12 reveal">
      <table class="data-table">
        <thead>
          <tr><th>Line</th><th>Congested Hours</th><th>Annual Curtailment</th></tr>
        </thead>
        <tbody>
          <tr><td>CBW Path (Cassils–Bowmanton–Whitla)</td><td>61%</td><td>1,380,000 MWh</td></tr>
          <tr><td>924L (Milo)</td><td>10%</td><td>41,000 MWh</td></tr>
          <tr><td>927L (Milo)</td><td>9%</td><td>37,000 MWh</td></tr>
          <tr><td>935L (Milo)</td><td>2%</td><td>6,000 MWh</td></tr>
          <tr><td>9L59 (Anderson)</td><td>11%</td><td>36,000 MWh</td></tr>
          <tr class="table-total"><td><strong>Southern Alberta total</strong></td><td></td><td><strong>~1,500,000 MWh</strong></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">04 · Regulatory alignment</span>
        <h2 class="section-title mt-4">Bill 8. Bill 12. Built for the new rules.</h2>
        <p class="mt-6 text-cloud">Self-supply generation design qualifies for queue priority under <strong>Bill 8</strong>. Bill 12 places us on the <strong>lower end of the 1–2% sliding-scale levy</strong>. AESO <strong>LLWG-2A</strong> engagement underway in Q2 2026.</p>
      </div>
      <div>
        <span class="eyebrow">05 · Comparable projects</span>
        <h2 class="section-title mt-4">The only project that does all of it.</h2>
        <p class="mt-6 text-cloud">Wonder Valley (Grande Prairie), GLDC (Sturgeon County, 970&nbsp;MW), and Synapse (Olds, 1.4&nbsp;GW natural gas) all pick a lane. Palliser Grid is the only project combining farmer-led ownership, secured water, a congestion-relieving grid location, hybrid cooling, and BESS-forward grid services.</p>
      </div>
    </div>
  </div>
</section>
'''

# ============================================================
# SITE
# ============================================================

SITE = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Site &amp; Infrastructure</span>
    <h1 class="mt-6">850 acres. Secured water. Shovel-ready posture.</h1>
    <p class="lead mt-6">A consolidated footprint in Vulcan County — with neighbours who already run the land, the water, and the wires.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">Location</span>
        <h3 class="mt-4">~2 hours south of Calgary.</h3>
        <p class="mt-4 text-cloud">Adjacent to Travers Reservoir and the Bow River Irrigation District. Rezoning application filed with Vulcan County; council review anticipated May 2026.</p>
      </div>
      <div>
        <span class="eyebrow">Land</span>
        <h3 class="mt-4">~850 acres (340 hectares) under rezoning.</h3>
        <p class="mt-4 text-cloud">From rural general to rural industrial. Owned or controlled by the founder and allied landowners. Expandable to thousands of acres across the corridor.</p>
      </div>
    </div>
  </div>
</section>

<img src="assets/img/irrigation.png" alt="Aerial of an irrigation canal cutting through golden Alberta wheat fields." class="full-bleed-image reveal">

<section class="section">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">Water</span>
        <h3 class="mt-4">5,500 acre-feet/year — secured.</h3>
        <p class="mt-4 text-cloud">Water draw amendment secured through the Bow River Irrigation District (BRID). That equals <strong>~6.78 billion litres/year</strong> — 3× Phase 1 projected consumption of 2.2 billion litres/year at our 0.5 L/kWh WUE.</p>
      </div>
      <div>
        <span class="eyebrow">Power</span>
        <h3 class="mt-4">240 kV substation interconnection.</h3>
        <p class="mt-4 text-cloud">AltaLink pre-SASR indicates up to <strong>600&nbsp;MW DTS under N-1</strong> and <strong>200&nbsp;MW STS under N-0</strong>. Targeted corridor is contingent on SWATD; KEG corridor is the speed-to-market Phase&nbsp;1 option.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Regional infrastructure</span>
      <h2 class="section-title mt-4">The region was already built for this.</h2>
    </div>
    <div class="grid-3 mt-12 reveal">
      <article class="card card-accent-top">
        <h3>Three reservoirs</h3>
        <p>Largest in BRID holding ~195.5 billion gallons of working storage, already engineered into the regional water network.</p>
      </article>
      <article class="card card-accent-top">
        <h3>249 wind turbines</h3>
        <p>795 MW of nameplate wind capacity across the region — renewables Alberta already curtails on windy days.</p>
      </article>
      <article class="card card-accent-top">
        <h3>Canada's largest solar</h3>
        <p>Travers Solar (465 MW) sits next door, built on farmland the founder helped bring to the project.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">Climate</span>
        <h3 class="mt-4">A PUE tailwind.</h3>
        <p class="mt-4 text-cloud"><strong>&lt;350 mm</strong> annual rainfall. <strong>300+ sunny days</strong>. <strong>4–5 cold months</strong> — meaningful free-cooling windows that lower effective PUE and water draw.</p>
      </div>
      <div class="pull-quote">
        <p>"Farmers don't quit when the sun goes down — and neither will our power."</p>
        <cite>Palliser Grid · Operating ethos</cite>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Map</span>
      <h2 class="section-title mt-4">Where we sit.</h2>
    </div>
    <div class="map-wrap mt-10 reveal">
      <svg viewBox="0 0 800 460" role="img" aria-label="Simplified map of southern Alberta showing the Palliser Grid site, Travers Solar, Travers Reservoir, and transmission corridors.">
        <defs>
          <linearGradient id="skyfade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#2F2F31"/>
            <stop offset="100%" stop-color="#1A1A1C"/>
          </linearGradient>
          <pattern id="grid-map" width="40" height="40" patternUnits="userSpaceOnUse">
            <path d="M40 0 L0 0 0 40" fill="none" stroke="#3D3D40" stroke-width="0.6"/>
          </pattern>
        </defs>
        <rect width="800" height="460" fill="url(#skyfade)"/>
        <rect width="800" height="460" fill="url(#grid-map)" opacity="0.5"/>
        <!-- Alberta silhouette (simplified) -->
        <path d="M120 40 L680 40 L680 420 L120 420 Z" fill="none" stroke="#3D3D40" stroke-width="1.2"/>
        <text x="140" y="70" fill="#6C6C71" font-family="Inter" font-size="11" letter-spacing="2">ALBERTA · SOUTHERN CORRIDOR</text>

        <!-- Vulcan County highlighted polygon -->
        <polygon points="340,200 500,180 540,260 480,320 340,320 310,260" fill="#FEB101" fill-opacity="0.1" stroke="#FEB101" stroke-width="1.5"/>
        <text x="360" y="245" fill="#FEB101" font-family="Inter" font-size="12" letter-spacing="2" font-weight="600">VULCAN COUNTY</text>

        <!-- Palliser Grid site marker -->
        <circle cx="420" cy="270" r="10" fill="#FEB101"/>
        <circle cx="420" cy="270" r="18" fill="none" stroke="#FEB101" stroke-width="1" opacity="0.6"/>
        <line x1="430" y1="270" x2="570" y2="270" stroke="#FEB101" stroke-width="1" stroke-dasharray="3 3"/>
        <text x="580" y="274" fill="#F5F5F7" font-family="Inter" font-size="13" font-weight="600">Palliser Grid · 850 acres</text>

        <!-- Travers Solar -->
        <circle cx="365" cy="225" r="5" fill="#E8E8EA"/>
        <text x="200" y="228" fill="#9A9A9E" font-family="Inter" font-size="11">Travers Solar · 465 MW →</text>

        <!-- Travers Reservoir -->
        <ellipse cx="405" cy="310" rx="22" ry="8" fill="#3D3D40" stroke="#9A9A9E" stroke-width="0.8"/>
        <text x="435" y="314" fill="#9A9A9E" font-family="Inter" font-size="11">Travers Reservoir / BRID</text>

        <!-- transmission corridor -->
        <line x1="180" y1="380" x2="700" y2="380" stroke="#FEB101" stroke-width="1.2" stroke-dasharray="6 4" opacity="0.7"/>
        <text x="180" y="400" fill="#FEB101" font-family="Inter" font-size="10" letter-spacing="2">CBW · 240 kV CORRIDOR</text>

        <!-- compass -->
        <g transform="translate(700, 90)">
          <circle r="18" fill="none" stroke="#3D3D40" stroke-width="1"/>
          <path d="M0 -13 L4 0 L0 13 L-4 0 Z" fill="#FEB101"/>
          <text x="0" y="-22" text-anchor="middle" fill="#9A9A9E" font-family="Inter" font-size="10">N</text>
        </g>

        <!-- scale -->
        <line x1="140" y1="430" x2="240" y2="430" stroke="#9A9A9E" stroke-width="1"/>
        <text x="140" y="447" fill="#6C6C71" font-family="Inter" font-size="10">~50 km</text>
      </svg>
    </div>
  </div>
</section>
'''

# ============================================================
# PHASES
# ============================================================

PHASES = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Phased Build</span>
    <h1 class="mt-6">From 400 MW to 2 GW — in three deliberate stages.</h1>
    <p class="lead mt-6">Each stage compounds what the last one earned: land posture, grid access, water rights, and community trust.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="phase-rail">
      <article class="reveal">
        <div class="phase-num">Phase · 01 · 2026 – 2029</div>
        <h2>First Hyperscale Foundation</h2>
        <p class="lead mt-6">400&nbsp;MW AI data centre, 240&nbsp;kV substation, LFP battery storage, thermal-management reservoir. Targeted first close <strong>June 15, 2026</strong>. First power 2027. Full Phase 1 operational within a few years.</p>
        <div class="stat-callout">
          <div><div class="stat-value">400 MW</div><div class="stat-label">AI capacity</div></div>
          <div><div class="stat-value">1,600 MWh</div><div class="stat-label">LFP BESS (500 MW scenario)</div></div>
          <div><div class="stat-value">~300–334 MW</div><div class="stat-label">Net DTS draw · 600 MW avail.</div></div>
        </div>
        <h4 class="mt-8">What we need to build it</h4>
        <ul class="mt-4" style="list-style:none;display:flex;flex-direction:column;gap:10px;color:var(--cloud);font-size:var(--text-md);">
          <li>• 240 kV substation + interconnection engineering</li>
          <li>• 100 MW natural-gas reciprocating engines (Jenbacher / Wärtsilä class) + 1,600 MWh LFP lithium battery storage in the modelled stack</li>
          <li>• Hybrid direct liquid cooling at 0.5 L/kWh and thermal-management reservoir on site</li>
          <li>• Phase 1 permitting, rezoning, fire access, legal, and investor-grade materials</li>
        </ul>
      </article>

      <article class="reveal">
        <div class="phase-num">Phase · 02 · 2029 – 2032</div>
        <h2>AI Corridor Expansion</h2>
        <p class="lead mt-6">Scale to <strong>1&nbsp;GW</strong>. Pumped hydro built off BRID reservoir capacity. Expanded BESS and multi-tenant data-centre campuses. Solar projects designed to unlock agrivoltaics potential so farmland stays productive under panels.</p>
        <div class="stat-callout">
          <div><div class="stat-value">1 GW</div><div class="stat-label">Campus scale</div></div>
          <div><div class="stat-value">~4.4B L/yr</div><div class="stat-label">Water consumption at full 1 GW</div></div>
          <div><div class="stat-value">Agrivoltaics</div><div class="stat-label">Solar design that keeps land productive</div></div>
        </div>
        <h4 class="mt-8">What we need to build it</h4>
        <ul class="mt-4" style="list-style:none;display:flex;flex-direction:column;gap:10px;color:var(--cloud);font-size:var(--text-md);">
          <li>• Pumped hydro facility against BRID reservoir elevation</li>
          <li>• Expanded BESS and grid-forming inverter fleet</li>
          <li>• Second and third tenant campuses on rezoned adjacent parcels</li>
          <li>• Agrivoltaic build-outs; portable watering systems for grazing ops</li>
        </ul>
      </article>

      <article class="reveal">
        <div class="phase-num">Phase · 03 · 2032 – 2034+</div>
        <h2>Full Regional Clean Grid</h2>
        <p class="lead mt-6">A <strong>2 GW</strong> integrated AI + clean-energy ecosystem. 1–1.5 GW of long-duration storage. 1.5 GW of interconnected transmission. 4–5 GW of solar and wind across the corridor.</p>
        <div class="stat-callout">
          <div><div class="stat-value">2 GW</div><div class="stat-label">Corridor total</div></div>
          <div><div class="stat-value">1–1.5 GW</div><div class="stat-label">Long-duration storage</div></div>
          <div><div class="stat-value">4–5 GW</div><div class="stat-label">Regional solar + wind</div></div>
        </div>
        <h4 class="mt-8">What we need to build it</h4>
        <ul class="mt-4" style="list-style:none;display:flex;flex-direction:column;gap:10px;color:var(--cloud);font-size:var(--text-md);">
          <li>• 1.5 GW of regional transmission build-out alongside AltaLink / AESO</li>
          <li>• Long-duration storage mix — extended BESS, pumped hydro, hydrogen option</li>
          <li>• 4–5 GW of new generation across the corridor</li>
          <li>• Multi-tenant hyperscale AI cluster integrated with ancillary-services revenue</li>
        </ul>
      </article>
    </div>
  </div>
</section>
'''

# ============================================================
# TECHNOLOGY
# ============================================================

TECHNOLOGY = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Technology</span>
    <h1 class="mt-6">A purpose-built stack for low-carbon compute.</h1>
    <p class="lead mt-6">The whole stack is designed around two scarce resources — water and transmission — and the grid services AESO will pay for.</p>
  </div>
</section>

<img src="assets/img/datacenter.png" alt="Interior of a data centre hall with amber accent lighting." class="full-bleed-image reveal">

<section class="section">
  <div class="container">
    <div class="grid-3 reveal">
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20h16M7 20V8l5-4 5 4v12M10 20v-6h4v6"/></svg></div>
        <h3>Hybrid Direct Liquid Cooling</h3>
        <p>DLC captures ~80% of heat, rejected via dry coolers + evaporative assist. Remaining 20% handled by air-handling with evaporative support. Target WUE: <strong>0.5 L/kWh</strong> — 72% below the 1.8 L/kWh industry average. At 1 GW full buildout, <strong>~4.4 billion litres/year</strong> vs. &gt;15 billion for a conventional facility.</p>
      </article>
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="8" width="16" height="10" rx="1"/><path d="M7 8V5M12 8V5M17 8V5M9 13h6"/></svg></div>
        <h3>Grid-Forming LFP BESS</h3>
        <p>Lithium iron phosphate, grid-forming inverters. Addresses the AESO WSCR deficit (Milo corridor WSCR 2.06). Eligible for FFR+ and R30 ancillary services revenue.</p>
      </article>
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3 L14 10 L21 10 L15 14 L17 21 L12 17 L7 21 L9 14 L3 10 L10 10 Z"/></svg></div>
        <h3>Reciprocating-Engine Firm Power</h3>
        <p>100–200 MW natural gas recip engines (2-minute start, ~48% efficiency). 15–24 month lead times vs. 6–7 years for gas turbines — materially faster to power.</p>
      </article>
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="8"/><path d="M12 4v16M4 12h16"/></svg></div>
        <h3>Hydrogen Backup Option</h3>
        <p>Fuel cells + electrolyzer stack under evaluation for 48+ hour backup in later phases. Synergistic with curtailed renewable capture.</p>
      </article>
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 17l4-4 4 3 6-6 4 4M3 21h18"/></svg></div>
        <h3>Agrivoltaics</h3>
        <p>Solar arrays designed to unlock agrivoltaics potential — dual land use where crops, forage, or grazing continue beneath and between panel rows. Land stays productive.</p>
      </article>
      <article class="card card-accent-top">
        <div class="icon-tile" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 14c2 0 2-2 4.5-2s2.5 2 5 2 2.5-2 5-2 2 2 3.5 2M3 18c2 0 2-2 4.5-2s2.5 2 5 2 2.5-2 5-2 2 2 3.5 2M7 10V4m10 6V4"/></svg></div>
        <h3>Pumped Hydro (Phase 2)</h3>
        <p>Using BRID reservoir elevation and existing water infrastructure. A right-sized long-duration asset already surveyed into the corridor.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="split reveal">
      <img class="split-img" src="assets/img/bess.png" alt="Rows of LFP battery storage racks with amber status strips.">
      <div>
        <span class="eyebrow">Why this stack</span>
        <h2 class="section-title mt-4">Optimised for the two things Alberta runs short on.</h2>
        <p class="mt-8 text-cloud">Water and fast-interconnect transmission are the binding constraints on every Alberta data centre project. Hybrid DLC at 0.5 L/kWh cuts water. Grid-forming LFP + recip engines shorten time-to-power from years to months.</p>
      </div>
    </div>
  </div>
</section>
'''

# ============================================================
# COMMUNITY
# ============================================================

COMMUNITY = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Community Impact</span>
    <h1 class="mt-6">A grassroots project that pays its neighbours first.</h1>
    <p class="lead mt-6">100% Alberta-owned at formation. Local farmers get first right to invest in Round 1. Landowner equity plus profit-sharing — by design.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">Ownership</span>
        <h2 class="section-title mt-4">Built on handshakes, structured like infrastructure.</h2>
        <p class="mt-8 text-cloud">HoldCo → ProjectCo structure with landowner equity and profit-sharing embedded from day one. Local farmers get first right to invest in Round 1. We'd rather give up a term sheet than give up the ownership story.</p>
      </div>
      <div class="pull-quote">
        <p>"The benefits stay here. That's not marketing — it's in the cap table."</p>
        <cite>Palliser Grid · Ownership doctrine</cite>
      </div>
    </div>
  </div>
</section>

<img src="assets/img/solar-sheep.png" alt="Solar panels across the Alberta prairie — agrivoltaics design keeps land productive." class="full-bleed-image reveal">

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">The numbers</span>
      <h2 class="section-title mt-4">What Phase 1 means for Vulcan County.</h2>
    </div>
    <div class="grid-3 mt-12 reveal">
      <article class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Community Benefit Agreement</div>
        <h3 class="mt-3">~$235K / yr · Years 1–15</h3>
        <p>For the 500 MW data centre + 100 MW generation + 1,600 MWh storage scenario, the illustrative CBA contributes approximately $235,000/yr to adjacent communities in Years 1–15, and ~$135,000/yr Year 16+, with CPI escalator. Final rates subject to negotiation.</p>
      </article>
      <article class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Jobs</div>
        <h3 class="mt-3">100–120 permanent FTE</h3>
        <p>Created by tenants operating at the campus. Annual tenant payroll in the <strong>$7.5M–$12M+</strong> range. Local hiring commitments built into tenant lease terms.</p>
      </article>
      <article class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Property tax</div>
        <h3 class="mt-3">$16–$22M+ annual impact</h3>
        <p>Phase 1 combined impact (tax + community fund + tenant payroll). Current farmland tax on 850 acres: <strong>~$2,400/yr</strong>. The contrast is <strong>over 5,300×</strong>.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="grid-2 reveal">
      <div>
        <span class="eyebrow">Water stewardship</span>
        <h3 class="mt-4">Less draw than the wheat we replaced.</h3>
        <p class="mt-4 text-cloud">Hybrid DLC at 0.5 L/kWh plus the secured BRID amendment means Phase 1 water use is <em>lower</em> than the surrounding irrigated agriculture the land was already supporting.</p>
      </div>
      <div>
        <span class="eyebrow">Engagement</span>
        <h3 class="mt-4">Face to face, at the fence line.</h3>
        <p class="mt-4 text-cloud">Ongoing face-to-face meetings with landowners and adjacent communities. Public hearing held <strong>April 1, 2026</strong>. Direct-concerns contact lines open to neighbours. No consultants reading slides at strangers.</p>
      </div>
    </div>
  </div>
</section>
'''

# ============================================================
# FOUNDER
# ============================================================

FOUNDER = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Founder · Story</span>
    <h1 class="mt-6">A 5th-generation farmer getting the job done.</h1>
    <p class="lead mt-6">Eric Steeves, Founder of Palliser Grid Inc. The great-great-grandson of the farmer who broke the land in 1909.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split reveal">
      <img class="split-img" src="assets/img/founder-eric.jpg" alt="Eric Steeves on family grassland in Vulcan County, Alberta, with sheep grazing in the background." style="aspect-ratio: 3/4;">
      <div>
        <p style="font-size:var(--text-md); color:var(--cloud); line-height:1.65;">Eric Steeves was born and raised on the Alberta Prairies, and cultivated the same stubborn land his great-great-grandfather broke up in 1909. Like many farmers in the region, he faced years of relentless drought, volatile markets, and rising land prices — leading him to doubt how he could continue the legacy of his family farm with so many odds stacked against him.</p>
        <p class="mt-6" style="font-size:var(--text-md); color:var(--cloud); line-height:1.65;">That changed in 2017, when Greengate Power called to ask if he'd consider putting photovoltaic panels on his land. The decision wasn't easy — watching generational farmland change is never easy — but it's what saved his family farm. The project went on to become Canada's largest solar facility, and gave him the means to turn his traditional grain farm into a fast-growing solar-grazing operation.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container container-narrow">
    <div class="reveal" style="font-size:var(--text-md); color:var(--cloud); line-height:1.65;">
      <p>Working alongside Greengate's developers, Eric made sure the project worked <em>with</em> agriculture rather than replacing it. The lease payments offered relief — but what mattered most was preserving the heart of the farming community, a place where his kids will grow up.</p>
      <p class="mt-6">That's what inspired him to start Palliser Grid. With the growing demand for land, water, and power that AI data centres require, the push toward rural development is only getting stronger. Rather than closing the door on this opportunity, Eric believes there's a sustainable way forward — one that powers the next generation of AI while staying as close to net-zero as possible, and giving farming communities a much-needed boost.</p>
      <p class="mt-6">Today, he's building low-carbon power infrastructure that supports rural economies and the world's growing demand for AI.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Operating values</span>
      <h2 class="section-title mt-4">Three things we refuse to trade.</h2>
    </div>
    <div class="grid-3 mt-12 reveal">
      <article class="card card-accent-top">
        <h3>Stewardship</h3>
        <p>The land outlived four generations before us. It will outlive four more. Hybrid cooling, agrivoltaics, secured water — all exist to honor that timeline.</p>
      </article>
      <article class="card card-accent-top">
        <h3>Local Profits</h3>
        <p>Alberta money invests first. Alberta payroll stays here. The Community Benefit Agreement is a line item, not a press release.</p>
      </article>
      <article class="card card-accent-top">
        <h3>Trust by Handshake</h3>
        <p>Deals that survive the 10-year test aren't built on decks. They're built on face-to-face meetings at the fence line.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="pull-quote reveal">
      <p>"Farmers don't quit when the sun goes down — and neither will our power."</p>
      <cite>Eric Steeves · Founder</cite>
    </div>
  </div>
</section>
'''

# ============================================================
# PARTNERS
# ============================================================

PARTNERS = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Partners &amp; Stakeholders</span>
    <h1 class="mt-6">Built with the people who already run this land.</h1>
    <p class="lead mt-6">The water district, the municipality, the transmission owner, the system operator, the community, and the neighbour who built Canada's largest solar facility.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="partner-grid reveal">
      <article class="partner-tomb"><span class="eyebrow">Water</span><h3>Bow River Irrigation District</h3><p>Water amendment partner. 5,500 acre-feet/year secured through BRID. Three reservoirs including the largest in the district.</p></article>
      <article class="partner-tomb"><span class="eyebrow">Provincial</span><h3>Government of Alberta</h3><p>Provincial alignment on Bill 8 self-supply and Bill 12 sliding-scale levy. AESO LLWG-2A engagement Q2 2026.</p></article>
      <article class="partner-tomb"><span class="eyebrow">Municipal</span><h3>Vulcan County</h3><p>Municipal land-use partner. Rezoning application filed. Public hearing held April 1, 2026.</p></article>
      <article class="partner-tomb"><span class="eyebrow">Transmission</span><h3>AltaLink</h3><p>Transmission owner; pre-SASR engagement underway. Up to 600 MW DTS under N-1 available on the targeted corridor.</p></article>
      <article class="partner-tomb"><span class="eyebrow">System Operator</span><h3>AESO</h3><p>Alberta Electric System Operator. LLWG-2A engagement Q2 2026 for Phase 2 queue positioning.</p></article>
      <article class="partner-tomb"><span class="eyebrow">Community</span><h3>Adjacent Local Communities</h3><p>Neighbours, landowners, and community stakeholders engaged from day one. Ongoing face-to-face dialogue and direct-concerns contact lines.</p></article>
      <article class="partner-tomb"><span class="eyebrow">Neighbour</span><h3>Greengate Power · Travers Solar</h3><p>Neighbour and template for the landowner partnership model. Canada's largest solar facility at 465 MW.</p></article>
    </div>
  </div>
</section>
'''

# ============================================================
# INVEST
# ============================================================

INVEST = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Investors · Round 1</span>
    <h1 class="mt-6">Round 1 is open. This is where farmers build hyperscale.</h1>
    <p class="lead mt-6">Seed capital to de-risk the site for institutional investors at Round 2. Local and Alberta farmer capital gets first right.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-2 reveal">
      <div class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">The raise</div>
        <h3 class="mt-3">C$2.5M – $3.5M · Seed</h3>
        <p>Term sheet target: June 1, 2026. First close target: <strong>June 15, 2026</strong>. Local / Alberta farmer capital gets first right. Round 1 terms disclosed under NDA.</p>
      </div>
      <div class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Use of funds</div>
        <h3 class="mt-3">10 months · ~C$1.97M total</h3>
        <p>Approximately <strong>C$1.75M</strong> hard spend + 12.5% contingency. Weighted toward the work that de-risks the site for institutional capital at Round 2.</p>
      </div>
      <div class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Valuation context</div>
        <h3 class="mt-3">HoldCo → ProjectCo structure</h3>
        <p>Prior institutional package anchored at <strong>C$160M pre-money</strong> for a C$17M Round 2. Round 1 terms disclosed under NDA to qualified investors.</p>
      </div>
      <div class="card card-accent-top">
        <div class="phase-num" style="color:var(--amber);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;">Why now</div>
        <h3 class="mt-3">The window is closing.</h3>
        <p>AESO Phase 2 queue opening; Bill 8 and Bill 12 clarified; Phase 1 comparable allocations trading at material premiums.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-sm">
  <div class="container">
    <div class="reveal">
      <span class="eyebrow">Where the Round 1 capital goes</span>
      <h2 class="section-title mt-4">Institutional-grade diligence, not flash.</h2>
    </div>
    <div class="grid-3 mt-12 reveal">
      <article class="card"><h4>Interconnection &amp; power-systems engineering</h4><p>AltaLink pre-SASR advancement, AESO LLWG-2A package, WSCR work.</p></article>
      <article class="card"><h4>Site diligence</h4><p>Geotech, environmental, hydrology, thermal-management reservoir design.</p></article>
      <article class="card"><h4>Permitting &amp; fire access</h4><p>Rezoning to rural industrial, fire-access engineering, Vulcan County sign-off.</p></article>
      <article class="card"><h4>Legal</h4><p>HoldCo / ProjectCo formation, tenant LOIs, CBA structure, water-rights amendment close.</p></article>
      <article class="card"><h4>Investor-grade materials</h4><p>Data room build-out, financial model, Round 2 institutional package.</p></article>
      <article class="card"><h4>Founder &amp; core team</h4><p>Retaining the people who have delivered this far and signing the specialists we still need.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="reveal" style="max-width:760px;">
      <span class="eyebrow">Get in touch</span>
      <h2 class="section-title mt-4">Qualified investors — reach out directly.</h2>
      <p class="lead mt-6">Round 1 materials are shared under NDA with accredited investors. Email us and we'll reply within one business day.</p>
      <p class="mt-8" style="font-size:var(--text-lg);color:var(--snow);font-weight:500;">hello@pallisergrid.com</p>
    </div>
    <p class="mt-10 text-silver" style="max-width:760px; font-size:var(--text-xs); line-height:1.6;">This website is for informational purposes only and does not constitute an offer to sell or a solicitation of an offer to buy any securities. This is not a solicitation in jurisdictions where solicitation is not permitted. Forward-looking statements reflect current expectations and are subject to change.</p>
  </div>
</section>
'''

# ============================================================
# PRESS
# ============================================================

PRESS = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Press &amp; News</span>
    <h1 class="mt-6">The story as it's being told.</h1>
    <p class="lead mt-6">Coverage of Palliser Grid, the Vulcan County rezoning, and Alberta's broader AI data centre buildout.</p>
  </div>
</section>

<section class="section">
  <div class="container" style="max-width:900px;">
    <div class="press-list">
      <a class="press-card reveal" href="https://ca.news.yahoo.com/vulcan-county-man-proposing-build-213727191.html" target="_blank" rel="noopener">
        <div>
          <div><span class="outlet">Calgary Herald / Yahoo News Canada</span><span class="date">April 2026</span></div>
          <h3>Vulcan County man proposing to build large AI data centre.</h3>
        </div>
        <span class="arrow" aria-hidden="true">→</span>
      </a>
      <article class="press-card reveal">
        <div>
          <div><span class="outlet">Vulcan County Public Hearing</span><span class="date">April 1, 2026</span></div>
          <h3>Bylaw 2026-007 · Land Use Amendment for 850 acres.</h3>
        </div>
        <span class="arrow" aria-hidden="true">→</span>
      </article>
      <article class="press-card reveal">
        <div>
          <div><span class="outlet">The Narwhal</span><span class="date">February 2026</span></div>
          <h3>Broader Alberta AI data centre context piece.</h3>
        </div>
        <span class="arrow" aria-hidden="true">→</span>
      </article>
      <article class="press-card reveal">
        <div>
          <div><span class="outlet">CBC Calgary</span><span class="date">February 2026</span></div>
          <h3>Alberta's AI data centre boom unleashes 'gold rush' for electricity allotments.</h3>
        </div>
        <span class="arrow" aria-hidden="true">→</span>
      </article>
    </div>
  </div>
</section>
'''

# ============================================================
# CONTACT
# ============================================================

CONTACT = '''
<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true"></div>
  <div class="page-hero-grid" aria-hidden="true"></div>
  <div class="container">
    <span class="eyebrow">Contact</span>
    <h1 class="mt-6">Let's talk.</h1>
    <p class="lead mt-6">Three audiences, three direct lines — all of them end up at a real inbox we read every day.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-3 reveal">
      <article class="card card-accent-top">
        <h3>For Tenants</h3>
        <p>Hyperscale or enterprise AI tenants exploring Alberta capacity, interconnection, and low-carbon compute.</p>
        <span class="mt-6" style="display:inline-flex;color:var(--snow);font-weight:500;">hello@pallisergrid.com</span>
      </article>
      <article class="card card-accent-top">
        <h3>For Investors</h3>
        <p>Round 1 seed, institutional Round 2 visibility, and structured infrastructure mandates. Qualified investors only.</p>
        <span class="mt-6" style="display:inline-flex;color:var(--snow);font-weight:500;">hello@pallisergrid.com</span>
      </article>
      <article class="card card-accent-top">
        <h3>For Community</h3>
        <p>Landowners, neighbours, and local communities across Vulcan County. Every message gets a real reply from a real person.</p>
        <span class="mt-6" style="display:inline-flex;color:var(--snow);font-weight:500;">hello@pallisergrid.com</span>
      </article>
    </div>
  </div>
</section>

'''


pages = [
    ("index.html", "Low-Carbon AI, Owned by Alberta Farmers", "Palliser Grid — a 2 GW renewable-powered AI data centre corridor in Vulcan County, Alberta. Farmer-led, grid-relieving, water-secured.", "home", INDEX),
    ("opportunity.html", "The Opportunity", "Alberta's AI power gap. 21.2 GW of proposed data centre load vs 1,200 MW Phase 1 allocated. Palliser Grid is positioned for Phase 2 with a 2 GW corridor vision.", "opportunity", OPPORTUNITY),
    ("site.html", "Site & Infrastructure", "850 acres under rezoning, 5,500 acre-feet/yr water secured, 240 kV substation, up to 600 MW DTS under N-1 — Vulcan County, Alberta.", "site", SITE),
    ("phases.html", "Phased Build", "From 400 MW to 2 GW in three deliberate stages. Phase 1 first close target June 15, 2026.", "phases", PHASES),
    ("technology.html", "Technology", "Hybrid direct liquid cooling at 0.5 L/kWh, grid-forming LFP BESS, reciprocating-engine firm power, agrivoltaics, pumped hydro.", "technology", TECHNOLOGY),
    ("community.html", "Community Impact", "100% Alberta-owned at formation. Local farmers invest first. Community benefit numbers are per 500 MW phase step — 100–120 FTE, $1.2M/yr CBA, $18M+ combined impact — scaling with the build out toward 2 GW.", "community", COMMUNITY),
    ("founder.html", "Founder & Story", "Eric Steeves, 5th-generation farmer. Great-great-grandfather broke the land in 1909. Now building low-carbon AI infrastructure.", "founder", FOUNDER),
    ("invest.html", "Investors", "Round 1 seed: C$2.5M–$3.5M. First close target June 15, 2026. Alberta farmer capital first. Request the data room.", "invest", INVEST),
    ("contact.html", "Contact", "Reach the Palliser Grid team. For tenants, investors, and community.", "contact", CONTACT),
]

for name, title, desc, active, body in pages:
    write(name, title, desc, active, body)

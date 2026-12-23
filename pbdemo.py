# Pickleball example site: a demo of what the $499 done-for-you plan delivers.
# Everything here is fictional: courts, cities, brands, people and prices.
import os, re, html
B = '/pickleball-example'
esc = html.escape
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

CITIES = ['Marlow Springs', 'Port Laurel', 'Sunridge', 'Brookhaven Heights']
# name, city, courts, type, lights, fee, hours, featured, surface, blurb
C = [
 ('Heron Creek Pickleball Park', 0, 12, 'Outdoor', True, 'Free', '6am to 10pm daily', True, 'Cushioned acrylic', 'The biggest public complex in Marlow Springs, with shaded benches between every pair of courts and open play most mornings.'),
 ('The Dink Barn', 0, 8, 'Indoor', True, '$8 drop-in', '7am to 9pm daily', True, 'Sport tile', 'A converted warehouse with climate control, a small lounge and a ball machine you can book by the half hour.'),
 ('Old Mill Rec Center Courts', 0, 4, 'Indoor', True, '$5 drop-in', '8am to 8pm Mon to Sat', False, 'Hardwood', 'Four courts taped on the rec center gym floor. Busy at lunch, quiet in the mid-afternoon.'),
 ('Juniper Street Courts', 0, 6, 'Outdoor', False, 'Free', 'Sunrise to sunset', False, 'Asphalt', 'Neighborhood courts beside the playground. No lights, so plan on daytime games.'),
 ('Lantern Hill Racquet Club', 0, 10, 'Outdoor', True, 'Members, $15 guest', '6am to 10pm daily', False, 'Cushioned acrylic', 'A members club that sells guest passes at the front desk. Clinics run on weekday evenings.'),
 ('Saltgrass Pickleball Center', 1, 14, 'Outdoor', True, '$6 drop-in', '7am to 10pm daily', True, 'Cushioned acrylic', 'Port Laurel\'s tournament site, with a stadium court, wind screens and a covered viewing deck.'),
 ('Pier 9 Paddle House', 1, 6, 'Indoor', True, '$10 drop-in', '6am to 11pm daily', False, 'Sport tile', 'Indoor courts a block from the waterfront. Paddle rentals and a coffee counter inside.'),
 ('Gull Point Park Courts', 1, 8, 'Outdoor', True, 'Free', '6am to 9pm daily', False, 'Acrylic', 'Free public courts with a paddle rack system for open play. It gets breezy in the afternoon.'),
 ('Harbor Lane Community Courts', 1, 4, 'Outdoor', False, 'Free', 'Sunrise to sunset', False, 'Asphalt', 'Four relaxed courts that work well for beginners and families.'),
 ('Tidewater Athletic Club', 1, 9, 'Indoor', True, 'Members, $12 guest', '5am to 10pm daily', False, 'Hardwood', 'A full gym with nine dedicated courts and round robins on Saturdays.'),
 ('Copper Ridge Pickleball Complex', 2, 16, 'Outdoor', True, 'Free', '6am to 10pm daily', True, 'Cushioned acrylic', 'Sixteen courts with shade sails and misters for the hot months. Beginner courts are marked.'),
 ('Sunridge Fieldhouse', 2, 8, 'Indoor', True, '$7 drop-in', '6am to 10pm daily', False, 'Sport tile', 'The place to play when it is too hot outside. Book ahead for evening slots.'),
 ('Mesa Verde Park Courts', 2, 6, 'Outdoor', True, 'Free', '6am to 9pm daily', False, 'Acrylic', 'Well kept city courts with a water station and a regular morning crowd.'),
 ('Cactus Wren Courts', 2, 4, 'Outdoor', False, 'Free', 'Sunrise to sunset', False, 'Asphalt', 'A quiet spot behind the library. Bring your own net on busy weekends.'),
 ('Sidewinder Social Club', 2, 7, 'Outdoor', True, '$9 drop-in', '8am to 11pm daily', False, 'Cushioned acrylic', 'Courts, a patio and food trucks. Leagues run most weeknights.'),
 ('Brookhaven Pickleball Pavilion', 3, 10, 'Indoor', True, '$9 drop-in', '6am to 10pm daily', True, 'Sport tile', 'A purpose-built indoor facility with skill-level sessions posted every week.'),
 ('Willow Bend Park Courts', 3, 8, 'Outdoor', True, 'Free', '6am to 9pm daily', False, 'Acrylic', 'Tree-lined public courts with open play boards for each skill level.'),
 ('Stonegate Commons Courts', 3, 4, 'Outdoor', False, 'Free', 'Sunrise to sunset', False, 'Asphalt', 'Four courts tucked beside the commons. Easy parking and rarely a wait.'),
 ('Foundry Row Indoor Courts', 3, 6, 'Indoor', True, '$8 drop-in', '7am to 10pm daily', False, 'Sport tile', 'Six courts in a restored brick building, with paddle demos every Friday.'),
 ('Hawthorne Heights Tennis and Pickleball', 3, 12, 'Outdoor', True, 'Members, $10 guest', '6am to 10pm daily', False, 'Cushioned acrylic', 'A shared racquet club with twelve permanent pickleball courts and junior clinics.'),
]
COURTS = [dict(n=a, city=CITIES[b], k=c, t=d, lights=e, fee=f, hours=g, feat=h, surf=i, blurb=j, slug=slug(a)) for a, b, c, d, e, f, g, h, i, j in C]

PAL = [('#2F6FB0', '#2E8B57'), ('#1F7A6C', '#C7653B'), ('#3B5BA9', '#3F9B6B'), ('#7A4EA3', '#2F7F8F'), ('#B5533C', '#2C6E91')]
def art(c, n):
    a, b = PAL[n % len(PAL)]
    if c['t'] == 'Indoor':
        bg = '<rect width="400" height="250" fill="#E8D9BE"/>' + ''.join(f'<rect x="{x}" width="2" height="250" fill="#D9C7A6"/>' for x in range(20, 400, 28)) + '<rect width="400" height="26" fill="#3A342C"/>' + ''.join(f'<rect x="{x}" y="8" width="44" height="6" rx="3" fill="#FFF3C4"/>' for x in range(30, 400, 90))
    else:
        bg = '<rect width="400" height="250" fill="#8FC27A"/><rect y="0" width="400" height="60" fill="#BFE3F5"/><circle cx="340" cy="30" r="16" fill="#FFE27A"/>' + ''.join(f'<circle cx="{x}" cy="62" r="{r}" fill="#5E9E57"/>' for x, r in ((30, 22), (80, 16), (300, 20), (370, 24)))
    ct = f'<g transform="translate(70 78)"><rect x="-10" y="-10" width="280" height="160" rx="6" fill="{b}"/><rect width="260" height="140" fill="{a}"/><g stroke="#fff" stroke-width="3" fill="none"><rect x="1.5" y="1.5" width="257" height="137"/><line x1="92" y1="0" x2="92" y2="140"/><line x1="168" y1="0" x2="168" y2="140"/><line x1="0" y1="70" x2="92" y2="70"/><line x1="168" y1="70" x2="260" y2="70"/></g><line x1="130" y1="-8" x2="130" y2="148" stroke="#1E1E1E" stroke-width="4"/><circle cx="205" cy="38" r="6" fill="#D7F23C"/></g>'
    return f'<svg viewBox="0 0 400 250" role="img" aria-label="Illustration of {esc(c["n"])}" preserveAspectRatio="xMidYMid slice">{bg}{ct}</svg>'

BRANDS = ['Volleywick', 'Kitchline', 'Parlow', 'Tandem Oak', 'Halden Court Co.']
PADDLES = [
 ('Volleywick Starter 16', 'Best all-around first paddle', '$59', 'A wide face and a thick 16mm core make it forgiving when you miss the middle. It is the one we hand to friends on their first day.', ['Wide, forgiving face', '16mm core for soft control', 'Comfortable cushioned grip']),
 ('Kitchline Soft Touch', 'Best for control', '$74', 'Built for the soft game at the kitchen line. Dinks and drops are easy to keep low, though it has less pop on drives.', ['Textured face for spin', 'Lightweight at 7.6 oz', 'Longer handle for two hands']),
 ('Parlow Breeze Lite', 'Best lightweight pick', '$49', 'The lightest paddle on this list. A good match for smaller hands, juniors or anyone with a sore elbow.', ['7.2 oz', 'Slim grip', 'Easy to swing fast']),
 ('Tandem Oak Duo Set', 'Best two-paddle set', '$89', 'Two paddles, four balls and a carry bag. The simplest way for a couple to get started on one order.', ['Two matching paddles', 'Four outdoor balls', 'Zip carry bag']),
 ('Halden Drive 14', 'Best for former tennis players', '$99', 'A thinner 14mm core gives more power on drives and serves. It rewards a full swing, so it suits players coming from tennis.', ['14mm core for power', 'Elongated shape', 'Firm, tacky grip']),
]
SHOES = [
 ('Volleywick Baseline Court Shoe', 'Best overall court shoe', '$84', 'A stable, flat sole made for side-to-side movement. Running shoes roll on a court. These do not.', ['Wide, stable base', 'Durable toe guard', 'Breathable mesh']),
 ('Parlow Glide', 'Best for wide feet', '$79', 'A roomy toe box with firm support through the middle of the foot.', ['Wide fit', 'Cushioned heel', 'Indoor and outdoor sole']),
 ('Halden Pivot Pro', 'Best for indoor floors', '$92', 'A gum rubber sole that grips hardwood and sport tile without leaving marks.', ['Non-marking sole', 'Low profile', 'Snug heel cup']),
]
GUIDES = [
 ('best-paddles-for-beginners', 'Best pickleball paddles for beginners', 'Five easy picks for your first paddle, and what actually matters when you are new.', PADDLES, 'You do not need an expensive paddle to start. You need one that is forgiving, comfortable to hold and light enough to swing for two hours. Here is what we look at: face size, core thickness, weight and grip.'),
 ('best-pickleball-shoes', 'Best pickleball shoes for new players', 'Why running shoes are a bad idea on court, and three shoes built for the job.', SHOES, 'Pickleball is a side-to-side game. Running shoes are built to go forward, which is why so many new players roll an ankle. A court shoe has a flat, wide sole and support on the sides.'),
]
EVENTS = [
 ('League', 'Marlow Springs Morning Ladder', 'Heron Creek Pickleball Park', 'Tuesdays and Thursdays, 8am', 'All levels. Play up or down a court each week based on your results.'),
 ('League', 'Port Laurel Wednesday Night Doubles', 'Saltgrass Pickleball Center', 'Wednesdays, 6:30pm', 'Eight-week doubles league with 3.0, 3.5 and 4.0 divisions.'),
 ('Tournament', 'Copper Ridge Spring Classic', 'Copper Ridge Pickleball Complex', 'Second weekend of April', 'Doubles and mixed doubles, round robin into a medal bracket.'),
 ('Clinic', 'Beginner Basics with Coach Renny', 'The Dink Barn', 'Saturdays, 10am', 'A 90-minute intro: scoring, serving and the kitchen rules.'),
 ('Tournament', 'Brookhaven Harvest Open', 'Brookhaven Pickleball Pavilion', 'First weekend of October', 'An indoor event with skill and age brackets.'),
 ('Social', 'Sidewinder Friday Night Mixer', 'Sidewinder Social Club', 'Fridays, 7pm', 'Rotating partners, music and food trucks. No sign-up needed.'),
]
POSTS = [
 ('pickleball-rules-for-beginners', 'Pickleball rules for beginners', 'The five rules you need for your first game, in plain English.', [
  ('The serve', 'Serve underhand, from behind the baseline, diagonally into the opposite service box. You get one try.'),
  ('The two-bounce rule', 'The ball has to bounce once on each side before anyone can hit it out of the air. That means the return of serve bounces, and so does the next shot.'),
  ('The kitchen', 'The seven feet on each side of the net is the non-volley zone, called the kitchen. You cannot hit the ball out of the air while standing in it. You can step in to play a ball that has bounced.'),
  ('Scoring', 'In most rec games only the serving team scores, and games go to 11, win by 2. In doubles you call three numbers: your score, their score and which server you are.'),
  ('Faults', 'A fault ends the rally. Common ones are hitting the ball out, into the net, or volleying from the kitchen.')]),
 ('how-to-find-open-play-near-you', 'How to find open play near you', 'Open play is the easiest way to get games as a new player. Here is how it works.', [
  ('What open play is', 'Open play means anyone can show up and rotate into games. You do not need a partner or a reservation.'),
  ('How rotation works', 'Most courts use a paddle rack. Put your paddle in line, and when a court opens the next four paddles go on.'),
  ('When to go', 'Weekday mornings are the friendliest time for beginners. Evenings are usually faster and more competitive.'),
  ('Use the directory', 'Every listing in our court directory shows the hours and fees, and many mention when open play runs.')]),
 ('indoor-vs-outdoor-pickleball', 'Indoor vs outdoor pickleball: what changes', 'The ball, the bounce and the shoes are all a little different.', [
  ('The ball', 'Outdoor balls are harder with smaller holes, so wind moves them less. Indoor balls are softer with bigger holes.'),
  ('The bounce', 'Indoor floors like hardwood give a lower, slower bounce. Outdoor acrylic courts play faster.'),
  ('The shoes', 'Indoors, you want a non-marking gum rubber sole. Outdoors, a tougher sole lasts longer on rough surfaces.'),
  ('Which to pick', 'Start wherever is closest. Use the indoor and outdoor filters in the directory to see both near you.')]),
]

BANNER = f'<div class="pb-demo">Example site built by WhatToBuildAI for the $499 plan. Demo only, all listings and advertisers are fictional. Want one for your hobby? <a href="/done-for-you">Get started &rarr;</a></div>'
def spon(pos):
    return f'<a class="pb-spon" href="{B}/advertise/" data-demo="On a real site this banner links to the sponsor."><small>Sponsored</small><span class="pb-spl"><b>Volleywick</b> paddles</span><span class="pb-spt">New to the game? The Starter 16 is built to forgive your first hundred mishits.</span><span class="pb-spb">Shop paddles</span></a>'
LOCAL = f'<div class="pb-local"><small>Sponsored local business</small><b>Coach Renny Okafor-Hale</b><p>Private and small group lessons in Marlow Springs. Beginner friendly.</p><a href="{B}/advertise/" data-demo="On a real site this goes to the coach\'s booking page.">Book a lesson</a></div>'
SIGNUP = '<div class="pb-sign"><div><h2>Get new courts near you</h2><p>One short email when we add courts, leagues or events in your area.</p></div><form data-demo="Demo only. On your site, this adds the email to your list." class="pb-form"><input type="email" placeholder="you@email.com" aria-label="Your email"><button>Sign me up</button></form></div>'
def nav(cur=''):
    it = [('Courts', 'courts'), ('Gear', 'gear'), ('Events', 'events'), ('Blog', 'blog'), ('Advertise', 'advertise')]
    return f'<header class="pb-h"><a class="pb-logo" href="{B}/"><svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#D7F23C"/><g fill="#0F3D2E"><circle cx="10" cy="11" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="23" cy="15" r="2"/><circle cx="13" cy="18" r="2"/><circle cx="20" cy="23" r="2"/><circle cx="9" cy="23" r="1.6"/></g></svg><span>PicklePlay <i>Finder</i></span></a><nav>' + ''.join(f'<a href="{B}/{p}/"{" class=on" if p == cur else ""}>{n}</a>' for n, p in it) + '</nav></header>'
FOOT = f'<footer class="pb-f"><div><b>PicklePlay Finder</b><p>Find pickleball courts, clubs and gear near you.</p></div><nav><a href="{B}/about/">About</a><a href="{B}/contact/">Contact</a><a href="{B}/advertise/">Advertise</a><a href="{B}/privacy/">Privacy</a></nav><p class="pb-fn">This is an example site built by <a href="/">WhatToBuildAI</a>. Every court, brand, business, person, event and price shown is fictional. Gear guides on a real site would contain affiliate links.</p></footer>'

def card(c):
    n = COURTS.index(c)
    return f'<a class="pb-card{" feat" if c["feat"] else ""}" href="{B}/courts/{c["slug"]}/" data-city="{c["city"]}" data-t="{c["t"]}" data-q="{esc((c["n"] + " " + c["city"]).lower())}"><div class="pb-ph">{art(c, n)}{"<span class=pb-badge>Featured</span>" if c["feat"] else ""}</div><div class="pb-cb"><h3>{esc(c["n"])}</h3><p class="pb-city">{c["city"]}</p><ul><li>{c["k"]} courts</li><li>{c["t"]}</li><li>{"Lights" if c["lights"] else "No lights"}</li><li>{c["fee"]}</li></ul></div></a>'

def build(OUT, track=''):
    def page(path, title, body, cur=''):
        f = f'{OUT}{B}/{path}index.html'; os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, 'w', encoding='utf-8').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | PicklePlay Finder (example site)</title><meta name="robots" content="noindex,nofollow"><meta name="description" content="Example site built by WhatToBuildAI. All listings and advertisers are fictional."><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/pb.css?v=1">{track}</head><body>{BANNER}{nav(cur)}<div class="pb-w">{spon("top")}</div><main class="pb-w">{body}</main><div class="pb-w">{SIGNUP}{spon("bottom")}</div>{FOOT}<div class="pb-toast" id="pbt" hidden></div><script src="/assets/pb.js?v=1" defer></script></body></html>')
    feat = [c for c in COURTS if c['feat']]
    chips = '<div class="pb-chips" id="pbc"><button class="on" data-c="">All cities</button>' + ''.join(f'<button data-c="{x}">{x}</button>' for x in CITIES) + '<span></span><button data-ty="Indoor">Indoor</button><button data-ty="Outdoor">Outdoor</button></div>'
    search = f'<form class="pb-search" action="{B}/courts/" method="get"><input name="q" placeholder="City or zip code" aria-label="City or zip code"><button>Find courts</button></form>'
    # home
    page('', 'Find pickleball courts near you', f'''<section class="pb-hero"><div><h1>Find pickleball courts, clubs and gear near you</h1><p>{len(COURTS)} courts across {len(CITIES)} cities, with hours, fees, lights and whether you can play indoors.</p>{search}<p class="pb-try">Try: {" ".join(f'<a href="{B}/courts/?q={x.replace(" ", "+")}">{x}</a>' for x in CITIES)}</p></div><div class="pb-heroart">{art(COURTS[0], 0)}</div></section>
<div class="pb-sh"><h2>Featured courts</h2><a href="{B}/courts/">See all {len(COURTS)} courts &rarr;</a></div><div class="pb-grid">{"".join(card(c) for c in feat[:4])}</div>
<div class="pb-two"><div><div class="pb-sh"><h2>Browse by city</h2></div><div class="pb-cities">{"".join(f'<a href="{B}/courts/?q={x.replace(" ", "+")}"><b>{x}</b><span>{sum(1 for c in COURTS if c["city"] == x)} courts</span></a>' for x in CITIES)}</div></div>{LOCAL}</div>
<div class="pb-sh"><h2>Gear guides</h2><a href="{B}/gear/">All guides &rarr;</a></div><div class="pb-rows">{"".join(f'<a href="{B}/gear/{g[0]}/"><b>{g[1]}</b><span>{g[2]}</span></a>' for g in GUIDES)}</div>
<div class="pb-sh"><h2>Leagues and events</h2><a href="{B}/events/">All events &rarr;</a></div><div class="pb-rows">{"".join(f'<a href="{B}/events/"><b>{e[1]}</b><span>{e[2]} · {e[3]}</span></a>' for e in EVENTS[:3])}</div>
<div class="pb-sh"><h2>From the blog</h2><a href="{B}/blog/">All posts &rarr;</a></div><div class="pb-rows">{"".join(f'<a href="{B}/blog/{p[0]}/"><b>{p[1]}</b><span>{p[2]}</span></a>' for p in POSTS)}</div>''')
    # directory
    srt = sorted(COURTS, key=lambda c: not c['feat'])
    page('courts/', 'Pickleball court directory', f'<h1 class="pb-h1">Pickleball court directory</h1><p class="pb-lead">Featured courts appear first. They pay a small monthly fee for the top spots.</p>{search}{chips}<p class="pb-note" id="pbn" hidden></p><div class="pb-grid" id="pbg">{"".join(card(c) for c in srt)}</div><p class="pb-own">Own or run a court? <a href="{B}/advertise/">Claim your listing or get Featured</a></p>', 'courts')
    for c in COURTS:
        n = COURTS.index(c)
        near = [x for x in COURTS if x['city'] == c['city'] and x is not c][:3]
        page(f'courts/{c["slug"]}/', f'{c["n"]}, {c["city"]}', f'''<p class="pb-crumb"><a href="{B}/courts/">Courts</a> › {c["city"]}</p><div class="pb-list"><div><div class="pb-lph">{art(c, n)}{"<span class=pb-badge>Featured</span>" if c["feat"] else ""}</div><h1 class="pb-h1">{esc(c["n"])}</h1><p class="pb-city">{c["city"]}</p><p class="pb-lead">{esc(c["blurb"])}</p>
<dl class="pb-dl"><div><dt>Courts</dt><dd>{c["k"]}</dd></div><div><dt>Type</dt><dd>{c["t"]}</dd></div><div><dt>Lights</dt><dd>{"Yes" if c["lights"] else "No"}</dd></div><div><dt>Fees</dt><dd>{c["fee"]}</dd></div><div><dt>Hours</dt><dd>{c["hours"]}</dd></div><div><dt>Surface</dt><dd>{c["surf"]}</dd></div></dl>
<div class="pb-map"><svg viewBox="0 0 600 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="600" height="240" fill="#E6EFE4"/><g stroke="#fff" stroke-width="10"><line x1="0" y1="70" x2="600" y2="110"/><line x1="0" y1="190" x2="600" y2="170"/><line x1="140" y1="0" x2="180" y2="240"/><line x1="420" y1="0" x2="400" y2="240"/></g><rect x="210" y="20" width="150" height="60" rx="8" fill="#CFE3C8"/><path d="M300 150c-14-20-22-30-22-42a22 22 0 0 1 44 0c0 12-8 22-22 42z" fill="#0F3D2E"/><circle cx="300" cy="108" r="8" fill="#D7F23C"/></svg><span>Map placeholder. A real site shows a live map here.</span></div></div>
<aside class="pb-side"><div class="pb-own2"><b>Is this your court?</b><p>Claim it to update hours, add photos and reply to players.</p><a class="pb-btn" href="{B}/advertise/">Claim this listing</a><a class="pb-btn o" href="{B}/advertise/">Get Featured</a><small>This is how the site owner earns: courts pay to be claimed and featured.</small></div>{LOCAL}</aside></div>
<div class="pb-sh"><h2>More courts in {c["city"]}</h2></div><div class="pb-grid">{"".join(card(x) for x in near)}</div>''', 'courts')
    # gear
    page('gear/', 'Pickleball gear guides', f'<h1 class="pb-h1">Gear guides</h1><p class="pb-lead">Plain advice on what to buy first. Guides contain affiliate links, which means the site earns a small commission when you buy.</p><div class="pb-rows">{"".join(f"<a href={B}/gear/{g[0]}/><b>{g[1]}</b><span>{g[2]}</span></a>" for g in GUIDES)}</div>', 'gear')
    for s, t, d, items, intro in GUIDES:
        page(f'gear/{s}/', t, f'<p class="pb-crumb"><a href="{B}/gear/">Gear</a> › Guide</p><article class="pb-art"><h1 class="pb-h1">{t}</h1><p class="pb-lead">{d}</p><p class="pb-aff">This guide contains affiliate links. If you buy through them, we may earn a commission at no extra cost to you.</p><p>{intro}</p>' + ''.join(f'<div class="pb-prod"><div class="pb-pimg"><svg viewBox="0 0 120 120" aria-hidden="true"><rect width="120" height="120" rx="14" fill="{PAL[n % 5][0]}" opacity=".12"/>' + ('<rect x="38" y="14" width="44" height="62" rx="18" fill="' + PAL[n % 5][0] + '"/><rect x="54" y="74" width="12" height="32" rx="4" fill="#1E1E1E"/>' if items is PADDLES else '<path d="M22 78c0-10 10-12 22-16l22-18c6 0 8 14 20 18 8 3 14 6 14 14v6H22z" fill="' + PAL[n % 5][0] + '"/><rect x="22" y="82" width="78" height="8" rx="4" fill="#1E1E1E"/>') + f'</svg></div><div><small>{p[1]}</small><h2>{n + 1}. {p[0]}</h2><p>{p[3]}</p><ul>{"".join(f"<li>{x}</li>" for x in p[4])}</ul><a class="pb-btn" href="#" data-demo="Demo button. On a real site this is an affiliate link to the store.">Check price <span>around {p[2]}</span></a></div></div>' for n, p in enumerate(items)) + '<p class="pb-fine">All brands and products on this example site are made up.</p></article>', 'gear')
    # events
    page('events/', 'Pickleball leagues and events', '<h1 class="pb-h1">Leagues and events</h1><p class="pb-lead">Local leagues, clinics and tournaments.</p><div class="pb-ev">' + ''.join(f'<div><small>{e[0]}</small><h2>{e[1]}</h2><p class="pb-city">{e[2]} · {e[3]}</p><p>{e[4]}</p></div>' for e in EVENTS) + f'</div><p class="pb-own">Running an event? <a href="{B}/advertise/">List it here</a></p>', 'events')
    # blog
    page('blog/', 'Pickleball blog', f'<h1 class="pb-h1">Blog</h1><p class="pb-lead">Short, useful reads for new players.</p><div class="pb-rows">{"".join(f"<a href={B}/blog/{p[0]}/><b>{p[1]}</b><span>{p[2]}</span></a>" for p in POSTS)}</div>', 'blog')
    for s, t, d, secs in POSTS:
        page(f'blog/{s}/', t, f'<p class="pb-crumb"><a href="{B}/blog/">Blog</a> › Post</p><article class="pb-art"><h1 class="pb-h1">{t}</h1><p class="pb-lead">{d}</p>' + ''.join(f'<h2>{a}</h2><p>{b}</p>' for a, b in secs) + f'<p><a href="{B}/courts/">Find a court near you &rarr;</a></p></article>', 'blog')
    # advertise
    plans = [('Featured Listing', '$29', 'Your court at the top of its city, with a Featured badge.', ['Top placement in your city', 'Featured badge', 'Photos and a booking link']), ('Sponsor Banner', '$99', 'Your brand at the top and bottom of every page.', ['Shown on every page', 'Link to your site', 'One sponsor at a time']), ('Local Business Slot', '$49', 'For coaches, pro shops and clubs.', ['Shown on city and listing pages', 'Name, short pitch and a link', 'Limited to one per city'])]
    page('advertise/', 'Advertise with us', '<h1 class="pb-h1">Advertise with us</h1><p class="pb-lead">Reach local players who are looking for a place to play. Sample pricing below.</p><p class="pb-aff">Demo page. These prices are examples that show how a directory site like this can earn. They are not real offers.</p><div class="pb-plans">' + ''.join(f'<div><h2>{a}</h2><b>{b}<span>/mo</span></b><p>{c}</p><ul>{"".join(f"<li>{x}</li>" for x in d)}</ul><a class="pb-btn" href="#" data-demo="Demo button. On a real site this opens a checkout or contact form.">Get started</a></div>' for a, b, c, d in plans) + '</div><h2 class="pb-h2">Claim your listing</h2><p>Court owners and managers can claim a listing for free to correct hours and fees. Featured placement is a paid upgrade.</p>', 'advertise')
    for s, t, body in [('about', 'About', '<p>PicklePlay Finder is a simple directory of places to play pickleball, with gear guides and local events.</p><p>On a real site, this page tells the owner\'s story: who they are, why they love the game and how the directory is kept up to date.</p>'), ('contact', 'Contact', '<p>On a real site, this page has a contact form and an email address so players and court owners can reach the site owner.</p><form class="pb-form col" data-demo="Demo only. On your site, this sends you an email."><input placeholder="Your name" aria-label="Your name"><input type="email" placeholder="you@email.com" aria-label="Your email"><textarea rows="4" placeholder="Your message" aria-label="Your message"></textarea><button>Send message</button></form>'), ('privacy', 'Privacy', '<p>On a real site, this page explains what data the site collects, how email signups are used and how affiliate links and ads work.</p><p>Every site we build includes privacy, terms and disclaimer pages.</p>')]:
        page(f'{s}/', t, f'<article class="pb-art"><h1 class="pb-h1">{t}</h1>{body}</article>')

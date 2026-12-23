# The free breakdown: a plain to-do list for every idea, emailed as the first email after signup.
# build.py calls page(h, i, kind, esc) for each idea and hub(esc) for the general version.

K = {
 'dir': dict(what='a directory: one page that lists every option in one place',
  pages=['Home page with a search box and the full list', 'One page for each listing, with hours, location, contact and what it is known for', 'Category pages, like by neighborhood or by type', 'A "Submit a listing" page so people can add theirs', 'An About page that says who runs it'],
  gather=['A spreadsheet of your first 30 to 50 listings: name, address, phone, website, hours', 'Two or three categories to sort them by', 'One sentence on what makes each listing worth a visit'],
  tell=['Build a searchable directory from my spreadsheet', 'Give every listing its own page with a map link and a clear title', 'Add filters for category and area', 'Add a form where a business can submit or correct a listing', 'Mark a few spots on each page as "Featured" so I can offer them later'],
  visitors=['Email or message every business you list and tell them they are on the site. Many will share it.', 'Post the list in local Facebook groups when someone asks for a recommendation', 'Answer "where can I find..." questions on Reddit and Nextdoor with a link to the exact page'],
  mistakes=['Launching with 5 listings. Wait until you have at least 30.', 'Copying descriptions from other sites. Write one honest line of your own for each.', 'Letting hours and phone numbers go stale. Recheck them every few months.']),
 'calc': dict(what='a calculator: people type in a few numbers and get one clear answer',
  pages=['Home page with the calculator at the very top', 'A short "How this is calculated" section under it', 'Three to five related calculators or charts, each on its own page', 'A plain-English guide that explains the answer', 'An About page'],
  gather=['The exact question the calculator answers, in one sentence', 'The inputs a person would know off the top of their head', 'The formula or rule of thumb, from a source you trust', 'Two or three example results you can check by hand'],
  tell=['Build a calculator that works instantly as I type, with no page reload', 'Show the answer in big text, then one line that explains it', 'Add a "How we calculate this" section with the formula in plain English', 'Add a button to copy or print the result', 'Make it work perfectly on a phone'],
  visitors=['Share it where people ask the question it answers: Reddit, Facebook groups and forums', 'Send it to a few bloggers or YouTubers who cover the topic. They often link to useful tools.', 'Make one short post or video showing a real example'],
  mistakes=['Asking for too many inputs. Three or four is plenty.', 'Not checking the math against real examples before you launch', 'Hiding the calculator under a long introduction']),
 'guide': dict(what='a guide site: clear answers for beginners, organized so they can find what they need',
  pages=['Home page that says who the guide is for and where to start', 'A "Start here" page for total beginners', '8 to 12 guide pages, each answering one question people search for', 'A page of recommended gear or resources', 'An About page with your own story'],
  gather=['The 10 questions beginners ask most. Write them down exactly as people say them.', 'Your own honest answer to each, even in rough notes', 'A few of your own photos if you have them'],
  tell=['Build a guide site with one page per question from my list', 'Start each page with the short answer, then the details', 'Add a table of contents and links between related pages', 'Add a "Start here" path that walks a beginner through the pages in order', 'Keep the writing simple and friendly, with no jargon'],
  visitors=['Answer beginner questions on Reddit and Facebook groups, linking to the page that covers it', 'Pin your best pages on Pinterest if the topic is visual', 'Turn each guide into one short post for X or Facebook'],
  mistakes=['Trying to cover everything on day one. Ten strong pages beat fifty thin ones.', 'Writing for experts. Write for the person who started last week.', 'Publishing AI text you have not read. Check every fact yourself.']),
 'compare': dict(what='a comparison site: side-by-side answers so people can pick without reading 20 reviews',
  pages=['Home page with your top comparisons', 'One page per matchup, like "A vs B"', 'A "Best for" page for each type of buyer, like beginners or small budgets', 'A buying guide that explains what the specs mean', 'An About page that says how you compare things'],
  gather=['The 10 to 15 products or options people choose between most', 'Price, key features and who each one suits', 'Your honest pick for each type of buyer', 'Links to where each one is sold'],
  tell=['Build comparison pages with a side-by-side table at the top', 'Put a one-line verdict above each table: who should pick which', 'Add a "Best for" summary page', 'Add clearly labeled buttons to check the price for each product', 'Add a short disclosure that some links may earn a commission'],
  visitors=['Answer "which should I buy" questions in forums and groups with your comparison page', 'Make a simple chart image for each matchup and share it on Pinterest and X', 'Update prices often, and say when the page was last checked'],
  mistakes=['Calling everything great. People trust a site that says what to skip.', 'Comparing products you know nothing about. Stick to your hobby.', 'Forgetting the affiliate disclosure. It is required.']),
 'cal': dict(what='a calendar site: every date people need for this topic on one page',
  pages=['Home page showing what is coming up this week and this month', 'A full calendar page with filters', 'One page per event or date, with time, place and details', 'A "Submit an event" page', 'An email signup for a weekly roundup'],
  gather=['Every event or key date for the next two months, in a spreadsheet', 'The official source for each, so you can confirm dates', 'Categories, like free, family or beginner friendly'],
  tell=['Build a calendar from my spreadsheet with a list view and a month view', 'Show "This week" at the top of the home page', 'Give each event its own page with an "Add to my calendar" button', 'Add a form for people to submit events', 'Add an email signup for a weekly list'],
  visitors=['Tell every organizer their event is listed. They will share the link.', 'Post "what is happening this weekend" in local or hobby groups every Thursday', 'Send the weekly email. People forward these.'],
  mistakes=['Letting old events pile up. Past dates should drop off by themselves.', 'Listing dates without checking the official source', 'Skipping the email list. A calendar is a perfect reason to subscribe.']),
 'quiz': dict(what='a quiz site: a few quick questions that end in a personal answer',
  pages=['Home page with a big "Start the quiz" button', 'The quiz: 5 to 8 questions, one per screen', 'One result page for each outcome, with advice and next steps', 'A guide that explains the results in more depth', 'An About page'],
  gather=['The 4 to 6 possible results', 'The questions that sort people into those results', 'What you would honestly recommend for each result'],
  tell=['Build a quiz with one question per screen and a progress bar', 'Score the answers and send each person to the matching result page', 'Make each result page shareable, with its own title and image', 'Add an optional email box to send the result to themselves', 'Add product or resource suggestions on each result page'],
  visitors=['Share the quiz in groups for your hobby. People love posting their result.', 'Make short posts like "Which one are you?" with a link', 'Ask a few friends to take it and tell you where they got stuck'],
  mistakes=['Too many questions. Under two minutes is the goal.', 'Results that all sound the same', 'Asking for an email before showing the result. Show it first.']),
 'lookup': dict(what='a lookup tool: people search one thing and get a clear answer on one clean page',
  pages=['Home page with one big search box', 'One answer page for each item people look up', 'Browse pages, like A to Z or by category', 'A short guide that explains how to read the answers', 'An About page that says where the information comes from'],
  gather=['A spreadsheet of your first 50 to 100 items', 'The same 4 or 5 facts for every item', 'The sources you used, so people can trust it'],
  tell=['Build a searchable lookup from my spreadsheet, with results as I type', 'Give every item its own page with the answer at the top', 'Add browse pages by letter and by category', 'Add a "Suggest an item" form', 'Show where the information comes from on every page'],
  visitors=['Answer the exact question in forums and groups, with a link to the item page', 'Share a "did you know" fact from the site a few times a week', 'Each item page can show up on Google on its own, so keep adding items'],
  mistakes=['Launching with too few items for the search to feel useful', 'Mixing up formats so every page looks different', 'Guessing at facts. If you are not sure, leave it out.']),
 'map': dict(what='a spots guide: the best places for this hobby, organized by area',
  pages=['Home page with the top spots and a list by area', 'One page per spot, with directions, what to expect and tips', 'Area pages, like by city, county or region', 'A "Suggest a spot" page', 'A beginner page: what to bring and what to know'],
  gather=['Your first 25 to 40 spots, with location and a map link', 'What makes each one good, how hard it is and the best time to go', 'Your own photos if you have them. Never use photos you do not own.'],
  tell=['Build a guide from my spreadsheet with one page per spot', 'Add filters for area and difficulty', 'Add a map link and a quick facts box on every spot page', 'Add a form to suggest a spot', 'Make it fast and easy to use on a phone, since people open it on the go'],
  visitors=['Share a single spot page when someone asks "where should I go" in a group', 'Post one spot a day on Facebook, X or Pinterest', 'Ask people who visit to send tips and updates'],
  mistakes=['Vague directions. Be specific about parking and access.', 'Listing private land or places that do not allow visitors', 'Not saying when the info was last checked']),
 'track': dict(what='a tracker: prices or values for this hobby, kept current in one place',
  pages=['Home page with the latest numbers and what changed', 'One page per item you track', 'A page that explains how to read the numbers', 'An email signup for alerts or a weekly summary', 'An About page that says where the numbers come from'],
  gather=['The 20 to 40 items you will track first', 'A source for each number that you are allowed to use', 'How often you can realistically update: daily, weekly or monthly'],
  tell=['Build a tracker from my spreadsheet with a table on the home page', 'Give each item its own page with its history', 'Show the date of the last update on every page', 'Add an email signup for a weekly summary', 'Make it simple for me to update by editing one spreadsheet'],
  visitors=['Share notable changes in groups and forums for your hobby', 'Send the weekly summary email', 'Collectors and deal hunters check back often, so a regular update schedule matters most'],
  mistakes=['Promising daily updates you cannot keep up with', 'Showing numbers with no date or source', 'Giving advice on what to buy or sell. Share the numbers and let people decide.']),
 'print': dict(what='a printables site: checklists, templates and planners people download and use',
  pages=['Home page showing your best printables', 'One page per printable, with a preview and a download button', 'Category pages', 'A free sample in exchange for an email', 'A small shop page for your paid bundles'],
  gather=['A list of 8 to 10 printables people in your hobby would use', 'What goes on each one, in rough notes', 'Which 2 or 3 you will give away free'],
  tell=['Design a clean, printable page for each item on my list', 'Build a site with a preview and a download button for each', 'Add an email signup that sends the free sample', 'Add a simple shop page that links to my paid bundle', 'Make every printable look good in black and white'],
  visitors=['Pinterest is the best place for printables. Pin every one with a clear title.', 'Share the free ones in Facebook groups for your hobby', 'Ask people to send a photo of it in use'],
  mistakes=['Printables that look pretty but are hard to write on', 'Giving everything away, or nothing. Free samples build the list, bundles earn.', 'Forgetting to test how it prints']),
 'email': dict(what='an email newsletter with a simple site behind it',
  pages=['Home page with one job: get the email signup', 'An archive of past issues', 'A "Best of" page for new readers', 'A sponsor page that says who reads it', 'An About page with your story'],
  gather=['What every issue will include, in three bullet points', 'How often you will send it. Weekly is plenty.', 'Your first three issues, drafted before you launch'],
  tell=['Build a simple site around a newsletter signup', 'Add an archive page where each issue gets its own page', 'Add a clear promise above the signup box: what they get and how often', 'Connect the signup to a free email tool', 'Add a sponsor page I can fill in later'],
  visitors=['Share one useful piece from each issue on X, Facebook or Reddit with a link to subscribe', 'Ask every reader to forward it to one friend', 'Swap mentions with another small newsletter in a nearby topic'],
  mistakes=['Starting without a schedule you can keep', 'Writing long issues. Short and useful wins.', 'Buying a list or adding people who did not ask. Never do this.']),
 'cards': dict(what='a simple, focused website that does one job well',
  pages=['Home page that says what the site does in one sentence', 'The main page or tool the site is built around', '5 to 10 supporting pages that answer common questions', 'An email signup', 'An About page that says who runs it'],
  gather=['One sentence on who the site is for and what it helps them do', 'The information the site needs, in a spreadsheet or rough notes', 'The 10 questions people ask most about this topic'],
  tell=['Build a clean, friendly site around the one main job', 'Put the most useful thing at the top of the home page', 'Add a page for each common question from my list', 'Add an email signup and a contact page', 'Make it fast and easy to use on a phone'],
  visitors=['Share it where people already talk about this: Reddit, Facebook groups and forums', 'Answer real questions and link to the page that covers it', 'Post one useful tip from the site a few times a week'],
  mistakes=['Trying to do five things. Pick the one job and do it well.', 'Waiting for it to be perfect before you launch', 'Publishing AI text you have not read']),
}

MON = {
 'Featured listings and sponsors': ['Mark two or three "Featured" spots on your busiest pages', 'Once you have steady visitors, email a few businesses in the space and offer a featured spot for a small monthly fee', 'Add a "Sponsor this site" page that says who visits'],
 'Ads and affiliate links': ['Join the partner program of a store you already recommend, and use their links for the products you mention', 'Add a short disclosure that some links may earn a commission', 'Hold off on ads until you have steady visitors. They pay very little before that.'],
 'Featured listings from local businesses': ['Mark a few "Featured" spots at the top of your list and category pages', 'After a month or two of traffic, email three local businesses and offer a featured spot', 'Keep the basic listing free for everyone. That is what makes the site worth visiting.'],
 'Affiliate commissions': ['Join the partner programs of the stores that sell what you cover', 'Use your partner links on the "check price" buttons', 'Add a clear disclosure on every page with those links. It is required.'],
 'Sponsors': ['Add a "Sponsor" page that says who reads the site and how many', 'Start with one small sponsor that truly fits your readers', 'Always label sponsored spots as sponsored'],
 'Selling digital downloads': ['Bundle your best pages or printables into one download', 'Sell it for a few dollars through a simple checkout tool', 'Give one piece away free to build your email list'],
 'Ads and a paid pro version': ['Keep the main tool free', 'Later, add a small paid version with extras people ask for, like saving results or removing ads', 'Hold off on ads until you have steady visitors'],
 'Paid listings': ['Keep basic listings free', 'Offer a paid "boosted" listing that sits at the top for a set time', 'Add a simple page that explains the price and what they get'],
 'Monthly memberships': ['Keep most of the site free so people can find it', 'Offer a small monthly membership for the extras, like alerts or a members-only section', 'Start it only after people ask for more'],
 'Leads and featured listings': ['Add a "Request a quote" or contact form that goes to a featured business', 'Offer featured spots to the businesses that want those requests', 'Tell visitors clearly who will contact them'],
}


def _ck(items, esc):
    return '<ul class="bkl">' + ''.join('<li><label><input type="checkbox"><span>' + esc(x) + '</span></label></li>' for x in items) + '</ul>'


def _sec(n, title, intro, body):
    return '<section class="bk"><div class="bkh"><i>' + str(n) + '</i><h2>' + title + '</h2></div>' + ('<p class="bki">' + intro + '</p>' if intro else '') + body + '</section>'


def body(t, d, hl, kind, money, esc, more=''):
    k = K.get(kind) or K['cards']
    tl = t[0].lower() + t[1:] if t and not t[:2].isupper() else t
    topic = hl or 'your topic'
    s = []
    s.append(_sec(1, 'Know what you are building', esc(t + ' is ' + k['what'] + '.') + (' ' + esc(d) if d else ''), _ck(['Write one sentence: who is this for, and what does it help them do?', 'Look at two or three sites that do something similar. Note what is confusing or missing on each.', 'Decide the one thing your site will do better, even if it is small.'], esc)))
    s.append(_sec(2, 'Gather what you need first', 'AI builds the site. It cannot know the real information that goes in it. That part is yours.', _ck(k['gather'], esc)))
    s.append(_sec(3, 'Plan the pages', 'This is every page the first version needs. Nothing more.', _ck(k['pages'], esc)))
    s.append(_sec(4, 'Tell your AI what to build', 'Open Claude and describe the site in plain English. Cover each of these, one at a time, and look at the result after each step.', _ck(k['tell'] + ['Use a clean, modern design with large text that is easy to read on a phone', 'Give every page its own clear title and description for Google', 'Add a privacy page and a contact page'], esc)))
    s.append(_sec(5, 'Put it online', 'This is the part most people expect to be hard. It takes about an hour the first time.', _ck(['Buy a domain name. A .com is about $12 a year. Short and easy to spell beats clever.', 'Open a free GitHub account. This is where the site lives, and the hosting can be free.', 'Ask Claude to walk you through putting the site on GitHub Pages, step by step', 'Connect your domain name and turn on the secure padlock (HTTPS)', 'Open the site on your phone and click every link'], esc)))
    s.append(_sec(6, 'Get it on Google', 'A new site is invisible until Google knows it exists.', _ck(['Add the site to Google Search Console. It is free.', 'Submit your sitemap. Ask Claude to create one if the site does not have it.', 'Make a list of 10 searches you want to show up for. Start with: "' + tl + '", "best ' + topic + ' for beginners" and the questions you hear most.', 'Add one new page a week that answers one real search', 'Check Search Console every week to see which searches are finding you'], esc)))
    s.append(_sec(7, 'Get your first visitors', 'Do not wait for Google. Go where people who love ' + esc(topic) + ' already are.', _ck(k['visitors'] + ['Pick one place and show up three times a week. Do not try to be everywhere.'], esc)))
    s.append(_sec(8, 'Set up how it earns', 'The most natural way for this idea: ' + esc(money[0].lower() + money[1:]) + '. Nothing here is guaranteed, and it takes time.', _ck(MON.get(money, MON['Ads and affiliate links']) + ['Start collecting emails from day one, with one clear reason to join'], esc)))
    s.append(_sec(9, 'Know what it costs', '', _ck(['Domain name: about $12 a year', 'Hosting: free on GitHub Pages', 'AI: a Claude plan while you are building', 'Email tool: free to start', 'Your time: an afternoon for a first version, then an hour or two a week'], esc)))
    s.append(_sec(10, 'Avoid these mistakes', '', _ck(k['mistakes'] + ['Stopping after launch. The sites that work are the ones that keep getting a little better.'], esc)))
    cta = '<div class="bkc"><h2>Want to skip the hard part?</h2><p>Step 4 is where most people get stuck: knowing exactly what to ask for. There are two shortcuts.</p><div class="bkb"><a class="btn" href="/build-prompt">Get the build prompt, $97</a><a class="btn o" href="/done-for-you">Have it built for you, $499</a></div><p class="fine">One time. No monthly fee to us. You own the site either way.</p></div>'
    return '<div class="bkw">' + ''.join(s) + cta + more + '<p class="gprint"><a class="btn o" href="javascript:window.print()">Print this list</a></p></div>'

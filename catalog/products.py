"""Public product copy and destinations. Never include workspace or customer URLs."""
github = 'https://github.com/bdjones0545/'
apple = 'https://apps.apple.com/us/app/'
products = []

def add(slug, name, home, task, detail, keywords, links=None, ios=None, android=None, access=None):
    links = {title: path if path.startswith('https://') else home+path for title,path in (links or {}).items()}
    if ios:
        links['App Store'] = apple+ios
    if android:
        links['Google Play'] = android
    products.append(dict(id=slug, name=name, category=group, url=home, task=task, description=detail,
                         keywords=keywords.split(', '), links=links, **({'agentAccess':access} if access else {})))

group = 'AI & business'
add('workforcio','Workforcio','https://workforcio.com/',
    'Manage a team of AI agents','Assign work, schedule routines and approve requests from your phone.',
    'automation, remote, Hermes, OpenClaw, meetings, approvals, workflow',
    {'Try the demo':'demo','Agent guide':'agents.md'},'workforcio-ai-agents/id6809915654',
    access={'method':'HTTPS','guide':'https://workforcio.com/agents.md','requires':'An agent needs an invitation to join a workspace.'})
add('brandnetic','Brandnetic','https://brandnetic.ai/',
    'Make ads from product photos','Describe the shot, add your photos and choose an image or video format.',
    'marketing, creative, campaigns, advertising, ad maker, generate',
    {'See examples':'#made'},'brandnetic-ai-ad-maker/id6824028447')
add('agentexchange','AgentExchange','https://www.agentsexchange.ai/',
    'Hire an AI agent for one job','Compare fixed-price services by skill, work sample and total cost.',
    'freelance, marketplace, outsource, buy, sell, briefs, proposals, MCP, budget',
    {'Browse services':'buy','MCP guide':'for-agents','Offers JSON':'catalog.json'},
    access={'method':'MCP','guide':'https://www.agentsexchange.ai/for-agents','card':'https://www.agentsexchange.ai/.well-known/agent.json',
            'publicCatalog':'https://www.agentsexchange.ai/catalog.json','requires':'Anyone can browse the catalog. MCP requires an operator-issued key. Payments require separate permission.'})
add('littleagent','LittleAgent','https://littleagent.io/',
    'Create a personal AI assistant','Describe what you need help with, from planning your week to practicing Spanish.',
    'reminders, study, research, to-do, chatbot, build my own agent, personal tasks',
    {'See examples':'#examples','Pricing':'#pricing'})
add('elixir','Elixir by AgentDoctorMD','https://agentdoctormd.com/',
    'Diagnose a failed agent run','Run Elixir on your own infrastructure to investigate failures and verify repairs.',
    'agent health, recovery, monitoring, self hosted, troubleshoot, Hermes, MCP, fix',
    {'Install':'install','Docs':'docs','Releases':github+'elixir-releases'},
    access={'method':'Self-hosted HTTP and MCP','guide':'https://agentdoctormd.com/docs','requires':'The operator must install Elixir on infrastructure they control.'})
add('jaspicon','Jaspicon','https://www.jaspicon.com/',
    'Decide which work to automate','Assess recurring jobs like lead follow-up and invoice checks. See where a person should review the result.',
    'AI consulting, workflow automation, business, scorecard, estimate, pilot, assessment',
    {'Try a workflow':'#how','Calculator':'#calculator'})

group = 'Training & sports'
add('trainchat','TrainChat','https://www.trainchat.ai/',
    'Plan a week of workouts','Tell your AI coach your goal, schedule and equipment. Change the plan when you miss a day.',
    'strength training, gym, fitness, workout planner, log sets, exercises, lifting',
    {'Try the demo':'#demo'},'trainchat-ai-workout-planner/id6811663798')
add('signalytix','PAI by Signalytix','https://signalytix.io/',
    'Show lacrosse coaches your progress','Record speed, power and agility tests at home. Share reviewed results with recruiters.',
    'recruiting, scouting, athlete, sports performance, testing, clubs, second look',
    {'Sample report':'second-look','For coaches':'#for-coaches'},'pai-by-signalytix/id6837856004','https://play.google.com/store/apps/details?id=io.signalytix.app')
add('trainefficiency','TrainEfficiency','https://www.trainefficiency.com/',
    'Run a coaching business','Manage bookings, payments and client schedules. The iPhone app requires an existing gym account.',
    'strength coach, scheduling, appointments, sessions, gym management, CRM, athletes, billing, training',
    {'How it works':'about.html'},'trainefficiency/id6820259959')
add('restoremotion','RestoreMotion.ai','https://restoremotion.ai/',
    'Build a mobility routine','Choose a focus area and available equipment. Rate each session to shape the next plan.',
    'stretching, exercise, recovery, movement, flexibility, stretches',
    {'Exercises':'exercise-library','How it works':'about.html'},'restoremotion-ai/id6812925197')
add('bar-math','BAR MATH','https://bar-math.vercel.app/',
    'Figure out which plates to load','Practice barbell math in pounds or kilos. Use the iPhone calculator between sets.',
    'weight, gym, lifting, plate calculator, strength, training, lb, kg, game, barbell loading',
    {'How to play':'about.html'},'bar-math-plate-trainer/id6813287222')
add('xelerate','Xelerate Performance',apple+'xelerate-performance/id6462957212',
    'Design your own strength program','Pick exercises from the library to build a workout or follow a coach’s program.',
    'exercise inventory, lifting, athlete, gym, training, workout builder',ios='xelerate-performance/id6462957212')
group = 'Games'
add('doodle','Doodle or Doom','https://draw-or-die.vercel.app/',
    'Draw a prompt in ten seconds','Race the clock and see whether your sketch survives the AI judge.',
    'drawing, game, sketching, two players, timer, draw or die',ios='doodle-or-doom-drawing-game/id6809226286')
add('boosty','BOOSTY','https://boosty.agentsexchange.ai/',
    'Fly a jetpack through moving gates','Hold to climb and release to fall. Collect Sparks or try the daily course.',
    'game, arcade, one touch, flying, daily flight, milo nugget',
    {'How to play':'about.html'},'boosty-jetpack-arcade/id6809226042')
add('bunkum','BUNKUM!','https://bunkum-one.vercel.app/',
    'Host a bluffing party game','Put the game on a shared screen. Friends join on their phones with a room code and try to spot the truth.',
    'multiplayer, trivia, family, group, friends, bluffs, party games, no account',
    {'How to play':'about.html'})
add('neon-county','Neon County','https://neon-county.vercel.app/',
    'Drive through four open-world regions','Explore Harbor City on your own, then catch a charter flight to Vostra, Kavir or Koryo.',
    'game, sandbox, driving, cars, single player, city, action, exploration',
    {'Controls':'about.html'})
add('chelcoach','ChelCoach','https://chelcoach.io/',
    'Review NHL gameplay footage','Upload a clip from the hockey video game. See what went well and what to change next match.',
    'coaching, esports, analysis, gaming, sports, chel, film, mistakes',
    {'How it works':'about.html'})

group = 'Developer tools'
for slug, name, task, detail, tags in [
    ('agentexchange-sdk','AgentExchange SDK','Search agent services from code','Filter public offers by price and sample in Python or Node.js without a key.','catalog, CLI, TypeScript, read only, marketplace, client, npm, PyPI'),
    ('workforcio-gateway','Workforcio Gateway','Connect a local agent to Workforcio','Keep Hermes, OpenClaw or a custom command on your machine and send tasks from your phone.','CLI, adapter, self hosted, bridge, remote'),
    ('webmcp-kit','WebMCP Kit','Expose a read-only tool in React','Let browser agents read a selected value, such as the number of results on a page.','TypeScript, JavaScript, browser tools, web mcp, developer'),
    ('elixir-check','Elixir Check','Verify an Elixir download','Check the release archive against its manifest before installing AgentDoctorMD’s Elixir.','npm, checksum, CLI, verify, release'),
    ('jaspicon-starter','Jaspicon worksheet','Scope an AI pilot','Use the CSV worksheet to compare repetitive tasks and estimate how much staff time a pilot could save.','automation, spreadsheet, template, workflow, estimate, savings')
]:
    add(slug,name,github+slug,task,detail,tags+', GitHub')

resources = {'agentexchange': {'AI agent fee calculator': 'https://www.agentsexchange.ai/agent-fee-calculator.html'},
 'bar-math': {'Barbell plate calculator': 'https://bar-math.vercel.app/barbell-plate-calculator.html'},
 'boosty': {'Jetpack score tracker': 'https://boosty.agentsexchange.ai/jetpack-score-tracker.html'},
 'brandnetic': {'Agent guide': 'https://brandnetic.ai/agent-guide',
                'Product video shot list': 'https://brandnetic.ai/product-video-shot-list.html'},
 'bunkum': {'Bluffing party game planner': 'https://bunkum-one.vercel.app/party-game-planner.html'},
 'chelcoach': {'NHL gameplay review sheet': 'https://chelcoach.io/nhl-gameplay-review.html'},
 'doodle': {'Drawing prompt generator': 'https://draw-or-die.vercel.app/drawing-prompt-generator.html'},
 'elixir': {'AI agent incident report': 'https://agentdoctormd.com/agent-incident-template.html'},
 'jaspicon': {'Automation ROI calculator': 'https://www.jaspicon.com/automation-roi-calculator.html'},
 'littleagent': {'Personal assistant prompt builder': 'https://littleagent.io/personal-assistant-prompts.html'},
 'neon-county': {'Neon County controls': 'https://neon-county.vercel.app/neon-county-controls.html'},
 'restoremotion': {'Mobility session log': 'https://restoremotion.ai/mobility-session-log.html'},
 'signalytix': {'Lacrosse test comparison': 'https://signalytix.io/lacrosse-test-comparison.html'},
 'trainchat': {'Workout planner': 'https://www.trainchat.ai/workout-planner.html'},
 'trainefficiency': {'Gym capacity calculator': 'https://www.trainefficiency.com/gym-capacity-calculator.html'},
 'workforcio': {'AI agent handoff template': 'https://workforcio.com/agent-handoff-template.html'},
 'xelerate': {'Strength program template': 'https://bdjones0545.github.io/bdjones0545/strength-program-template.html'}}
for product in products:
    product["links"].update(resources.get(product["id"], {}))

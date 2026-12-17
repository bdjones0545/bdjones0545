"""Short, task-specific comparisons. Link labels resolve to the same records as search."""
guides=[
    ('choose-ai-tools','Choosing an AI tool','Which AI app fits the job?',
     'Start with the result you need. A finished piece of work, a personal assistant and a team you manage each call for a different setup.',[
      ('I need one finished piece of work','agentexchange','Browse services','If you need a research brief by Friday, compare sellers’ samples and total prices. Agree on what the brief should contain and check the review deadline before you order.'),
      ('I want an assistant of my own','littleagent','See examples','Give it a recurring personal task. For Spanish practice, describe your level and ask it to quiz you on the words you missed yesterday.'),
      ('I need to review what my team does','workforcio','Try the demo','Open the demo workspace. Look at how Josh drafts an agent with a role, tools and schedule for you to approve. If your agent already runs locally, look at Workforcio Gateway.'),
      ('I have a backlog of repetitive work','jaspicon','Try a workflow','Start with a recent invoice or lead. Walk through the example and mark the point where someone has to check the draft. Use the assessment to decide which task to try first.'),
      ('I want a video ad for a product','brandnetic','See examples','Pick an example close to your product, such as the running shoe or cold brew. Look at the prompt, then describe the camera move and product detail you want to keep in view.'),
      ('An agent keeps failing','elixir','Install','Elixir runs on your own infrastructure. Read the requirements and try the test incident before connecting it to a live agent.')
    ]),
    ('training-apps','Comparing training apps','Which training app do I need?',
     'If your coach already added you to a gym schedule, go straight to TrainEfficiency. For a plan you can change between workouts, try TrainChat.',[
      ('My schedule changed and I have 30 minutes','trainchat','Try the demo','Choose the shorter workout request in the demo. Compare the sets before and after, then undo the change.'),
      ('I need to book a session with my gym','trainefficiency','How it works','Ask your coach to add you to the organization before you sign in on iPhone. Coaches can check attendance and session balances there too.'),
      ('I want to show a recruiter what changed','signalytix','Sample report','Compare the two test dates in the fictional lacrosse report. The 10-yard dash got faster while the shuttle took longer. Open each test to read the sample film notes.'),
      ('I want to choose my own exercises','xelerate','App Store','Use the exercise inventory to assemble a workout. You can also follow a coach’s program in the app.'),
      ('I want a guided mobility session','restoremotion','Exercises','Browse movements first. For a guided plan, choose the area you want to focus on and the equipment you have. Rate the effort after your session.'),
      ('I need 185 lb on a 45 lb bar','bar-math','How to play','The plates need to total 140 lb. Split that across the two sides and put a 45 and a 25 on each end. Practice another target or open the calculator on iPhone.')
    ]),
    ('games','Picking a game','What can we play together?',
     'For a group with phones and one shared screen, pick BUNKUM! For two people who want a quick drawing challenge, try Doodle or Doom.',[
      ('We have a TV and everyone has a phone','bunkum','How to play','Show the host screen on the TV. Each player enters the four-letter room code, writes a bluff and tries to pick the real answer. Players can join without accounts.'),
      ('There are two of us','doodle',None,'Choose the two-player option and draw each prompt before the timer runs out. The AI judge scores the drawings.'),
      ('We want to compare scores on the same course','boosty','How to play','Choose Daily Flight on each device. Hold to climb, release to drop and compare how far you got on today’s course.'),
      ('I want a city to explore on my own','neon-county','Controls','Start in Harbor City. Use WASD to move and E to enter a vehicle. Head to Harbor Air when you want a change of scenery.'),
      ('I want feedback on the hockey game I played','chelcoach','How it works','Save a clip that includes the play leading up to a mistake. Upload it to ChelCoach and pick one thing from the report to try in the next match.')
    ]),
    ('agent-developer-tools','Agent integration guide','Which agent tool should I connect?',
     'Start with the public catalog for read-only search. Connecting an agent to a private workspace or placing an order takes separate authorization.',[
      ('Search for a service without signing in','agentexchange-sdk',None,'Use the Python or Node.js client. For a $500 ceiling, set the total budget to 50,000 cents. Treat a missing price as a request for a quote.'),
      ('Let an agent work with marketplace contracts','agentexchange','MCP guide','Read the operator setup guide before connecting an MCP client. A new key cannot pay. The owner must grant payment permission separately.'),
      ('Send tasks to a CLI on my machine','workforcio-gateway',None,'Start with the local adapter example. The gateway connects a custom command, Hermes or OpenClaw to Workforcio.'),
      ('Let a browser agent read a React page','webmcp-kit',None,'Start with the result count example. Return the number of matching records and keep the records themselves out of the response.'),
      ('Check a release before installing it','elixir-check',None,'Use the checker to compare an Elixir archive against the release manifest before unpacking it.'),
      ('Decide what to build first','jaspicon-starter',None,'Walk through one recurring job with the person who did it. Use the worksheet to record the time spent, the approval step and what should make the agent stop.')
    ])
]

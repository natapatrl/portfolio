"""All site text lives here. Edit this file, then run: python3 _build/build.py"""

SITE = {
    "name": "Natapatr Lorsathian",
    "short": "Nat",
    "published": "2026",     # copyright notice: the year the site first went live
    "base_url": "https://natapatrl.github.io/portfolio/",
    "description": "Natapatr (Nat) Lorsathian - gameplay, level and UX/UI designer. "
                   "Puzzle, platformer and level design work in Unity, Unreal and UEFN.",
    "email_user": "natapatr.lors",
    "email_domain": "gmail.com",
    "linkedin": "https://www.linkedin.com/in/natapatrl",
    "linkedin_label": "Natapatr (Nat) Lorsathian",
    "itch": "https://twonah.itch.io/",
}

HOME = {
    # Home windows read like a game's UI (player profile, loadout), not a code terminal.
    "profile_title": "PLAYER PROFILE",
    "player_label": "PLAYER",
    "player": "NAT",
    "bio": "A great game must first and foremost feel good to play.",   # Nat's own sentence, from the old About page
    "class_label": "CLASS",
    # Shown as the colour-coded discipline chips used on the project tags.
    "classes": ["Gameplay Design", "Level Design", "UX/UI Design"],
    "loadout_label": "LOADOUT",
    "tools": ["Unity", "Unreal", "Figma"],
    "latest_title": "LATEST PROJECT",
    "latest_tag": "NEW",
    "quest_label": "DESIGN QUEST:",
    "quest": "DEFEAT FRUSTRATION",
    "reward": "USER REWARD: +100 DESIGN POINTS",
    # Projects shown under the quest band on the home page (by slug). The Projects page lists all.
    "picks": ["peritoneum", "world-x-recipe", "biotech-lab"],
}

ABOUT = {
    "title": "WHO AM I?",
    # Interactive chat. Nat's messages are the left (lavender) bubbles; the reader's picks are
    # the right (mint) bubbles. Each topic disappears once asked. When none are left, the only
    # option is the final link.
    #   - "after": a follow-up, only offered once the topic with that id has been asked
    #     (shown first in the options, since it continues the conversation).
    #   - An answer line can be {"link": text, "to": "latest"}: Nat sends a link. "latest" is
    #     the first project in PROJECTS (the one featured on Home), so it follows the list order;
    #     "contact" is the Contact page.
    # Text is kept general on purpose (no project names): details live on the project pages.
    "intro": [
        "Hi, I'm Natapatr. Nat for short.",
        "I'm a game designer, currently based in Bangkok, Thailand.",
        "Level design and UX/UI are my favorites.",
    ],
    "topics": [
        {
            "id": "start",
            "q": "How did you get into game design?",
            "a": [
                "Frustration, mostly. At a lot of everyday things, games included.",
                "One mobile game I used to play changed its UI and font 3 times in a month. "
                "I had to relearn it every time, and misclicks cost me matches.",
                "Others reworked characters into something more basic, and the charm was gone.",
                "That's what made me want to start designing.",
            ],
        },
        {
            "id": "instead",
            "after": "start",
            "q": "So what would you do?",
            "a": [
                "Keep the skill ceiling, lower the floor. Usually that means less for the player to "
                "remember and process at once.",
                "And don't make players relearn what they already know. Changes get built around "
                "the old layout, like button placements and keybinds.",
            ],
        },
        {
            "id": "approach",
            "q": "How do you approach design?",
            "a": [
                "I break things down to the fundamentals first: why they work, and where they fail.",
                "Then I look at it from a completely different angle, like a player's instead of a "
                "designer's. Same song, different instrument.",
            ],
        },
        {
            "id": "pillars",
            "after": "approach",
            "q": "How do you decide what goes in?",
            "a": [
                "It has to serve the game's design pillars. If it can't, it usually doesn't make the "
                "cut, unless it's a big QOL win.",
            ],
        },
        {
            "id": "frustration",
            "q": "Challenge vs frustration?",
            "a": [
                "When it's overly repetitive, but mostly when effort goes unrewarded. Every action "
                "should get a reaction.",
                "That's why I'd rather add levels that teach each step than hold the player's hand. "
                "Figuring it out yourself is the reward.",
            ],
        },
        {
            "id": "now",
            "q": "Working on anything now?",
            "a": [{"link": "Check out my latest work here", "to": "latest"}],
        },
        {
            "id": "hire",
            "q": "Are you open to work?",
            "a": [
                "I'm open to all arrangements, whether that's remote, on-site or relocating.",
                {"link": "Feel free to reach out here", "to": "contact"},
            ],
        },
    ],
    "final": "View my projects",
}

CONTACT = {
    "heading": "INTERESTED IN MY RESUME?",
    "lines": [
        "Reach out below (or via any convenient platform of your choice).",
        "If I haven't already, I'll send you a version of my resume tailored specifically for the occasion.",
    ],
}

# Order here = order on the site. The first project is the featured one on the home page.
# "hidden": True leaves a project off the whole site (its text stays here for later).
# "hero": {"img", "alt"} = the main picture when there is no trailer; also the cover in lists.
#   Add "clip" and "clip_alt" to play a muted loop on the project page instead ("img" stays the cover).
# "cover_clip" = short muted clip (under 5 s) that plays over the cover once in view, and again on hover or
#   keyboard focus (Home and Projects).
PROJECTS = [
    {
        "slug": "anonymized",
        "cover_clip": "img/anonymized/cover.mp4",
        "title": "Anonymized",
        "subtitle": "Global Game Jam → Steam release",
        "year": "2026",
        "kind": "Team Project",
        "roles": "Gameplay Designer | Level Designer | UX/UI Designer",
        "tags": ["Gameplay Design", "Level Design", "UX/UI Design"],
        "blurb": "A grid-based movement puzzle game that grew from an award-winning game jam entry "
                 "into a full commercial release.",
        "plays": "Play as a digital rat and hack your way into the retro-futuristic grid-based movement "
                 "puzzle world of Anonymized, where you shift hues and dive layers deep in search of the "
                 "one true Source Cheese.",
        "tagline": "Movement-based color-shifting puzzle game.",
        "genre": "Color-shift puzzle",
        # Short HUD badges on the home featured block (kept to a couple of words each).
        # \u00a0 = no line break there, so on phones it wraps before "Game Dev Hub".
        "badges": [("award", "1st place / GGJ\u00a02026 Game\u00a0Dev\u00a0Hub"), ("status", "Out now")],
        "awards": [
            "1st Place: Game Dev Hub Bangkok (Global Game Jam 2026)",
            "Finalist: Rising Star Award, Bangkok International Digital Content Festival (BIDC) 2026",
            "Finalist: Rising Tide 4 (Blue Ocean Games), Platformer, Puzzles & Arcade category",
        ],
        "stats": [
            ("Team size", "5 (4 at the jam)"),
            ("Engine", "Unity"),
            ("Timeframe", "Jan–Oct 2026"),
            ("Status", "Released Oct 2026, actively updated"),
        ],
        "links": [
            ("View on Steam", "https://store.steampowered.com/app/4548240/Anonymized/"),
            ("Jam version on itch.io", "https://arkudada.itch.io/anonymized"),
        ],
        "hero_ph": "Anonymized key art or gameplay screenshot",
        "trailer": {"youtube": "hMYXuowf1Y8", "poster": "img/anonymized/trailer-poster.webp",
                    "label": "Official trailer"},
        "overview": [
            "Anonymized is a puzzle game following the 2026 Global Game Jam's theme, \"Mask\".",
            "You play as a digital rat, hacking your way into an unknown system in search for the "
            "hidden 'cheese'. To progress, you must 'mask' yourself in various hues to bypass the "
            "firewall nodes.",
            "This game also has multiple accessibility features such as color-blindness support and "
            "being playable on almost every input device including, DDR pad.",
        ],
        "history_title": "My Work",
        "history": [
            "Designed every mechanic and the core loop as the team's only game designer, pitching and "
            "iterating with the team",
            "Designed 120+ levels across 10 worlds for the full release",
            "Designed all of the game's UI and feedback",
            "Designed undo, restart and a screen that tells stuck players to use them",
            "Pushed for accessibility features, including color-blind support",
            "Built and playtested every level in Unity",
        ],
        "sections": [],
        "gallery_ph": ["Level layout / puzzle screenshot", "UI or accessibility options screenshot"],
    },
    {
        "slug": "peritoneum",
        "cover_clip": "img/peritoneum/cover.mp4",
        "title": "Peritoneum",
        "subtitle": "IndieCritical Summer Jam",
        "year": "2025",
        "kind": "Team Project",
        "roles": "Gameplay Designer | Level Designer | Creative Lead",
        "tags": ["Gameplay Design", "Level Design"],
        "genre": "Zero-G platformer",
        "blurb": "A zero-G platformer where firing your shotgun is how you move, until you're thrown into "
                 "open space to fight a boss.",
        "stats": [
            ("Team size", "6"),
            ("Engine", "Unity"),
            ("Timeframe", "10 days"),
            ("Status", "Completed"),
        ],
        "links": [("Play on itch.io", "https://arkudada.itch.io/peritoneum")],
        "hero_ph": "Peritoneum gameplay screenshot",
        "hero": {"img": "img/peritoneum/crash-site.webp",
                 "alt": "The player floats above a crashed ship in ruins made of carved stone blocks, firing a shotgun to the left"},
        "overview": [
            "Peritoneum is an experimental platformer created under the jam's theme, \"Not What It "
            "Seems.\" It subverts the traditional platformer tropes by introducing unexpected mechanics.",
            "Rather than aiming for a convention and polished game, my jam team (formed mostly from "
            "strangers) focused on experimentation and fun. As such, the game's design reflects this "
            "philosophy; the core mechanic uses a gun's blast to propel the character towards a direction.",
            "Designing around that logic, action elements are blended in to create a more satisfying and "
            "complete experience of using a firearm. A controllable directional propulsion pack was also "
            "added to give players greater movement feel and control.",
        ],
        "history_title": "My Work",
        "history": [
            "Directed the game as creative lead, coordinating programmers and artists",
            "Designed the core mechanics, including player abilities and enemy attacks",
            "Designed 5 platforming levels, plus the tutorial and the boss arena",
            "Designed the boss fight and its state machine, working with the programmer to build it",
            "Wrote the design document, from core mechanics to boss states",
        ],
        "sections": [],
        "gallery_ph": ["Level screenshot", "Boss fight screenshot"],
    },
    {
        "slug": "world-x-recipe",
        "cover_clip": "img/world-x-recipe/cover.mp4",
        "title": "World X Recipe",
        "subtitle": "Global Game Jam",
        "year": "2025",
        "kind": "Team Project",
        "roles": "Gameplay Designer | UX/UI Designer",
        "tags": ["Gameplay Design", "UX/UI Design"],
        "genre": "Claw-machine arcade",
        "blurb": "A claw-machine arcade game where you abduct ingredients with a UFO to fill recipes, "
                 "while the farm below keeps growing, eating and multiplying.",
        "stats": [
            ("Team size", "12"),
            ("Engine", "Unity"),
            ("Timeframe", "47 hours"),
            ("Status", "Completed"),
        ],
        "links": [("Play on itch.io", "https://arkudada.itch.io/wxr")],
        "hero_ph": "World X Recipe title screen or gameplay",
        # the team's own gameplay video, also embedded on the itch.io page
        "trailer": {"youtube": "cUXgv_ON6Fk", "poster": "img/world-x-recipe/title.webp", "label": "Gameplay video"},
        "overview": [
            "World X Recipe is an arcade-inspired game based on Global Game Jam's 2025 theme, \"Bubbles\".",
            "The concept formed quickly after the team, fusing the idea of 'bubbles' and 'abduction'. "
            "Soon came the UFO theme, which was fused with the creative vision of it being an arcade "
            "game. The result is a meta-like claw machine experience, made in the given 47 hours for "
            "the jam.",
        ],
        "history_title": "My Work",
        "history": [
            "Designed the ingredient system that turned the game into resource management",
            "Designed the disaster meter that gives each round its peak",
            "Designed the core mechanics with 2 other designers",
            "Designed the recipe panels and meters, prototyped in Figma",
            "Kept programmers and artists aligned on the design",
        ],
        "sections": [
            ("Why Claw Machine?", [
                "With only 2 days to develop the game, scope was the primary constraint. I aimed to "
                "create something mechanically simple and immediately readable yet engaging and "
                "replayable. Arcade games became the reference point due to their short loops and clear "
                "objectives, which has stood the test of time.",
                "To integrate the jam's theme of \"Bubbles\" into gameplay, I looked at how real bubbles "
                "behave. Their buoyancy and upward motion can be translated into the game loop of claw "
                "machines; grab and lift.",
            ], "Figma UI prototype or claw gameplay"),
        ],
        "gallery_ph": [],
    },
    {
        "slug": "biotech-lab",
        "title": "Biotech Lab",
        "subtitle": "Environmental Storytelling Project",
        "year": "2024",
        "kind": "Solo Project",
        "roles": "Level Designer",
        "tags": ["Level Design"],
        "genre": "Narrative level",
        "blurb": "A level that tells its story without words: a quiet neighborhood under a fake sky, and the "
                 "experiment hidden behind it.",
        "stats": [
            ("Team size", "Solo"),
            ("Engine", "Unreal Editor for Fortnite (UEFN)"),
            ("Timeframe", "3 weeks"),
            ("Status", "Completed"),
        ],
        "links": [],
        "hero_ph": "Biotech Lab environment shot",
        "hero": {"img": "img/biotech-lab/clearing.webp",
                 "alt": "A decorated white Christmas tree glows in a clearing, framed by dark jungle plants"},
        "overview": [
            "This project marked my first attempt at environmental storytelling, and initially, I "
            "struggled with conveying the narrative without relying on words.",
            "However, through the process of crafting this experimental level, I learned how to guide "
            "players toward points of interest and use scene composition to subtly reveal details about "
            "the game world.",
        ],
        "history_title": "My Work",
        "history": [
            "Created the story and planned how each space reveals it",
            "Drafted the blueprint and blocked out the level",
            "Set-dressed and lit every space",
            "Implemented sound effects and BGM",
        ],
        "sections": [
            ("Scene Composition", [
                "Thanks to my hobby in photography, I had prior knowledge of scene composition. That made "
                "the task of designing various points of interest throughout the level an enjoyable task, "
                "which got me engaged in the workflow and subsequently increased my productivity.",
                "Once I have established the main narrative, everything began to fall into place despite "
                "the initial delay. This allowed me to complete the project in its final remaining days, "
                "even though I had spent too much time on the ideation process.",
            ], "Point-of-interest / composition screenshot"),
        ],
        "gallery_ph": ["Level blueprint or block-out", "Final set-dressed shot"],
    },
    {
        "slug": "frost-fortress",
        "hidden": True,      # launch set, 2026-12-26: 2 of its 3 tabs still need facts from Nat
        "title": "Frost Fortress",
        "subtitle": "Multiplayer Level Design",
        "year": "2024",
        "kind": "Solo Project",
        "roles": "Level Designer",
        "tags": ["Level Design"],
        "genre": "Third-person shooter arena",
        "blurb": "Concept level designed for a multiplayer third-person shooter experience. Practice on "
                 "map-based combat balance using layout, sightlines, and map objectives.",
        "stats": [
            ("Team size", "Solo"),
            ("Engine", "Unreal Editor for Fortnite (UEFN)"),
            ("Timeframe", "3 weeks"),
            ("Status", "Completed"),
        ],
        "links": [],
        "hero_ph": "Frost Fortress overview shot",
        "overview": [
            "As part of the effort to expand my level design skill set, this project is my attempt at "
            "multiplayer level design, using Fortnite's established combat system within the UEFN level "
            "editor.",
            "With the varied workflow of frequent testing and the rapid development of a small-scale "
            "level, I have developed a newfound enjoyment for level design.",
        ],
        "history_title": "My Work",
        "history": [
            "Drafted the level blueprint",
            "Rapidly developed level block-outs",
            "Tested multiplayer-compatibility",
            "Frequently tested the balance and level flow",
            "Checked and adjusted various sightlines",
            "Decorated and set-dressed the level",
        ],
        "sections": [
            ("Rapid Development", [
                "Since a multiplayer map is not linear like a traditional single player map, more of its "
                "development is dedicated to perfecting a single large play area.",
                "This calls for multiple play-testing for many aspects of the level to ensure its balance, "
                "flow and most importantly, replayability.",
                "This project gave me first-hand experience with the process of rapid development. From "
                "finishing the whole map within a few days to testing it every time the level has been "
                "changed.",
            ], "Top-down map layout with sightlines"),
        ],
        "gallery_ph": ["Block-out vs. final comparison", "In-match screenshot"],
    },
    {
        "slug": "unpuzzled-business",
        "cover_clip": "img/unpuzzled-business/cover.mp4",
        "title": "Unpuzzled Business",
        "subtitle": "Escape Room Puzzle Game",
        "year": "2024",
        "kind": "Team Project",
        "roles": "Gameplay Designer | Level Designer",
        "tags": ["Gameplay Design", "Level Design"],
        "genre": "Escape room puzzle",
        "blurb": "A supernatural escape room where light and level flow guide players from one puzzle to "
                 "the next.",
        "stats": [
            ("Team size", "9"),
            ("Engine", "Unreal Engine 5.2"),
            ("Timeframe", "4 months"),
            ("Status", "Completed"),
        ],
        "links": [],
        "hero_ph": "Unpuzzled Business room screenshot",
        "hero": {"img": "img/unpuzzled-business/ghost-sight.webp",
                 "alt": "A dark, gray kitchen where a locked chest is outlined in teal and a jar sits inside a red dome, with a subtitle from the Game Master",
                 "clip": "img/unpuzzled-business/demo.mp4",
                 "clip_alt": "Gameplay clip without sound: Ghost Sight turns the kitchen gray and outlines objects in teal, a ghostly orb "
                             "finds the living room key, and the player lights up the dark living room"},
        "overview": [
            "Unpuzzled Business is a supernatural-themed escape room puzzle game developed by a team of nine.",
            "I served as both gameplay and level designer, while also leading the project as creative director.",
            "My primary challenge was transforming a vague concept left to the team by a former member "
            "into a cohesive, playable experience.",
        ],
        "history_title": "My Work",
        "history": [
            "Led the project as creative director, turning a vague inherited concept into a playable game",
            "Mapped every puzzle step in a flowchart for the whole team",
            "Designed and implemented the core puzzle mechanics",
            "Ran user tests to refine player guidance",
            "Built the lighting and environmental story",
        ],
        "sections": [
            ("Puzzle Flowchart", [
                "The first task I completed for the team was creating the puzzle flowchart, which outlined "
                "each puzzle step alongside detailing its theme, mechanics, related items, and event triggers.",
                "This flowchart significantly improved the team's workflow, enabling all roles to work in "
                "parallel and eliminating many of the bottlenecks that had previously slowed development.",
            ], "Puzzle flowchart"),
            ("Player Guidance", [
                "After the completion of the first playable prototype, a recurring issue emerged around the "
                "clarity of the puzzles and mechanics.",
                "I have identified that this is largely due to the game's immersive and diegetic design "
                "hindering the communication of various game mechanics.",
                "To address this, I conducted user research and playtesting focused on player guidance. "
                "Based on the feedback and analysis, I improved the level's readability by adjusting "
                "lighting, incorporating leading lines, and simplifying certain puzzle elements to enhance "
                "clarity without compromising immersion.",
            ], "Before / after guidance comparison"),
            ("Lighting Problems", [
                "With all the lighting improvements and changes comes more issues. One such issue concerns "
                "the game's performance due to the heavy use of volumetric and moveable lighting, in order "
                "to improve player guidance.",
                "After discussing the issue with programmers, I have created a lighting guideline that "
                "details the limitations of light placement in each room. I also have a hand in editing and "
                "optimizing the lighting in-engine, utilizing my knowledge on lighting in Unreal Engine.",
            ], "Lighting guideline page or lit room"),
        ],
        "gallery_ph": [],
    },
]


# ---------------------------------------------------------------------------------------------
# Design log (project pages): Overview tab + one tab per highlight + Retrospective tab.
# Each highlight: (tab title, image label, problem, decision, result).
#   - Text in [brackets] is a placeholder saying what goes there; fill it in when the project is
#     rewritten with Nat. Unbracketed lines are stand-ins condensed from the old Wix text (the full
#     old text is still in each project's "overview" / "sections" above, no longer shown).
#   - Optional "retrospective": 1-2 lines on what I learned / what I'd do next.
# Anonymized is where the earlier ideas come together, all done better: Peritoneum's diegetic
# tutorial, World X Recipe's diegetic UI, Unpuzzled Business's puzzle flow and player guidance.
# The pages don't show "evolved from / refined in" link chips; the text itself can mention it.
DESIGN_LOG = {
    "anonymized": {
        # Puzzle design first: at conventions the most common question was "how did you design the puzzles?"
        "highlights": [
            ("PUZZLE DESIGN", "Teaching levels vs a mastery level",
             ["The jam version had 12 levels on 3 mechanics, with steep difficulty jumps",
              "At 120+ levels, difficulty had to rise without levels just getting longer"],
             ["Difficulty comes from mechanics reacting to each other, not from length",
              "Teaching levels cover one idea before mastery levels combine them, to smooth the jumps",
              "Filler moves were cut: challenging, not tedious"],
             ["At conventions, most players kept solving; without a queue, sessions often ran 30–40 minutes",
              "\"How did you design the puzzles?\" was the question I heard most"],
             "Harder levels, not longer ones",
             {"switch": ("MECHANIC 1", "MECHANIC 2", "MASTERY"),
              "media": [("puzzle-mech1.webp", "Teaching level built around shift tiles: a loop of round tiles in 4 colors",
                         [(42.2, 38.9, "Shift tiles force a color change; each works once")]),
                        ("puzzle-mech2.webp", "Teaching level built around color morph: a blue firewall on one side, red and yellow firewalls before the goal on the other",
                         [(81.5, 47.75, 18, 24.5, "Color morph: a listed combo of valid moves changes the player's color")]),
                        ("puzzle-mastery.mp4", "A mastery level being solved, using shift tiles, color morph and firewalls together")], "open": 0}),
            ("TUTORIAL", "Jam opening level vs release opening levels",
             ["The jam version dropped players in with no introduction",
              "Unlike pushing boxes in Sokoban, the rules were new to most players"],
             ["No hand-holding: level layouts teach the rules",
              "Each obstacle appears before its solution, so players see why they need it",
              "Every new mechanic gets a simple practice level; combinations come later"],
             ["Most players grasped the core rule on level 2",
              "The jam version's opening difficulty now comes at step 4, once players have practiced the combo"],
             "A tutorial that shows instead of tells",
             {"switch": ("JAM", "RELEASE"),
              "media": [("tutorial-jam.webp", "Jam opening level: a corridor with a red firewall before the goal, next to a fixed color formula sheet",
                         [(83.5, 45, 25, 76, "Every combo and color formula shown from level 1, nothing introduced")]),
                        # RELEASE: a progressive tutorial; the numbered steps under the picture switch it
                        {"steps": [
                            ("tutorial-step1.webp", "Release tutorial, step 1: a red firewall sits in the direct path on a small, open board",
                             "A firewall appears before players can pass one", (47.4, 55.6)),
                            ("tutorial-step2.webp", "Release tutorial, step 2: the same firewall, now with a red shift tile on the board",
                             "A red shift tile is the only way through", (62.9, 47.0)),
                            ("tutorial-step3.webp", "Release tutorial, step 3: the red morph tutorial; holograms mark the 2 moves recorded so far and the console shows 1 move left",
                             "Power-up: players encode the red combo themselves; holograms and the console track each recorded move",
                             [(46.75, 44.5, 18.5, 16), (81.25, 40.5, 17.5, 10)]),
                            ("tutorial-step4.webp", "Release tutorial, step 4: an empty board with a red firewall before the goal and the red combo listed on the console",
                             "An open board to try the new combo", (81.25, 40.5, 17.5, 10)),
                        ]}]}),
            ("DIEGETIC UI", "Jam console vs release console",
             ["The jam version's main player aid was a fixed formula sheet that never reacted to the player",
              "Invalid moves gave no reason, so a mistake taught nothing"],
             ["Reworked the in-world console to react to the player",
              "Holograms preview where the player's color will change",
              "Invalid moves show the color the player would have turned"],
             ["Playtesters learned the mechanics without outside help"],
             "Turning a hard-to-read console into a live guide",
             {"switch": ("JAM", "RELEASE"),
              "media": [("ui-jam.webp", "Jam console: a fixed list of combos and a formula sheet for mixing colors",
                         [(59.75, 92.75, 6.9, 12.5, "A state display that shows only the current mix, nothing else"),
                          ([(23.75, 62.5, 8.9, 31), (19.9, 87.75, 11.4, 19.5), (34.6, 92.25, 18, 6.5)], "Wires connect the d-pad to the combo display and the board")]),
                        ("ui-release.webp", "Release console showing the colors being mixed, with holograms marking where the player's color would change",
                         [(81, 47.5, 17, 26, "The console's main panel reacts to the player's moves"),
                          (52.25, 36.75, 22.5, 13.5, "Hologram previews along the paths ahead"),
                          (92.4, 35.25, 5.2, 19.5, "State indicators show the current color and the mix in progress"),
                          ([(87.75, 80, 18.5, 20), (29.8, 87.5, 6, 11.5), (25.5, 13.4, 7, 13)], "On-screen keys, undo and restart match the real controls, and all are clickable")])]}),
        ],
        "retro_fig": {"media": [("retro-late.webp", "A World 4 level with firewalls in 4 colors and several other mechanics on one board")]},
        "retrospective": "My first commercial release showed me how wide real players' skill range is. I "
                         "now design for the player from the start: challenging for experts, easy to "
                         "pick up for beginners.",
    },
    "peritoneum": {
        "highlights": [
            ("DIEGETIC TUTORIAL", "Tutorial area screenshot",
             ["The shotgun is both weapon and engine: every shot pushes the player",
              "The thruster pack (WASD) only nudges, so players must learn to steer and shoot at once"],
             ["The crash site doubles as a practice range: walls and pillars to steer around, nothing that hurts",
              "It relies on what players already know: click the mouse, try WASD or arrow keys",
              "The only thing left to learn is combining the two"],
             ["In our few playtest rounds, no one got stuck"],
             "A crash site that doubles as a practice range",
             {"media": [("crash-site.webp", "The crash site: the player floats above a crashed ship, aiming the shotgun at a stone wall on the left",
                         [(49.4, 51.0, 12, 14, "Shooting left pushes the player right")])]}),
            ("BOSS FIGHT", "Boss fight clip",
             ["The jam theme, \"It's Not What It Seems\", called for a twist players wouldn't expect",
              "Turning platforming into action usually means new controls to learn, right at the climax"],
             ["The levels were inside the boss all along: it spits the player out into open space",
              "With no platforms, the same moves become dodging and attacking",
              "No health bar, as in Titan Souls: break both eyes to win, 1–2 perfect shotgun hits each"],
             ["Players handled the boss with moves they already knew, so the new genre needed no tutorial",
              "Players noticed the twist, and one jam player called the boss fight a highlight"],
             "Same controls, new genre",
             # both diagrams are drawn by _build/diagrams.py, simplified from the original FigJam boards
             {"media": [("boss-attacks.webp", "The boss's 3 attacks: Jab, with a 1 second warning; Bite, with 2 seconds; and Devour, with 4. "
                         "After Bite and Devour its eyes open, and shooting them keeps them open longer")]}),
            ("LEVEL PROGRESSION", "Level screenshot",
             ["Players start out unsteady in zero-G, but the boss fight demands speed and control",
              "A short jam game has only a few levels to get them there"],
             ["Safe ruins first, then deadly acid: each is taught in one level and tested in the next",
              "In the acid levels, opening a gate also raises the acid, so progress adds pressure",
              "The last level is an escape from rising acid, building up the pace before the boss"],
             ["Jam players praised the level design and the smooth difficulty curve"],
             "Teach it, test it, then speed it up",
             {"media": [("room-flow.webp", "Level flow: the crash site (start), 2 ruins levels and 2 acid levels that each teach then test, "
                         "the rising acid build-up, and the boss arena as the climax")]}),
        ],
        "retrospective": "My first vision was a roguelike with build-crafting, but we only had 10 days of "
                         "evenings. I learned to pick one strong mechanic and build everything around it, even the boss.",
    },
    "world-x-recipe": {
        "highlights": [
            ("CORE LOOP", "Meteors falling on the farm",
             ["47 hours only left room for one simple loop, and it got repetitive: no round built to a peak"],
             ["A claw machine: players already know how to move and grab, so 2 controls are enough",
              "A disaster meter fills on its own, so pressure rises without adding a control",
              "A full meter drops meteors, so players must dodge while they collect, breaking the routine"],
             ["Pressure builds, spikes and resets, so the same 2 controls play differently through a round",
              "Voted the most liked game at our jam site's showcase"],
             "A simple loop that still builds to a peak",
             {"media": [("meter.webp", "Gameplay: a UFO over a farm board while meteors fall; the disaster meter on the right is red and nearly full",
                         [(93.6, 47, 8.5, 45, "The disaster meter turns from green to red as it fills"),
                          (68.8, 61.5, 7, 9.5, "Shadows warn players where each meteor will land")])]}),
            ("LIVING BOARD", "Old spawning rules vs the final board",
             ["Ingredients first spawned on top of each other, and the stacks kept causing physics problems",
              "Fixing them ate up a lot of our 47 hours"],
             ["Dropped the stacks and gave each ingredient its own behavior, so the board keeps changing by itself",
              "Wheat spreads, cows eat it, chickens multiply and boxes get in the way",
              "Kept one physics bug for the surprise: ingredients can get launched as they land"],
             ["Every grab is a trade-off: clear the cows and wheat takes over; leave them and no wheat survives",
              "With no stacks left to fix, the team could finish the game"],
             "Every grab changes what grows next",
             {"switch": ("PLAN", "FINAL"), "thumb": "whiteboard.webp",
              "media": [("whiteboard.webp", "The team's planning whiteboard: asset list, game screen sketch, spawning diagrams and ingredient types"),
                        ("board.webp", "Gameplay: boxes, wheat, cows and chickens spread over the farm board under the UFO",
                         [(30.6, 50.5, 5, 9, "Wheat: left alone, it takes over the board"),
                          (49.6, 65.5, 8, 11.5, "Cows: left alone, they eat all the wheat"),
                          (28.7, 64, 6, 12, "Boxes: left alone, they clutter the board and block space"),
                          (65.4, 49.3, 5, 8, "Chickens: left alone, they lay eggs that become more chickens")])]}),
            ("DIEGETIC UI", "In-game arcade cabinet with panels, meter and hands",
             ["Players must check a recipe, timer, score and disaster meter without losing track of "
              "a chaotic board"],
             ["Readouts sit on the arcade cabinet our artists built, around the board instead of over it",
              "Each ingredient has its own color and icon, so the recipe reads at a glance",
              "On-screen hands mirror the WASD input: clear feedback away from the chaos, and players feel "
              "like they're at the controls"],
             ["Showcase players followed the recipe panels with only a how-to-play screen to guide them",
              "The disaster meter was unclear at first, but made sense once the meteors fell"],
             "Every readout is part of the machine",
             {"switch": ("HOW TO PLAY", "IN GAME"), "thumb": "how-to-play.webp",
              "media": [("how-to-play.webp", "How-to-play screen: the objective, how to abduct and retrieve food, avoiding meteors, the 5 foods and the controls",
                         [(25.6, 38.5, 24, 30, "The goal previews the recipe panels")]),
                        ("meter.webp", "The arcade cabinet around the board: 4 recipe panels, a timer, a score, the disaster meter and 2 hands on the controls",
                         [(50.2, 83.5, 57, 17, "Recipe panels: a green frame marks each collected ingredient"),
                          (93.6, 47, 8.5, 45, "Disaster meter, built into the cabinet"),
                          (9, 78, 17, 28, "The hand moves the joystick with the player's input")])]}),
        ],
        "retrospective": "We lost a lot of time trying to fix a system that had hit a wall. I learned to "
                         "pivot sooner, and to let other designers challenge my ideas.",
    },
    "biotech-lab": {
        "highlights": [
            # Nat's own framing (2026-12-26): twist after twist, conveyed by the space itself; techniques from Destiny 2
            ("VISUAL STORYTELLING", "Lab interior with the miniature enclosure",
             ["The story is twist after twist, and each one had to come across without words",
              "Players start out knowing nothing, and have to learn what this whole place is as they go"],
             ["Built the level as an investigation: each space tells its own part, and the player's path strings them together",
              "Each discovery changes the last: the neighborhood is an enclosure, the enclosure is an experiment, "
              "and the experiment has failed",
              "Framed each clue as a point of interest, using composition from my photography hobby"],
             ["Walking the route is what tells the story, from a sky that turns out to be fake to the glowing tree "
              "behind it all"],
             "Twist after twist, without words",
             {"media": [("lab.webp", "The lab seen from the overhang: control consoles on the left and a bright glass room with potted plants on the right",
                         [(64.7, 75.8, 34.6, 33.6, "A miniature of the enclosure: plants under screens bright enough to act as a sun")])]}),
            ("LEVEL FLOW", "Level blueprint or route map",
             ["A plain walk between twists gets boring, and the tension drops",
              "At the turning point, players should run without being told to"],
             ["A zombie chase forces the run: players react before they think, so the walk becomes an escape",
              "The chase ends in a portal home, where a keycard now opens a locked door",
              "Tight spaces build up to the big reveals: an airlock before the lab, a tunnel before the clearing"],
             ["The pace shifts from exploring to escaping to searching, so the walks build tension instead of losing it"],
             "Turning a plain walk into an escape",
             # drawn by _build/diagrams.py from Nat's walkthrough
             {"media": [("route.webp", "Route: house, behind the walls, airlock, lab, corridor, overgrown enclosure, a chase through a portal, "
                         "back to the house for the keycard, control room, tunnel, and the clearing as the final reveal. "
                         "Tight spaces come right before each reveal")]}),
            ("PLAYER GUIDANCE", "The tree in the clearing",
             ["A twist only works if players notice it, and nothing tells them where to look"],
             ["Learned from Destiny 2: light, leading lines and layout can funnel players toward a point of interest",
              "The main road leads out of the neighborhood, and pipes lead to the lab's exit",
              "The last tunnel closes in with plants, so the glowing tree ahead draws the eye"],
             ["The space does the pointing, so players reach each twist in order and still feel like they found it"],
             "Funneling players toward each twist",
             {"media": [("clearing.webp", "The final clearing: dark plants close in on both sides around a glowing white Christmas tree",
                         [(47.6, 52.5, 18, 52, "Dark plants frame the light, so the eye goes straight to the tree")])]}),
        ],
        "retrospective": "I polished the lighting and decoration too early, which left the core spaces rushed at "
                         "the end of the 3 weeks. I learned to finish the spaces that carry the story first, "
                         "then polish.",
    },
    "frost-fortress": {
        "highlights": [
            ("RAPID ITERATION", "Block-out vs. final comparison",
             ["A multiplayer map isn't linear: a single large play area has to stay balanced and replayable"],
             ["Blocked out fast", "Playtested after every change"],
             ["Finished the whole map within a few days"]),
            ("SIGHTLINES", "Top-down map layout with sightlines",
             ["[ which sightlines were too long or one-sided ]"],
             ["[ how cover and layout were adjusted ]"],
             ["[ effect on fights ]"]),
            ("BALANCE AND FLOW", "In-match screenshot",
             ["[ where players clustered or avoided ]"],
             ["[ changes to routes, spawns or objectives ]"],
             ["[ how matches played afterwards ]"]),
        ],
    },
    "unpuzzled-business": {
        "highlights": [
            ("PUZZLE FLOW", "Puzzle flowchart",
             ["The team inherited a vague concept from a former member",
              "With no shared plan, roles kept waiting on each other"],
             ["Mapped every puzzle step into one flowchart: theme, mechanics, items and event triggers",
              "Each step points to the next, so the chart doubles as the player's path"],
             ["All roles could work in parallel, which cleared many of the bottlenecks"],
             "One flowchart for the whole team",
             # FOYER is drawn by _build/diagrams.py, simplified from the original board
             {"switch": ("FULL BOARD", "FOYER"),
              "media": [("board-full.webp", "The original flowchart: 3 boards for the foyer, living room and kitchen, each a long chain of connected "
                         "steps with its theme, items and special mechanics listed beside it",
                         [(8.2, 16.5, 14, 15, "Theme, items and mechanics, listed beside each area"),
                          (18.9, 6.1, 7.6, 6.6, "Purple marks event triggers, green marks on-screen text")]),
                        ("foyer-flow.webp", "Puzzle flow of the foyer, the tutorial area: a paper note teaches interacting, the amulet teaches "
                         "crouching, Ghost Sight reveals the clue, the vase hides the key, and the key opens the door to the living room")]}),
            ("PLAYER GUIDANCE", "Puzzle room lit to guide the player",
             ["Our first playable showed that players couldn't read the puzzles",
              "The diegetic design kept them immersed, but hid how the mechanics worked"],
             ["Ran playtests focused on guidance to find where players got lost",
              "Used lighting and leading lines instead of instructions, so the guidance stays in the world",
              "Simplified the puzzle elements that stayed unclear"],
             ["Puzzles became easier to read without breaking immersion"],
             "Guiding players without breaking immersion",
             {"switch": ("TEST MAP", "PUZZLE ROOM"),
              "media": [("ghost-sight-test.mp4", "Clip of a test map: Ghost Sight turns the world gray, lights up 2 rockets, a wire and a box in teal, "
                         "and trails of light lead toward them",
                         [([(30.8, 46), (48.4, 45)], "Ghost Sight lights up what the ghost can possess, and trails of light lead there")]),
                        ("guidance.webp", "A puzzle in development: 3 desk lamps in front of a lit shelf, a red line running from the shelf to a "
                         "screen, and a key on the screen")]}),
            ("LIGHTING BUDGET", "Lit room with the GPU profiler open",
             ["The volumetric and movable lights that guided players started to hurt performance",
              "Removing them would bring the guidance problem back"],
             ["Worked with the programmers to find the limits",
              "Wrote a lighting guideline that sets those limits for each room",
              "Helped optimize the lights in Unreal"],
             ["Each room had a clear limit, so lights were placed where they guide the player most"],
             "Keeping the guidance, cutting the cost",
             {"media": [("gpu-profile.webp", "The living room with Unreal's GPU profiler open, listing the render cost of each effect",
                         [(24, 37, 42, 30, "Unreal's GPU profiler: volumetric fog and shadows cost the most")])]}),
        ],
    },
}

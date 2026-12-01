"""Edit this file to change what the profile cards say, then run:  python scripts/build.py
(The daily GitHub Action also runs it, so live numbers stay fresh.)"""

NAME = "MUHAMMED MASSAB"
GREETING_NAME = "Muhammed Massab"
ROLES = ["Full Stack Web Developer", "Flutter Developer", "AI Automation Builder"]
PITCH = "I build AI-integrated web & mobile apps that look sharp and ship fast."
LOCATION = "Pakistan"
COMPANY = "MASS DEV SOLUTION"
WEBSITE = "massdevsolution.com"
EMAIL = "mohammedmassab75@gmail.com"
LINKEDIN_LABEL = "Muhammed Massab"          # text shown on the LinkedIn card

# Left card of about-life.svg
CAPABILITIES = [
    ("react", "Full-stack web apps", "React · Node.js · MongoDB · REST APIs"),
    ("flutter", "Flutter mobile apps", "Android + iOS from one Dart codebase"),
    ("ai", "AI automation", "AI-integrated products and smart workflows"),
]

# Right card of about-life.svg - change captions to your real hobbies
HOBBIES = [
    ("anime", "Anime marathons", "Watching, rewatching, arguing about the best arc"),
    ("game", "Gaming sessions", "Ranked matches when the code compiles"),
    ("chai", "Chai + late-night code", "Best ideas show up after midnight"),
    ("learn", "Learning AI daily", "New model, new tool, new side project"),
]
RINGS = [("Code", 0.86, "#22d3ee"), ("Learn", 0.72, "#a78bfa"), ("Ship", 0.64, "#ec4899")]

# stack.svg - icons are Simple Icons slugs
ORBITS = [  # (rx, ry, tilt, seconds per lap, icons)
    (118, 64, -18, 16, ["html5", "dart", "git"]),
    (168, 90, 14, 24, ["nodedotjs", "mongodb", "mysql", "firebase"]),
    (206, 124, -6, 34, ["react", "flutter", "android", "dotnet", "github"]),
]
MOONS = {"react": ["tailwindcss", "javascript"]}
CHIP_GROUPS = [
    ("Frontend", ["React.js", "JavaScript", "HTML / CSS", "Tailwind CSS"]),
    ("Mobile", ["Flutter", "Dart", "Android", "Responsive UI"]),
    ("Backend & Data", ["Node.js", "C# / .NET", "REST APIs", "MongoDB", "MySQL", "Firebase"]),
    ("AI & Automation", ["AI integrations", "Automation workflows", "AI-assisted dev", "Git & GitHub"]),
]

# id-dashboard.svg "now" panel
NOW = [
    ("Building", "AI-integrated products"),
    ("Learning", "Advanced full-stack + AI automation"),
    ("Stack", "React · Flutter · Node · Firebase"),
    ("Loop", "Ship · Learn · Improve · Repeat"),
]

# Fallback numbers until the first GitHub Action sync writes assets/data.json
FALLBACK = {"user": "", "public_repos": None, "stars": 2, "followers": None,
            "contributions": 24, "top_repos": []}

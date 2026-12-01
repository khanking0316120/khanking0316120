"""Pull live numbers from the GitHub API into assets/data.json (run by the daily workflow)."""
import datetime, json, os, urllib.request

API = "https://api.github.com"


def _get(url, token, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-builder"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def refresh(path):
    user = os.environ.get("PROFILE_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER")
    token = os.environ.get("GITHUB_TOKEN", "")
    if not user:
        print("No PROFILE_USER / GITHUB_REPOSITORY_OWNER set - skipping live refresh")
        return
    u = _get(f"{API}/users/{user}", token)
    repos, page = [], 1
    while True:
        batch = _get(f"{API}/users/{user}/repos?per_page=100&type=owner&page={page}", token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork")]
    top = sorted(own, key=lambda r: (r["stargazers_count"], r["pushed_at"] or ""), reverse=True)[:6]
    data = {
        "user": user,
        "public_repos": u.get("public_repos", len(own)),
        "followers": u.get("followers", 0),
        "stars": sum(r["stargazers_count"] for r in own),
        "top_repos": [{"name": r["name"], "stars": r["stargazers_count"]} for r in top],
        "updated": datetime.date.today().isoformat(),
    }
    if token:
        try:
            q = {"query": 'query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions}}}}',
                 "variables": {"l": user}}
            g = _get(f"{API}/graphql", token, q)
            data["contributions"] = g["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        except Exception as e:  # keep going without it
            print("contributions query failed:", e)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print("data.json updated for", user)

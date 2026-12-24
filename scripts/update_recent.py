"""Rewrite the "Recently shipped" block in README.md with the 3 newest public repos."""
import json, os, re, urllib.request

USER = "Sudarsh3301"
SKIP = {USER, 'dust-gpt2-probe'}
req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?type=owner&sort=created&direction=desc&per_page=30",
    headers={"Accept": "application/vnd.github+json",
             **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})},
)
repos = [r for r in json.load(urllib.request.urlopen(req))
         if not r["fork"] and not r["private"] and r["description"] and r["name"] not in SKIP][:3]
lines = "\n".join(f"- {r['created_at'][:10]}: [{r['name']}]({r['html_url']}), {r['description'].rstrip('.')}." for r in repos)
readme = open("README.md", encoding="utf-8").read()
new = re.sub(r"(<!-- recent starts -->\n).*?(<!-- recent ends -->)", lambda m: m.group(1) + lines + "\n" + m.group(2), readme, flags=re.S)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("updated")

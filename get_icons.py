"""Download the site's icons into ./icons so the page hosts them itself.

Run once from the repo folder:   python get_icons.py
Then commit the icons/ folder along with index.html.
"""
import os, urllib.parse, urllib.request

ICONS = [
    ("python.svg", "logos:python", None),
    ("rust.svg", "simple-icons:rust", '#E7E5E0'),
    ("c.svg", "logos:c", None),
    ("c-plusplus.svg", "logos:c-plusplus", None),
    ("c-sharp.svg", "logos:c-sharp", None),
    ("java.svg", "logos:java", None),
    ("javascript.svg", "logos:javascript", None),
    ("typescript-icon.svg", "logos:typescript-icon", None),
    ("database.svg", "tabler:database", '#8CC9A3'),
    ("react.svg", "logos:react", None),
    ("nextdotjs.svg", "simple-icons:nextdotjs", '#E7E5E0'),
    ("tailwindcss-icon.svg", "logos:tailwindcss-icon", None),
    ("fastapi-icon.svg", "logos:fastapi-icon", None),
    ("firebase.svg", "logos:firebase", None),
    ("mongodb-icon.svg", "logos:mongodb-icon", None),
    ("redis.svg", "logos:redis", None),
    ("docker-icon.svg", "logos:docker-icon", None),
    ("amazonwebservices-wordmark.svg", "devicon-plain:amazonwebservices-wordmark", '#FF9900'),
    ("api.svg", "tabler:api", '#9DB8F0'),
    ("auth0.svg", "simple-icons:auth0", '#EB5424'),
    ("git-icon.svg", "logos:git-icon", None),
    ("linux-tux.svg", "logos:linux-tux", None),
    ("shield.svg", "tabler:shield", '#9DB8F0'),
    ("shield-lock.svg", "tabler:shield-lock", '#9DB8F0'),
    ("shield-bolt.svg", "tabler:shield-bolt", '#9DB8F0'),
    ("shield-check.svg", "tabler:shield-check", '#9DB8F0'),
    ("key.svg", "tabler:key", '#E7B77D'),
    ("code.svg", "tabler:code", '#8CC9A3'),
    ("scan.svg", "tabler:scan", '#8CC9A3'),
    ("burpsuite.svg", "simple-icons:burpsuite", '#FF6633'),
    ("wireshark.svg", "simple-icons:wireshark", '#1679A7'),
]

os.makedirs("icons", exist_ok=True)
failed = []
for filename, name, color in ICONS:
    url = "https://api.iconify.design/" + name + ".svg"
    if color:
        url += "?color=" + urllib.parse.quote(color)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "get-icons"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = r.read()
        if not data.lstrip().startswith(b"<svg"):
            raise ValueError("not an SVG (icon name may be wrong)")
        with open(os.path.join("icons", filename), "wb") as f:
            f.write(data)
        print("ok     ", filename)
    except Exception as e:
        failed.append(name)
        print("FAILED ", filename, "-", e)

print()
print("done." if not failed else "these failed, check the names on icon-sets.iconify.design: " + ", ".join(failed))

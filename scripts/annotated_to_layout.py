"""Convert a standalone annotated-talk page (index.html with its own head and styles) into a page that uses the
site's annotated-talk layout. Keeps the slides, transcript, outline and footer notes; drops the page's own fonts,
palette and breadcrumb bar so it matches the rest of the site.
Usage: python3 scripts/annotated_to_layout.py annotated-talks/<slug>/index.html [...]
Idempotent: pages that already use the layout are left alone."""
import html, json, re, sys

for path in sys.argv[1:]:
    t = open(path).read()
    if t.startswith("---"):
        print("already converted:", path); continue
    g = lambda pat: re.search(pat, t, re.S).group(1).strip()
    title = html.unescape(re.sub(r"<[^>]+>", "", g(r"<h1>(.*?)</h1>")))
    byline = html.unescape(g(r'<p class="byline">(.*?)</p>'))
    meta = html.unescape(g(r'<p class="meta">(.*?)</p>'))
    desc = html.unescape(g(r'<meta name="description" content="(.*?)">'))
    about = g(r'<footer class="about">(.*?)</footer>')
    slides = g(r"(const SLIDES = \[.*?\];)\n")
    sections = g(r"(const SECTIONS = \[.*?\];)\n")
    fm = "\n".join(["---", "layout: annotated-talk", f"title: {json.dumps(title, ensure_ascii=False)}",
                    f"byline: {json.dumps(byline, ensure_ascii=False)}", f"meta: {json.dumps(meta, ensure_ascii=False)}",
                    f"excerpt: {json.dumps(desc, ensure_ascii=False)}", "author_profile: false", "---"])
    open(path, "w").write(fm + "\n" + about + "\n<script>\n" + slides + "\n" + sections + "\n</script>\n")
    print("converted:", path, "|", title)

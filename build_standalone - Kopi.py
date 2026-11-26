import os

base_dir = r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp"
dist_dir = r"C:\Users\helle\.gemini\antigravity\scratch\lastsikring-app"

# 1. Read files
with open(os.path.join(base_dir, "index.html"), "r", encoding="utf-8") as f:
    html = f.read()

with open(os.path.join(base_dir, "css", "styles.css"), "r", encoding="utf-8") as f:
    css = f.read()

with open(os.path.join(base_dir, "js", "app.bundle.js"), "r", encoding="utf-8") as f:
    js = f.read()

# 2. Inline CSS
link_css = '<link rel="stylesheet" href="css/styles.css?v=54">'
if link_css in html:
    html = html.replace(link_css, f"<style>\n{css}\n</style>")
else:
    # search any styles.css link
    import re
    html = re.sub(r'<link rel="stylesheet" href="css/styles\.css[^"]*">', f"<style>\n{css}\n</style>", html)

# 3. Inline JS
script_js = '<script src="js/app.bundle.js?v=54"></script>'
if script_js in html:
    html = html.replace(script_js, f"<script>\n{js}\n</script>")
else:
    import re
    html = re.sub(r'<script src="js/app\.bundle\.js[^"]*"></script>', f"<script>\n{js}\n</script>", html)

# 4. Save to dist_dir and base_dir
with open(os.path.join(dist_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

with open(os.path.join(base_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("SUCCESS: Embedded CSS and JS directly into index.html")
print("New index.html size:", len(html), "bytes")

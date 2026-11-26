with open(r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
matches = re.findall(r'<img[^>]+>', text)
for m in matches:
    print(m)

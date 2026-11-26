with open(r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html", "r", encoding="utf-8") as f:
    text = f.read()

count = text.count('width="100%" height="auto"')
text = text.replace('width="100%" height="auto"', 'width="100%"')

with open(r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html", "w", encoding="utf-8") as f:
    f.write(text)

print(f"Replaced {count} instances of height=auto")

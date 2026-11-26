import os
import base64

base_dir = r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp"
dist_dir = r"C:\Users\helle\.gemini\antigravity\scratch\lastsikring-app"

def get_base64_data_uri(rel_path):
    full_path = os.path.join(base_dir, rel_path)
    with open(full_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/jpeg;base64,{b64}"

strap_b64 = get_base64_data_uri(r"assets\en12195_2_strap_label.jpg")
chain_tag_b64 = get_base64_data_uri(r"assets\en12195_3_chain_tag.jpg")
chain_table_b64 = get_base64_data_uri(r"assets\en12195_3_chain_table.jpg")

# Update index.html
with open(os.path.join(base_dir, "index.html"), "r", encoding="utf-8") as f:
    html = f.read()

import re
html = re.sub(r'src="assets/en12195_2_strap_label\.jpg[^"]*"', f'src="{strap_b64}"', html)
html = re.sub(r'src="assets/en12195_3_chain_tag\.jpg[^"]*"', f'src="{chain_tag_b64}"', html)
html = re.sub(r'src="assets/en12195_3_chain_table\.jpg[^"]*"', f'src="{chain_table_b64}"', html)

with open(os.path.join(base_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

with open(os.path.join(dist_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("SUCCESS: Embedded all 3 reference photos directly as Base64 in index.html!")
print("New index.html size:", len(html), "bytes")

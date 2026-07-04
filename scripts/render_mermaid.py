"""将 docs/architecture.md 中的 Mermaid 代码渲染为 PNG 图片（使用 kroki.io）。"""
import urllib.request, json

with open("docs/architecture.md", encoding="utf-8") as f:
    content = f.read()

start = content.find("```mermaid")
end = content.find("```", start + 10)
mermaid_code = content[start + 10 : end].strip()

# kroki.io API
data = json.dumps({
    "diagram_source": mermaid_code,
    "diagram_type": "mermaid",
    "output_format": "png",
}).encode("utf-8")

req = urllib.request.Request(
    "https://kroki.io/mermaid/png",
    data=data,
    headers={"Content-Type": "application/json", "User-Agent": "Python/3"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    img_data = resp.read()
    with open("outputs/architecture.png", "wb") as f:
        f.write(img_data)
    print(f"Saved: outputs/architecture.png ({len(img_data)} bytes)")

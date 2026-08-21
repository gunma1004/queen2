import os
import datetime

# 확정된 새 도메인 주소
BASE_URL = "https://seoul-queen.shop"

today = datetime.date.today().isoformat()
url_list = []

# 프로젝트 내 모든 index.html 파일 경로 수집
for root, dirs, files in os.walk("."):
    # 가상환경, 깃 폴더, 에셋 폴더 등 제외
    if any(p in root for p in [".git", ".vscode", "assets", "__pycache__"]):
        continue
    if "index.html" in files:
        rel_path = os.path.relpath(root, ".").replace("\\", "/")
        if rel_path == ".":
            loc = f"{BASE_URL}/"
            priority = "1.0"
            changefreq = "daily"
        else:
            loc = f"{BASE_URL}/{rel_path}/"
            depth = rel_path.count("/")
            priority = "0.8" if depth == 0 else ("0.7" if depth == 1 else "0.6")
            changefreq = "weekly"
        
        url_list.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>{changefreq}</changefreq>
    <priority>{priority}</priority>
  </url>""")

# sitemap.xml 조립 및 저장
sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(url_list)}
</urlset>"""

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap_content)

print(f">> 완료! https://seoul-queen.shop 기준 총 {len(url_list)}개의 URL이 sitemap.xml로 생성되었습니다.")
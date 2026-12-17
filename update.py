import json
import re
import urllib.request

URL = "https://rapop.ir/rap-song/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    req = urllib.request.Request(URL, headers=headers)
    html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8")

    mp3_links = list(
        set(re.findall(r"https?://dl\.rapop\.ir/music/[^\s\"']+\.mp3", html))
    )

    with open("songs.json", "r", encoding="utf-8") as f:
        songs = json.load(f)

    existing_urls = {s["src"] for s in songs}
    new_id = max([s["id"] for s in songs], default=0) + 1

    for link in mp3_links:
        if link not in existing_urls:
            filename = link.split("/")[-1].replace(".mp3", "")
            title = filename.replace("-", " ").title()
            songs.insert(
                0,
                {
                    "id": new_id,
                    "title": title,
                    "artist": "آهنگ جدید",
                    "cover": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=500",
                    "src": link,
                    "duration": "03:00",
                },
            )
            new_id += 1

    with open("songs.json", "w", encoding="utf-8") as f:
        json.dump(songs, f, ensure_ascii=False, indent=2)

    print("Successfully updated songs.json!")
except Exception as e:
    print(f"Error: {e}")

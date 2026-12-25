"""Optional helper: download website media into an assets/ folder."""
from pathlib import Path
from urllib.request import Request, urlopen

ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
FILES = {
    "trailer.jpg": "https://i.ytimg.com/vi/5IScdO3YiSs/maxresdefault.jpg",
    "shot1.png": "https://img.itch.zone/aW1hZ2UvNTY2MjQyMC8zNDc2ODY0MC5wbmc=/347x500/In4S8Y.png",
    "shot2.png": "https://img.itch.zone/aW1hZ2UvNTY2MjQyMC8zNDc2ODY0MS5wbmc=/347x500/WfCCo8.png",
    "shot3.png": "https://img.itch.zone/aW1hZ2UvNTY2MjQyMC8zNDc2ODYzOS5wbmc=/347x500/%2FXRt9c.png",
    "shot4.png": "https://img.itch.zone/aW1hZ2UvNTY2MjQyMC8zNDc2ODY1NC5wbmc=/347x500/y1RlDp.png",
}
for filename, url in FILES.items():
    try:
        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=30) as response:
            data = response.read()
        if not data:
            raise ValueError("empty response")
        (ASSETS / filename).write_bytes(data)
        print(f"Saved {filename}")
    except Exception as error:
        print(f"FAILED {filename}: {error}")

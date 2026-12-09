"""
Easy Trip & Visa — Meta / Facebook Page Image Importer
Syncs full-resolution photos from https://www.facebook.com/EasyTripVisa into:
  raw/meta_facebook/
and automatically rebuilds catalog.json, catalog.csv, and gallery.html.

Usage:
  1. Set a valid FB_PAGE_ACCESS_TOKEN (with pages_read_engagement / pages_show_list)
     in c:/Projects/backend/.env or pass via environment variable.
  2. Run: python sync_meta_facebook.py
  (Alternatively, drop exported Facebook images directly into raw/meta_facebook/
   and run: python build_marketing_db.py)
"""

import os
import sys
import json
import hashlib
import httpx
from dotenv import load_dotenv

DB_ROOT = r"c:\Projects\easytripvisa\marketing_image_db"
META_DIR = os.path.join(DB_ROOT, "raw", "meta_facebook")
os.makedirs(META_DIR, exist_ok=True)

# Load token from backend/.env if present
load_dotenv(r"c:\Projects\backend\.env")
TOKEN = os.getenv("FB_PAGE_ACCESS_TOKEN", "").strip()

def sync_from_graph_api(limit=100):
    if not TOKEN:
        print("ERROR: FB_PAGE_ACCESS_TOKEN not set.")
        sys.exit(1)

    me_resp = httpx.get(
        f"https://graph.facebook.com/v19.0/me?fields=id,name,link&access_token={TOKEN}",
        timeout=20,
    )
    if me_resp.status_code != 200:
        print(f"Graph API auth failed [{me_resp.status_code}]: {me_resp.text}")
        print("-> Please refresh FB_PAGE_ACCESS_TOKEN with pages_read_engagement permission.")
        sys.exit(1)

    page = me_resp.json()
    print(f"Connected to Meta Page: {page.get('name')} (ID: {page.get('id')})")

    # Fetch uploaded photos with highest resolution image source
    url = (
        f"https://graph.facebook.com/v19.0/{page['id']}/photos"
        f"?type=uploaded&fields=id,name,created_time,images,link&limit=50&access_token={TOKEN}"
    )
    downloaded = 0
    seen_hashes = set()
    meta_records = []

    while url and downloaded < limit:
        r = httpx.get(url, timeout=25)
        if r.status_code != 200:
            print(f"Photos fetch error [{r.status_code}]: {r.text}")
            break
        payload = r.json()
        for item in payload.get("data", []):
            images = item.get("images", [])
            if not images:
                continue
            best = max(images, key=lambda x: x.get("width", 0) * x.get("height", 0))
            img_url = best.get("source")
            if not img_url:
                continue
            try:
                ir = httpx.get(img_url, follow_redirects=True, timeout=25)
                if ir.status_code != 200:
                    continue
                sha = hashlib.sha256(ir.content).hexdigest()
                if sha in seen_hashes:
                    continue
                seen_hashes.add(sha)
                fname = f"fb_{item['id']}.jpg"
                fpath = os.path.join(META_DIR, fname)
                with open(fpath, "wb") as f:
                    f.write(ir.content)
                meta_records.append({
                    "fb_photo_id": item["id"],
                    "filename": fname,
                    "created_time": item.get("created_time", ""),
                    "caption": item.get("name", ""),
                    "permalink": item.get("link", ""),
                    "source_url": img_url,
                })
                downloaded += 1
            except Exception as e:
                print(f"  Skip {item.get('id')}: {e}")
        url = payload.get("paging", {}).get("next")

    with open(os.path.join(META_DIR, "meta_posts_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(meta_records, f, ensure_ascii=False, indent=2)
    print(f"Downloaded {downloaded} Meta Facebook photos to {META_DIR}")

    # Rebuild unified database
    import build_marketing_db
    build_marketing_db.build_catalog()

if __name__ == "__main__":
    sync_from_graph_api()

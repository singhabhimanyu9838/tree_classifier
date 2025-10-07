# from bing_image_downloader import downloader

# # Download tree images
# downloader.download("tree", limit=500, output_dir='data/classifier', adult_filter_off=True, force_replace=False, timeout=60)

# # Download not-tree images
# downloader.download("road", limit=500, output_dir='data/classifier', adult_filter_off=True, force_replace=False, timeout=60)
# downloader.download("car", limit=500, output_dir='data/classifier', adult_filter_off=True, force_replace=False, timeout=60)
# downloader.download("building", limit=500, output_dir='data/classifier', adult_filter_off=True, force_replace=False, timeout=60)



from icrawler.builtin import GoogleImageCrawler

# google_crawler = GoogleImageCrawler(storage={'root_dir': 'data/classifier/tree'})
# google_crawler.crawl(keyword='tree', max_num=500)

# google_crawler = GoogleImageCrawler(storage={'root_dir': 'data/classifier/not_tree'})
# google_crawler.crawl(keyword='road OR building OR car OR people', max_num=500)
# keywords = [
#     "tree", "forest tree", "oak tree", "pine tree", "mango tree",
#     "apple tree", "large tree", "single tree", "tree in field"
# ]

# for kw in keywords:
#     GoogleImageCrawler(storage={'root_dir': f'data/classifier/tree/{kw.replace(" ", "_")}'}) \
#         .crawl(keyword=kw, max_num=200)

# keywords = [
#     "car", "road", "building", "street", "city", "people", "sky", "mountain"
# ]
# for kw in keywords:
#     GoogleImageCrawler(storage={'root_dir': f'data/classifier/not_tree{kw.replace(" ", "_")}'}) \
#         .crawl(keyword=kw, max_num=200)

# from icrawler.builtin import GoogleImageCrawler, BingImageCrawler
# import os

# # ---------------------------
# # CONFIGURATION
# # ---------------------------
# tree_keywords = [
#     "tree", "forest tree", "oak tree", "pine tree",
#     "mango tree", "apple tree", "single tree", "large tree"
# ]

# not_tree_keywords = [
#     "car", "road", "building", "street", "city", "people", "mountain", "river"
# ]

# tree_dir = "data/classifier/tree"
# not_tree_dir = "data/classifier/not_tree"

# os.makedirs(tree_dir, exist_ok=True)
# os.makedirs(not_tree_dir, exist_ok=True)

# # ---------------------------
# # GOOGLE CRAWLER SETUP
# # ---------------------------
# def download_images(keywords, save_dir, max_per_keyword=100, source="google"):
#     if source == "google":
#         crawler = GoogleImageCrawler(storage={"root_dir": save_dir})
#     elif source == "bing":
#         crawler = BingImageCrawler(storage={"root_dir": save_dir})
#     else:
#         raise ValueError("Source must be 'google' or 'bing'")

#     for keyword in keywords:
#         print(f"\n🔹 Downloading '{keyword}' images into {save_dir} ...")
#         crawler.crawl(keyword=keyword, max_num=max_per_keyword)

# # ---------------------------
# # DOWNLOAD IMAGES
# # ---------------------------
# # print("\n=== Downloading TREE images ===")
# # download_images(tree_keywords, tree_dir, max_per_keyword=100, source="google")

# # print("\n=== Downloading NOT TREE images ===")
# # download_images(not_tree_keywords, not_tree_dir, max_per_keyword=100, source="google")

# # print("\n✅ All images downloaded directly into:")
# print(f" - {tree_dir}")
# print(f" - {not_tree_dir}")

from icrawler.builtin import GoogleImageCrawler, BingImageCrawler
import os

# Dataset folders
# tree_dir = 'data/classifier/tree'
not_tree_dir = 'data/classifier/not_tree'

# os.makedirs(tree_dir, exist_ok=True)
os.makedirs(not_tree_dir, exist_ok=True)

# Keywords
# tree_keywords = [
#     "tree", "forest tree", "oak tree", "pine tree", "mango tree",
#     "apple tree", "large tree", "single tree", "tree in field", "green tree"
# ]

not_tree_keywords = [
    "car", "road", "building", "street", "city", "people", "sky",
    "mountain", "house", "river", "roadside"
]

# # --- Tree Images ---
# print("\n🌳 Downloading TREE images...")
# google_tree = GoogleImageCrawler(storage={'root_dir': tree_dir})
# bing_tree = BingImageCrawler(storage={'root_dir': tree_dir})

# for kw in tree_keywords:
#     print(f"\n🔹 Google: {kw}")
#     google_tree.crawl(keyword=kw, max_num=150)
#     print(f"🔹 Bing: {kw}")
#     bing_tree.crawl(keyword=kw, max_num=150)

# --- Not-Tree Images ---
# print("\n🏙️ Downloading NON-TREE images...")
# google_not_tree = GoogleImageCrawler(storage={'root_dir': not_tree_dir})
# bing_not_tree = BingImageCrawler(storage={'root_dir': not_tree_dir})

# for kw in not_tree_keywords:
#     print(f"\n🔹 Google: {kw}")
#     google_not_tree.crawl(keyword=kw, max_num=150)
#     print(f"🔹 Bing: {kw}")
#     bing_not_tree.crawl(keyword=kw, max_num=150)

# print("\n✅ Done! All images saved directly into:")

# print(f" - {not_tree_dir}")
# print("\n(You should now have roughly 450–600 images in each folder.)")

from icrawler.builtin import GoogleImageCrawler, BingImageCrawler
import os

# === Folder setup ===
not_tree_dir = 'data/classifier/not_tree'
os.makedirs(not_tree_dir, exist_ok=True)

# === Keywords for NOT TREE images ===
not_tree_keywords = [
    "car", "road", "building", "street", "city", "people",
    "sky", "mountain", "house", "river", "roadside", "bridge",
    "airplane", "train", "bike", "urban area", "market", "traffic"
]

# === Download function ===
# def download_images(keywords, folder, target_per_keyword=150):
#     google_crawler = GoogleImageCrawler(storage={'root_dir': folder})
#     bing_crawler = BingImageCrawler(storage={'root_dir': folder})
    
#     for kw in keywords:
#         print(f"\n🔹 Downloading images for: {kw}")
#         print("   Using Google...")
#         google_crawler.crawl(keyword=kw, max_num=target_per_keyword)
#         print("   Using Bing...")
#         bing_crawler.crawl(keyword=kw, max_num=target_per_keyword)

# # === Start downloading NOT TREE images ===
# print("\n🏙️ Downloading NON-TREE images...")
# download_images(not_tree_keywords, not_tree_dir, target_per_keyword=150)

# print("\n✅ Done! All 'not tree' images saved in:")
# print(f" - {not_tree_dir}")
# print("\nYou should now have around 500–600 non-tree images.")

#!/usr/bin/env python3
"""
download_not_tree_robust.py
- Downloads 'not_tree' images into data/classifier/not_tree (no subfolders).
- Primary: uses icrawler.BingImageCrawler (more reliable than Google).
- Fallback: uses bing-image-downloader if icrawler fails for a keyword.
- Avoids overwriting by using file_idx_offset and skipping existing files.
- Logs progress and writes simple summary at the end.
"""





#this is 
# import os
# import time
# import logging
# from pathlib import Path

# # try imports and give friendly errors
# try:
#     from icrawler.builtin import BingImageCrawler
# except Exception as e:
#     raise SystemExit("icrawler not installed or failed import. Run: pip install icrawler") from e

# # fallback downloader (creates subfolders which we merge)
# try:
#     from bing_image_downloader import downloader as bing_downloader
#     HAS_BING_DOWNLOADER = True
# except Exception:
#     HAS_BING_DOWNLOADER = False

# # ---------------- CONFIG ----------------
# NOT_TREE_DIR = Path("data/classifier/not_tree")
# NOT_TREE_DIR.mkdir(parents=True, exist_ok=True)

# NOT_TREE_KEYWORDS = [
#     "car", "road", "building", "street", "city", "people",
#     "sky", "mountain", "house", "river", "roadside", "bridge",
#     "airplane", "train", "bike", "urban area", "market", "traffic"
# ]

# TARGET_PER_KEYWORD = 150        # how many to request per keyword from Bing
# MIN_SIZE = (50, 50)             # skip tiny images
# DOWNLOAD_THREADS = 4
# PARSER_THREADS = 2
# SLEEP_BETWEEN_KEYWORDS = 2      # seconds - avoid rate limiting

# # ---------------- Logging ----------------
# logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
# log = logging.getLogger("download_not_tree")

# # ---------------- Utility Helpers ----------------
# def count_images(folder: Path):
#     if not folder.exists():
#         return 0
#     exts = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
#     return sum(1 for p in folder.iterdir() if p.suffix.lower() in exts and p.is_file())

# def move_files_from_subfolder(subfolder: Path, dest_folder: Path):
#     """Move all files from a downloader-created subfolder directly into dest_folder."""
#     moved = 0
#     for p in subfolder.iterdir():
#         if p.is_file():
#             new_name = p.name
#             dst = dest_folder / new_name
#             # ensure unique filename
#             if dst.exists():
#                 # add simple numeric suffix
#                 stem = dst.stem
#                 suffix = dst.suffix
#                 i = 1
#                 while dst.exists():
#                     dst = dest_folder / f"{stem}_{i}{suffix}"
#                     i += 1
#             p.rename(dst)
#             moved += 1
#     # remove the (now-empty) subfolder
#     try:
#         subfolder.rmdir()
#     except Exception:
#         pass
#     return moved

# # ---------------- Main Downloader ----------------
# def download_with_icrawler(keywords, dest_folder: Path, per_kw=150):
#     """
#     Uses icrawler BingImageCrawler to download images into dest_folder.
#     We update file_idx_offset to avoid filename conflicts.
#     """
#     # initial file index offset = current count + 1
#     current_count = count_images(dest_folder)
#     file_idx_offset = current_count + 1

#     crawler = BingImageCrawler(storage={'root_dir': str(dest_folder)},
#                                downloader_threads=DOWNLOAD_THREADS,
#                                parser_threads=PARSER_THREADS)

#     for kw in keywords:
#         log.info("Starting Bing crawl for keyword: %s (file_idx_offset=%d)", kw, file_idx_offset)
#         try:
#             # crawl; file_idx_offset ensures new files don't overwrite existing ones
#             crawler.crawl(keyword=kw,
#                           max_num=per_kw,
#                           min_size=MIN_SIZE,
#                           file_idx_offset=file_idx_offset,
#                           overwrite=False)
#         except Exception as e:
#             log.exception("BingImageCrawler failed for keyword '%s': %s", kw, e)
#             # skip to fallback if available
#             if HAS_BING_DOWNLOADER:
#                 log.info("Falling back to bing-image-downloader for '%s'", kw)
#                 fallback_with_bing_downloader(kw, dest_folder, per_kw)
#         # update offset by how many we *attempted* to add (per_kw); this avoids filename collisions
#         file_idx_offset += per_kw
#         time.sleep(SLEEP_BETWEEN_KEYWORDS)

# def fallback_with_bing_downloader(keyword, dest_folder: Path, limit=150):
#     """
#     Uses bing-image-downloader package as a fallback.
#     That package creates a subfolder named after the keyword; we move files out afterwards.
#     """
#     if not HAS_BING_DOWNLOADER:
#         log.warning("bing-image-downloader not available; skipping fallback for %s", keyword)
#         return 0

#     tmp_root = Path("tmp_bing_downloads")
#     tmp_root.mkdir(exist_ok=True)
#     try:
#         log.info("Running bing-image-downloader for keyword='%s' limit=%d", keyword, limit)
#         # This will create tmp_bing_downloads/<keyword>/ files
#         bing_downloader.download(keyword, limit=limit, output_dir=str(tmp_root), adult_filter_off=True, force_replace=False, timeout=60)
#         kw_folder = tmp_root / keyword
#         if not kw_folder.exists():
#             # sometimes the downloader uses a sanitized folder name
#             # try search for any child folder inside tmp_root that contains images
#             found = [p for p in tmp_root.iterdir() if p.is_dir()]
#             if found:
#                 kw_folder = found[0]
#         if kw_folder.exists():
#             moved = move_files_from_subfolder(kw_folder, dest_folder)
#             log.info("Moved %d files from fallback folder for keyword '%s'", moved, keyword)
#             return moved
#         else:
#             log.warning("Fallback folder not found after bing-image-downloader for keyword '%s'", keyword)
#             return 0
#     except Exception as e:
#         log.exception("bing-image-downloader fallback failed for keyword '%s': %s", keyword, e)
#         return 0
#     finally:
#         # try to clean tmp_root if empty or safe to remove
#         try:
#             for child in tmp_root.iterdir():
#                 if child.is_dir():
#                     # remove remaining files (if any) to avoid filling disk - optional
#                     pass
#         except Exception:
#             pass

# # ---------------- Run Script ----------------
# if __name__ == "__main__":
#     before = count_images(NOT_TREE_DIR)
#     log.info("Starting not_tree downloader. Before count: %d", before)

#     # Primary download with icrawler (Bing)
#     download_with_icrawler(NOT_TREE_KEYWORDS, NOT_TREE_DIR, per_kw=TARGET_PER_KEYWORD)

#     # Final counts and summary
#     after = count_images(NOT_TREE_DIR)
#     log.info("Download finished. After count: %d (added %d files).", after, after - before)
#     print("\nSummary:")
#     print(f"  Images before : {before}")
#     print(f"  Images after  : {after}")
#     print(f"  Images added  : {after - before}")
#     print(f"  Saved in      : {NOT_TREE_DIR.resolve()}")




#for counting
# import os

# # Paths to your dataset folders
# tree_dir = "data/classifier/tree"
# not_tree_dir = "data/classifier/not_tree"

# def count_images(folder):
#     exts = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
#     count = 0
#     if not os.path.exists(folder):
#         print(f"⚠️ Folder not found: {folder}")
#         return 0
#     for file in os.listdir(folder):
#         if file.lower().endswith(exts):
#             count += 1
#     return count

# tree_count = count_images(tree_dir)
# not_tree_count = count_images(not_tree_dir)

# print(f"🌳 Tree images: {tree_count}")
# print(f"🏙️ Not-tree images: {not_tree_count}")
# print(f"📊 Total images: {tree_count + not_tree_count}")



#!/usr/bin/env python3
"""
download_tree_robust.py
- Downloads 'tree' images into data/classifier/tree (no subfolders).
- Primary: uses icrawler.BingImageCrawler (more reliable than Google).
- Fallback: uses bing-image-downloader if icrawler fails for a keyword.
- Avoids overwriting by using file_idx_offset and skipping existing files.
- Logs progress and writes simple summary at the end.
"""


#for downliading tree image 
# import os
# import time
# import logging
# from pathlib import Path

# # Try imports and give friendly errors
# try:
#     from icrawler.builtin import BingImageCrawler
# except Exception as e:
#     raise SystemExit("❌ icrawler not installed or failed import. Run: pip install icrawler") from e

# # fallback downloader (creates subfolders which we merge)
# try:
#     from bing_image_downloader import downloader as bing_downloader
#     HAS_BING_DOWNLOADER = True
# except Exception:
#     HAS_BING_DOWNLOADER = False

# # ---------------- CONFIG ----------------
# TREE_DIR = Path("data/classifier/tree")
# TREE_DIR.mkdir(parents=True, exist_ok=True)

# TREE_KEYWORDS = [
#     "tree", "forest tree", "oak tree", "pine tree", "mango tree",
#     "apple tree", "single tree", "tall tree", "tree in field",
#     "tree near lake", "tree park", "green tree", "large tree",
#     "tree leaves close-up", "tree trunk", "tree landscape", "tree garden"
# ]

# TARGET_PER_KEYWORD = 120        # ~16 × 120 ≈ 1900 attempts (will usually get ~500–700)
# MIN_SIZE = (50, 50)
# DOWNLOAD_THREADS = 4
# PARSER_THREADS = 2
# SLEEP_BETWEEN_KEYWORDS = 2

# # ---------------- Logging ----------------
# logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
# log = logging.getLogger("download_tree")

# # ---------------- Utility Helpers ----------------
# def count_images(folder: Path):
#     if not folder.exists():
#         return 0
#     exts = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
#     return sum(1 for p in folder.iterdir() if p.suffix.lower() in exts and p.is_file())

# def move_files_from_subfolder(subfolder: Path, dest_folder: Path):
#     """Move all files from a downloader-created subfolder directly into dest_folder."""
#     moved = 0
#     for p in subfolder.iterdir():
#         if p.is_file():
#             dst = dest_folder / p.name
#             # Ensure unique filename
#             if dst.exists():
#                 stem, suffix = dst.stem, dst.suffix
#                 i = 1
#                 while dst.exists():
#                     dst = dest_folder / f"{stem}_{i}{suffix}"
#                     i += 1
#             p.rename(dst)
#             moved += 1
#     # Clean up subfolder
#     try:
#         subfolder.rmdir()
#     except Exception:
#         pass
#     return moved

# # ---------------- Main Downloader ----------------
# def download_with_icrawler(keywords, dest_folder: Path, per_kw=120):
#     current_count = count_images(dest_folder)
#     file_idx_offset = current_count + 1

#     crawler = BingImageCrawler(
#         storage={'root_dir': str(dest_folder)},
#         downloader_threads=DOWNLOAD_THREADS,
#         parser_threads=PARSER_THREADS
#     )

#     for kw in keywords:
#         log.info("Starting Bing crawl for keyword: %s (file_idx_offset=%d)", kw, file_idx_offset)
#         try:
#             crawler.crawl(
#                 keyword=kw,
#                 max_num=per_kw,
#                 min_size=MIN_SIZE,
#                 file_idx_offset=file_idx_offset,
#                 overwrite=False
#             )
#         except Exception as e:
#             log.exception("BingImageCrawler failed for keyword '%s': %s", kw, e)
#             if HAS_BING_DOWNLOADER:
#                 log.info("Falling back to bing-image-downloader for '%s'", kw)
#                 fallback_with_bing_downloader(kw, dest_folder, per_kw)
#         file_idx_offset += per_kw
#         time.sleep(SLEEP_BETWEEN_KEYWORDS)

# def fallback_with_bing_downloader(keyword, dest_folder: Path, limit=120):
#     if not HAS_BING_DOWNLOADER:
#         log.warning("bing-image-downloader not available; skipping fallback for %s", keyword)
#         return 0

#     tmp_root = Path("tmp_bing_tree")
#     tmp_root.mkdir(exist_ok=True)
#     try:
#         log.info("Running bing-image-downloader for keyword='%s' limit=%d", keyword, limit)
#         bing_downloader.download(keyword, limit=limit, output_dir=str(tmp_root),
#                                  adult_filter_off=True, force_replace=False, timeout=60)
#         kw_folder = tmp_root / keyword
#         if not kw_folder.exists():
#             found = [p for p in tmp_root.iterdir() if p.is_dir()]
#             if found:
#                 kw_folder = found[0]
#         if kw_folder.exists():
#             moved = move_files_from_subfolder(kw_folder, dest_folder)
#             log.info("Moved %d files from fallback folder for keyword '%s'", moved, keyword)
#             return moved
#         else:
#             log.warning("Fallback folder not found for '%s'", keyword)
#             return 0
#     except Exception as e:
#         log.exception("bing-image-downloader fallback failed for '%s': %s", keyword, e)
#         return 0

# # ---------------- Run Script ----------------
# if __name__ == "__main__":
#     before = count_images(TREE_DIR)
#     log.info("Starting tree downloader. Before count: %d", before)

#     download_with_icrawler(TREE_KEYWORDS, TREE_DIR, per_kw=TARGET_PER_KEYWORD)

#     after = count_images(TREE_DIR)
#     log.info("Download finished. After count: %d (added %d files).", after, after - before)
#     print("\nSummary:")
#     print(f"  Images before : {before}")
#     print(f"  Images after  : {after}")
#     print(f"  Images added  : {after - before}")
#     print(f"  Saved in      : {TREE_DIR.resolve()}")
import os

# Paths to your dataset folders
tree_dir = "data/classifier/tree"
not_tree_dir = "data/classifier/not_tree"

def count_images(folder):
    exts = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    count = 0
    if not os.path.exists(folder):
        print(f"⚠️ Folder not found: {folder}")
        return 0
    for file in os.listdir(folder):
        if file.lower().endswith(exts):
            count += 1
    return count

tree_count = count_images(tree_dir)
not_tree_count = count_images(not_tree_dir)

print(f"🌳 Tree images: {tree_count}")
print(f"🏙️ Not-tree images: {not_tree_count}")
print(f"📊 Total images: {tree_count + not_tree_count}")

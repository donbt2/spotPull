import subprocess
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
from logger import logger
from config import LOCAL_DOWNLOAD_DIR, RCLONE_DEST, MAX_THREADS, DELAY_BETWEEN_URLS, PROGRESS_FILE

os.makedirs(os.path.expanduser(LOCAL_DOWNLOAD_DIR), exist_ok=True)

completed_urls = set()
progress_lock = Lock()
if os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "r") as f:
        completed_urls = set(line.strip() for line in f if line.strip())

def download_url(url, index):
    if url in completed_urls:
        logger.info(f"Skipping already completed URL {index}: {url}")
        return

    logger.info(f"Downloading URL {index}: {url}")
    try:
        result = subprocess.run(
            ["spotdl", "download", url, "--output", os.path.join(LOCAL_DOWNLOAD_DIR, "%(title)s.%(ext)s")],
            capture_output=True,
            text=True
        )
        if result.stdout:
            logger.debug(result.stdout)
        if result.stderr:
            logger.error(result.stderr)

        subprocess.run(["rclone", "copy", LOCAL_DOWNLOAD_DIR, RCLONE_DEST, "--create-empty-src-dirs"])
        # Cleanup
        for f_name in os.listdir(LOCAL_DOWNLOAD_DIR):
            f_path = os.path.join(LOCAL_DOWNLOAD_DIR, f_name)
            if os.path.isfile(f_path):
                os.remove(f_path)
        # Save completed
        with progress_lock:
            with open(PROGRESS_FILE, "a") as f:
                f.write(url + "\n")
            completed_urls.add(url)
        logger.info(f"Finished URL {index}: {url}")
    except subprocess.CalledProcessError as e:
        logger.error(f"Failed to download {url}: {e}")

def download_all(urls):
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = {executor.submit(download_url, url, idx+1): url for idx, url in enumerate(urls)}
        for future in as_completed(futures):
            time.sleep(DELAY_BETWEEN_URLS)

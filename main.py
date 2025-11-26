from spotify_utils import authenticate, fetch_playlists, split_playlist, delete_playlists
from downloader import download_all
from logger import logger
import sys

def main():
    sp = authenticate()
    user = sp.current_user()
    user_id = user['id']

    playlists = fetch_playlists(sp)

    all_split_urls = []
    for playlist in playlists:
        splits = split_playlist(sp, user_id, playlist)
        all_split_urls.extend(splits)

    logger.info("All playlists split. Ready to download.")
    input("Press Enter to continue to download...")

    download_all(all_split_urls)

    logger.info("Downloads completed. Deleting split playlists...")
    delete_playlists(sp, playlists)
    logger.info("All done.")

if __name__ == "__main__":
    main()

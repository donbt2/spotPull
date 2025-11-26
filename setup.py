import os
import sys

CONFIG_FILE = "config.py"

def ask(prompt, default=None, required=False, type_cast=str, choices=None):
    while True:
        if default is not None:
            response = input(f"{prompt} [{default}]: ").strip()
            response = response if response else default
        else:
            response = input(f"{prompt}: ").strip()

        if required and not response:
            print("This value is required.")
            continue

        try:
            response_cast = type_cast(response)
        except ValueError:
            print(f"Invalid value. Expected type: {type_cast.__name__}.")
            continue

        if choices and response_cast not in choices:
            print(f"Invalid choice. Expected one of: {choices}")
            continue

        return response_cast

def main():
    print("=== Spotify/Rclone Setup Script ===\n")

    spotify_client_id = ask("Spotify Client ID", required=True)
    spotify_redirect_uri = ask("Spotify Redirect URI", "http://127.0.0.1:8000/callback", required=True)
    spotify_scope = ask(
        "Spotify Scope", 
        "playlist-read-private playlist-modify-private playlist-modify-public", 
        required=True
    )
    chunk_size = ask("Playlist chunk size", "50", type_cast=int)
    local_download_dir = ask("Local download directory", "~/Downloads/spotify/spotify_temp")
    rclone_dest = ask("Rclone remote (remote:folder)", "drive:music")
    max_threads = ask("Max concurrent downloads", "4", type_cast=int)
    delay_between_urls = ask("Delay between URLs (seconds)", "2", type_cast=float)
    log_file = ask("Log file name", "spotify_manager.log")
    progress_file = ask("Progress file name", "progress.txt")
    verbose = ask("Verbose console output? (y/N)", "N", type_cast=str, choices=["y","Y","n","N"])
    verbose = verbose.lower() == "y"

    config_content = f"""# Auto-generated configuration file

SPOTIFY_CLIENT_ID = "{spotify_client_id}"
SPOTIFY_REDIRECT_URI = "{spotify_redirect_uri}"
SPOTIFY_SCOPE = "{spotify_scope}"
CHUNK_SIZE = {chunk_size}
LOCAL_DOWNLOAD_DIR = "{local_download_dir}"
RCLONE_DEST = "{rclone_dest}"
MAX_THREADS = {max_threads}
DELAY_BETWEEN_URLS = {delay_between_urls}
LOG_FILE = "{log_file}"
PROGRESS_FILE = "{progress_file}"
VERBOSE = {verbose}
"""

    with open(CONFIG_FILE, "w") as f:
        f.write(config_content)

    print(f"\nConfiguration saved to {CONFIG_FILE}.")

if __name__ == "__main__":
    if "--setup" in sys.argv:
        main()
    else:
        print("Run this script with '--setup' to configure variables.")

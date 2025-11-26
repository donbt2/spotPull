# ------------------ CONFIGURATION ------------------
SPOTIFY_CLIENT_ID = "b0e8d103f2a640f6980939855eb7a982"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8000/callback"
SPOTIFY_SCOPE = "playlist-read-private playlist-modify-private playlist-modify-public"
CHUNK_SIZE = 50
LOCAL_DOWNLOAD_DIR = "~/Downloads/spotify/spotify_temp"
RCLONE_DEST = "drive:music"
MAX_THREADS = 4
DELAY_BETWEEN_URLS = 2
LOG_FILE = "spotify_manager.log"
PROGRESS_FILE = "progress.txt"
VERBOSE = False  # set True to show all console output
# ---------------------------------------------------

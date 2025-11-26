import logging
from config import LOG_FILE, VERBOSE

logger = logging.getLogger("SpotifyManager")
logger.setLevel(logging.DEBUG)

# File handler logs everything
fh = logging.FileHandler(LOG_FILE)
fh.setLevel(logging.DEBUG)
fh_formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(message)s')
fh.setFormatter(fh_formatter)
logger.addHandler(fh)

# Console handler logs only errors unless verbose
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG if VERBOSE else logging.ERROR)
ch_formatter = logging.Formatter('[%(levelname)s] %(message)s')
ch.setFormatter(ch_formatter)
logger.addHandler(ch)

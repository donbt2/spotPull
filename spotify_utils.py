import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from config import SPOTIFY_CLIENT_ID, SPOTIFY_SCOPE, SPOTIFY_REDIRECT_URI, CHUNK_SIZE
from logger import logger
import time

def authenticate():
    try:
        auth_manager = SpotifyClientCredentials(client_id=SPOTIFY_CLIENT_ID)
        sp = spotipy.Spotify(auth_manager=auth_manager)
        logger.info("Spotify authentication successful.")
        return sp
    except Exception as e:
        logger.error(f"Spotify authentication failed: {e}")
        raise

def fetch_playlists(sp):
    playlists = []
    results = sp.current_user_playlists(limit=50)
    playlists.extend(results['items'])
    while results['next']:
        time.sleep(0.5)
        results = sp.next(results)
        playlists.extend(results['items'])
    # Exclude already split playlists
    playlists = [p for p in playlists if not p['name'].startswith("Split: ")]
    logger.info(f"Fetched {len(playlists)} playlists.")
    return playlists

def split_playlist(sp, user_id, playlist):
    from itertools import islice
    tracks = []
    results = sp.playlist_tracks(playlist['id'])
    tracks.extend([t['track']['uri'] for t in results['items'] if t['track']])
    while results['next']:
        time.sleep(0.2)
        results = sp.next(results)
        tracks.extend([t['track']['uri'] for t in results['items'] if t['track']])
    if len(tracks) <= CHUNK_SIZE:
        return [tracks]
    # Split into chunks
    chunks = [tracks[i:i+CHUNK_SIZE] for i in range(0, len(tracks), CHUNK_SIZE)]
    split_playlists = []
    for idx, chunk in enumerate(chunks, start=1):
        name = f"Split: {playlist['name']} – Part {idx}"
        new_pl = sp.user_playlist_create(user_id, name, public=False)
        sp.playlist_add_items(new_pl['id'], chunk)
        split_playlists.append(new_pl['external_urls']['spotify'])
        logger.info(f"Created split playlist: {name}")
    return split_playlists

def delete_playlists(sp, playlists):
    for pl in playlists:
        try:
            sp.user_playlist_unfollow(pl['id'])
            logger.info(f"Deleted playlist {pl['name']}")
        except Exception as e:
            logger.error(f"Failed to delete playlist {pl['name']}: {e}")

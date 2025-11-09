#%%
import spotipy
from spotipy.oauth2 import SpotifyOAuth

import pandas as pd

from src.confs import credentials

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=credentials["client_id"],
    client_secret=credentials["client_secret"],
    redirect_uri=credentials["redirect_uri"],
    scope=credentials["scope"],
))

def tracks_from_playlist(sp: spotipy.Spotify, playlist_id: str) -> list:
    '''
    Get a list of all tracks in a Spotify playlist by id.
    '''
    tracks = []
    results = sp.playlist_items(playlist_id, limit = 100) # type: dict[str, str | list] | None
    assert results is not None
    
    tracks.extend(results["items"])
    while results["next"]:
        results = sp.next(results)
        assert results is not None
        tracks.extend(results["items"])
    
    return tracks

def retrieve_username_mapping(sp: spotipy.Spotify, user_ids: set):
    '''
    Retrieve the usernames from the user_ids, using the spotify API.
    Returns a dictionary mapping ids to names.
    '''
    username_mapping = {}
    for uid in user_ids:
        try:
            user_data = sp.user(uid) # type: dict[str, str] | None
            assert user_data is not None
            name = user_data.get("display_name") or uid
        except Exception:
            name = uid  # fallback if lookup fails
        username_mapping[uid] = name
    return username_mapping


def add_usernames(sp: spotipy.Spotify, df: pd.DataFrame, username_mapping: dict[str,str] | None = None):
    '''
    Add usernames to the dataframe.
    If username_mapping is None, a mapping is retrieved using retrieve_username_mapping(sp, user_ids = set(df["added_by_id"].dropna()))
    '''
    if not username_mapping:
        username_mapping = retrieve_username_mapping(sp, user_ids = set(df["added_by_id"].dropna()))
    
    df["Added by"] = df["added_by_id"].map(username_mapping)
    # df = df.sort_values(["added_by_id", "added_at"])

    return df





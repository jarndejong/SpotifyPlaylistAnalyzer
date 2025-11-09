import pandas as pd
from src.API import retrieve_username_mapping
import spotipy

def create_dataframe(tracks: list) -> pd.DataFrame:
    '''
    Create a dataframe out of the provided tracks as returned from src.API.tracks_from_playlist(sp, playlist_id).
    Returns a dataframe of the tracks with the following columns:
        - 'added_by_id': ID of spotify user who added track
        - 'added_at': datetime timestamp of when track was added
        - 'track_name'
        - 'artist'
        - 'album'
        - 'duration_ms': track length in milliseconds
        - 'track_id': spotify track id for API purposed.
    '''
    rows = []
    for element in tracks:
        track = element["track"]
        added_by = element.get("added_by", {})
        
        if track:  # skip local/removed tracks
            rows.append({
                "added_by_id": added_by.get("id") or "unknown",
                "added_at": element.get("added_at"),
                "track_name": track["name"],
                "artist": ", ".join([a["name"] for a in track["artists"]]),
                "album": track["album"]["name"],
                "album_date": track["album"]["release_date"],
                "popularity": track["popularity"],
                "duration_ms": track["duration_ms"],
                "track_id": track["id"]
            })

    # Create dataframe from the rows.
    df = pd.DataFrame(rows)

    # Extract the release year from the album_date; spotify provides either YYYY, YYYY-MM or YYYY-MM-DD.
    df["release_year"] = pd.to_datetime(df["album_date"], errors="coerce").dt.year

    # Map added_at column to datetime format.
    df["added_at"] = pd.to_datetime(df["added_at"])

    return df

def calculate_running_average(df: pd.DataFrame) -> pd.DataFrame:
    '''
    Calculate the running average song length on a per-user basis.
    Adds this as a column to the given dataframe and returns the dataframe.
    '''
    df["running_avg_duration_ms"] = (df.groupby("added_by_id")["duration_ms"].expanding().mean().reset_index(level=0, drop=True))
    df = df.sort_values('added_at')

    return df

def calculate_running_total(df: pd.DataFrame) -> pd.DataFrame:
    '''
    Calculate the running total song length on a per-user basis.
    Adds this as a column to the given dataframe and returns the dataframe.
    '''
    df["running_total_duration_ms"] = (df.groupby("added_by_id")["duration_ms"].cumsum())
    df = df.sort_values('added_at')

    return df
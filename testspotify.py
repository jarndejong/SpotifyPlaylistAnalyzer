#%%
from src.API import tracks_from_playlist
from src.functions import calculate_running_average, calculate_running_total, create_dataframe, add_usernames
from src.confs import settings
from src.plot import plot_running_total_tracklenth, plot_running_average_tracklenth
#%% Access API
tracks = tracks_from_playlist(settings["playlist_id"])

#%% Dataframe building
df = create_dataframe(tracks)
df = add_usernames(df, settings['username_mapping'])
df = calculate_running_average(df)
df = calculate_running_total(df)

# print(df.head())
# %%
df["days_since_start"] = (df["added_at"] - df["added_at"].min()).dt.days

#%%
fig1 = plot_running_total_tracklenth(df)
fig2 = plot_running_average_tracklenth(df)

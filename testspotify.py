#%%
from src.API import tracks_from_playlist, add_usernames, sp
from src.functions import calculate_running_average, calculate_running_total, create_dataframe
from src.confs import settings


#%% Access API
tracks = tracks_from_playlist(sp, settings["playlist_id"])

#%% Dataframe building
df = create_dataframe(tracks)
df = add_usernames(sp, df, settings['username_mapping'])
df = calculate_running_average(df)
df = calculate_running_total(df)

# print(df.head())
# %%
df["days_since_start"] = (df["added_at"] - df["added_at"].min()).dt.days

#%%




# %%
# for user, group in df.groupby("Added by"):
#     plt.plot(group["days_since_start"], group["running_avg_duration_ms"], label=user)

# plt.xlabel("Days since first playlist addition")
# plt.ylabel("Running average duration (minutes)")
# plt.title("Running average of added tracks per user")
# plt.legend()
# plt.grid(True)
# plt.show()
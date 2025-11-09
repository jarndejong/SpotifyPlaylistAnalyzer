import matplotlib.pyplot as plt
for user, group in df.groupby("Added by"):
    plt.plot(group["days_since_start"], group["running_total_duration_min"], label=user)

plt.xlabel("Days since first playlist addition")
plt.ylabel("Running total duration (minutes)")
plt.title("Running total of added tracks per user")
plt.legend()
plt.grid(True)
plt.show()

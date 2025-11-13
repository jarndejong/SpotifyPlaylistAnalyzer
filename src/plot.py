'''
This module contains all plotting functions
'''
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd

def plot_running_total_tracklenth(df: pd.DataFrame) -> Figure:
    '''
    Plot the running total of the tracklengths as a function of time, on a per user basis.
    Returns the figure.
    '''
    fig, ax = plt.subplots(figsize = (10,6))

    for user, group in df.groupby("Added by"):
        ax.plot(group["days_since_start"], group["running_total_duration_ms"]/(3600*1000), label=user) # Convert ms to hours

    ax.set_xlabel("Days since first playlist addition")
    ax.set_ylabel("Running total duration (hours)")
    ax.set_title("Running total of added tracks per user")
    ax.legend()
    ax.grid(True)

    fig.show()
    return fig

def plot_running_average_tracklenth(df: pd.DataFrame) -> Figure:
    '''
    Plot the running total of the tracklengths as a function of time, on a per user basis.
    Returns the figure.
    '''
    fig, ax = plt.subplots(figsize = (10,6))

    for user, group in df.groupby("Added by"):
        ax.plot(group["days_since_start"], group["running_avg_duration_ms"]/(60*1000), label=user) # Convert ms to minutes

    ax.set_xlabel("Days since first playlist addition")
    ax.set_ylabel("Running average duration (minutes)")
    ax.set_title("Running average of added tracks per user")
    ax.legend()
    ax.grid(True)

    plt.show()
    return fig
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
    fig = plt.figure()

    for user, group in df.groupby("Added by"):
        plt.plot(group["days_since_start"], group["running_total_duration_ms"]/(60*1000), label=user) # Convert ms to min

    plt.xlabel("Days since first playlist addition")
    plt.ylabel("Running total duration (minutes)")
    plt.title("Running total of added tracks per user")
    plt.legend()
    plt.grid(True)
    plt.show()
    
    return fig
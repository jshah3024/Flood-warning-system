"""This module plots recorded data for water levels against dates/times.

"""

import matplotlib.pyplot as plt
from datetime import datetime, timedelta


def plot_water_levels(station, dates, levels):

    # Plot
    plt.figure()
    plt.plot(dates, levels)

    # Add axis labels, rotate date labels and add plot title
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station.name)

    #if range data is consistent, typical low and high levels are plotted as horizontal, dashed lines. 

    if station.typical_range_consistent():
        plt.hlines([station.typical_range[0], station.typical_range[1]], min(dates), max(dates), linestyles="dashed")

    # Display plot

    plt.tight_layout()  # This makes sure plot does not cut off date labels

    plt.show(block=False)

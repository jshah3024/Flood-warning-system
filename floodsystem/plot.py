"""This module plots recorded data for water levels against dates/times.

"""
import matplotlib
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from floodsystem.analysis import polyfit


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

def plot_water_level_with_fit(station, dates, levels,p):
    # Plot water level data
    plt.figure()
    plt.plot(dates, levels, label="water level data")

    # Add axis labels, rotate date labels and add plot title
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station.name)

    #if range data is consistent, typical low and high levels are plotted as horizontal, dashed lines. 

    if station.typical_range_consistent():
        plt.hlines([station.typical_range[0], station.typical_range[1]], min(dates), max(dates), linestyles="dashed")

    ### Calculate and plot fit curve ###
    
    #Calculate fit curve and offset
    poly, d0 = polyfit(dates,levels,p)

    #Convert dates to floats and apply offset correction
    date_floats_corrected = [matplotlib.dates.date2num(each_date) - d0 for each_date in dates]

    #Calculate fit values
    fit_levels = poly(date_floats_corrected)

    #Plot fit values
    plt.plot(dates,fit_levels, label="best-fit polynomial")
    
    ###

    # Display plot

    plt.legend()
    plt.tight_layout()  # This makes sure plot does not cut off date labels

    plt.show(block=False)
"""This module provides functions that analyse flood risk based on water level data for rivers. 
"""

from . import datafetcher
from .station import MonitoringStation
from .utils import sorted_by_key  # noqa

def stations_level_over_threshold(stations, tol):
    """Return a list of tuples of station names and corresponding relative water levels for stations with water level greater than the tolerance, sorted by relative level in descending order. """

    station_over_tol = {} #create a dictionary to store the name and relative water level of stations with water level above 'tol'.
    
    for station in stations:
        relative_level = station.relative_water_level()
        if relative_level is None: 
            continue
        if relative_level > tol: 
            station_over_tol[station] = relative_level

    list_of_stations = []
    for station in station_over_tol: #creates a list of tuples with the station name and its corresponding relative water level.
        list_of_stations.append((station, station_over_tol[station]))

    list_of_stations = sorted_by_key(list_of_stations, 1, reverse=True) #using function given in utils.py to sort the list of tuples in descending order of the relative water level. 

    return list_of_stations

def stations_highest_rel_level(stations, N):
    """Returns a list (of tuples) of N stations with highest relative water level, sorted in descending order. """
    
    # Create list of all stations, relative level (note dictionary not needed)
    
    stations_with_levels = []
    for station in stations: 
        relative_level = station.relative_water_level()

        if relative_level is None: 
            continue
        stations_with_levels.append((station, relative_level)) #use double brackets to append a tuple

    stations_with_levels = sorted_by_key(stations_with_levels, 1, reverse=True) #sorting by descending order of relative water levels

    return stations_with_levels[:N] #returns first N elements of list
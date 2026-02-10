# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT
"""This module contains a collection of functions related to
geographical data.

"""

from .utils import sorted_by_key  # noqa
from .station import MonitoringStation
from haversine import haversine


def stations_by_distance(stations, p):
    """Given a list of station objects and a set of coordinates, returns a list of (station,distance) tuples
    where distance is the distance from the set of coordinates. Ordered by distance."""

    station_distance_list = []

    for i in stations:
        #calculate distance to p for each station using haversine formula and add to list

        station_name = i.name
        station_coord = i.coord
        
        distance = haversine(station_coord,p)
        station_distance_list.append((station_name,distance))

    #sort list of (station,distance) tuples by distance to p
    station_distance_list = sorted_by_key(station_distance_list,1)

    return station_distance_list


def stations_within_radius(stations, centre, r):
    """
    Returns list of all stations (as MonitoringStation objects) within a particular radius of a set of geographic coordinates.
    
    :param stations: list of MonitoringStation objects
    :param centre: geographic coordinates (tuple)
    :param r: radius
    """

    stations_within_radius_out = []
    
    for station in stations:
        #find distance for all stations, add station to output list if within specified distance

        distance = haversine(station.coord,centre)
        if distance < r:
            stations_within_radius_out.append(station)
    
    return stations_within_radius_out


def rivers_with_station(stations):
    """
    Returns a set of all rivers with a monitoring station in a list of MonitoringStation objects with no duplicates
    
    :param stations: list of MonitoringStation objects
    """

    return {station.river for station in stations}


def stations_by_river(stations):
    """
    Returns a dictionary that maps river names (the key) to a list of station objects on a particular river
    
    :param stations: list of MonitoringStation objects
    """

    #create output dictionary
    stations_by_river_out = {}

    for station in stations:
        #check the river of each station to see if it is in the dictionary, if so, add name of station to corresponding list, if not, add river and station name.

        river = station.river
        if river in stations_by_river_out:
            stations_by_river_out[river].append(station.name)
        else:
            stations_by_river_out[river] = [station.name]

    return stations_by_river_out

def rivers_by_station_number(stations, N):
    """Returns a list of N tuples with river names and greatest number of stations located on the river, sorted by the number of stations on the river.
    note: stations is a list of MonitoringStation objects, N may be exceeded if there are more than N rivers with the same number of stations."""

    station_count = {} #create a dictionary to store the count of stations for each river
    for station in stations:
        river = station.river
        if river in station_count:
            station_count[river] += 1 #increases the value assigned to the key of the river's name if the river is already in the dictionary
        else:
            station_count[river] = 1

    list_of_rivers = []
    for river in station_count: #creates a list of tuples with the river name and the number of stations.
        list_of_rivers.append((river, station_count[river]))

    list_of_rivers = sorted_by_key(list_of_rivers, 1, reverse=True) #using function given in utils.py to sort the list of tuples by the number of stations in descending order. 

    #list_of_rivers.sort(key=lambda num: num[1], reverse=True) #another method of sorting

    final_list = []
    for river in list_of_rivers: #creates a list of tuples with the river name and the number of stations for the top N rivers, including any repeats if there are more than N rivers with the same number of stations as the Nth river.
        if len(final_list) < N:
            final_list.append(river)
        elif river[1] == final_list[-1][1]: #checks if the number of stations for the current river is equal to the number of stations [1] for the last river [-1].
            final_list.append(river)
        else:
            break

    return final_list
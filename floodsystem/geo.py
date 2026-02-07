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
        station_name = i.name
        station_coord = i.coord
        distance = haversine(station_coord,p)
        station_distance_list.append((station_name,distance))

    station_distance_list = sorted_by_key(station_distance_list,1)

    return station_distance_list

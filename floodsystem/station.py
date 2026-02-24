# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT
"""This module provides a model for a monitoring station, and tools
for manipulating/modifying station data

"""


class MonitoringStation:
    """This class represents a river level monitoring station"""

    def __init__(self, station_id, measure_id, label, coord, typical_range,
                 river, town):
        """Create a monitoring station."""

        self.station_id = station_id
        self.measure_id = measure_id

        # Handle case of erroneous data where data system returns
        # '[label, label]' rather than 'label'
        self.name = label
        if isinstance(label, list):
            self.name = label[0]

        self.coord = coord
        self.typical_range = typical_range
        self.river = river
        self.town = town

        self.latest_level = None #float value assigned in stationdata submodule

    def __repr__(self):
        d = "Station name:     {}\n".format(self.name)
        d += "   id:            {}\n".format(self.station_id)
        d += "   measure id:    {}\n".format(self.measure_id)
        d += "   coordinate:    {}\n".format(self.coord)
        d += "   town:          {}\n".format(self.town)
        d += "   river:         {}\n".format(self.river)
        d += "   typical range: {}".format(self.typical_range)
        return d
    
    def typical_range_consistent(self):
         #checking if the data exists in self.typical_range
         if self.typical_range is None: 
              return False
         elif self.typical_range[0] is None or self.typical_range[1] is None:
            return False
         elif self.typical_range[0] > self.typical_range[1]:
              return False
         else: 
              return True
         
    def relative_water_level(self):
        """Return the latest water level as a fraction of the typical range."""
        # For not available or inconsistent data
        if self.latest_level is None:
            return None

        # Uses function from Task 1F to test for inconsistency (if typical range is None, low or high data is missing or high < low).
        if not self.typical_range_consistent():
            return None

        # Calculates relative level, equals 0.0 at low (when latest = low), and 1.0 at high (when latest = high)
        return (self.latest_level - self.typical_range[0]) / (self.typical_range[1] - self.typical_range[0])

def inconsistent_typical_range_stations(stations):
    #making list of station objects with inconsistent typical range data.
    inconsistent_stations = []
    for station in stations: 
          if station.typical_range_consistent() is False: 
               inconsistent_stations.append(station)
        
    return inconsistent_stations

# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT
"""Unit test for the station module"""

from floodsystem.station import MonitoringStation
from floodsystem.station import MonitoringStation
from floodsystem.station import inconsistent_typical_range_stations


def test_create_monitoring_station():

    # Create a station
    s_id = "test-s-id"
    m_id = "test-m-id"
    label = "some station"
    coord = (-2.0, 4.0)
    trange = (-2.3, 3.4445)
    river = "River X"
    town = "My Town"
    s = MonitoringStation(s_id, m_id, label, coord, trange, river, town)

    assert s.station_id == s_id
    assert s.measure_id == m_id
    assert s.name == label
    assert s.coord == coord
    assert s.typical_range == trange
    assert s.river == river
    assert s.town == town

def test_typical_range_consistent():
    #test data
    s1 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.3, 1.5), "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (2.0, 1.0), "test_river", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), None, "test_river", "test_town")

    #testing range data for: low < high, low > high or None
    assert s1.typical_range_consistent() is True
    assert s2.typical_range_consistent() is False
    assert s3.typical_range_consistent() is False

def test_inconsistent_typical_range_stations():
    # Make a mix of consistent + inconsistent stations
    s1 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.3, 1.5), "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (2.0, 1.0), "test_river", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), None, "test_river", "test_town")

    test_list = [s1, s2, s3]

    result = inconsistent_typical_range_stations(test_list)

    assert result == [s2, s3]
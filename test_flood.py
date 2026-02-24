"""Unit test for the flood module"""

from floodsystem.flood import stations_level_over_threshold
from floodsystem.flood import stations_highest_rel_level

from floodsystem.station import MonitoringStation

def test_relative_water_level():


    #test data
    s1 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.4, 1.6), "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (2.0, 1.0), "test_river", "test_town") #inconsistent values (low > high)
    s3 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), None, "test_river", "test_town") #no typical range
    s4 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.5, 5.5), "test_river", "test_town")

    # latest levels
    s1.latest_level = 1.0   
    s2.latest_level = 1.5 
    s3.latest_level = 1.5   
    s4.latest_level = None  

    assert s1.relative_water_level() == 0.5
    assert s2.relative_water_level() is None #inconsistent range
    assert s3.relative_water_level() is None #no range
    assert s4.relative_water_level() is None #no latest level
    

def test_stations_level_over_threshold():


    #station data, with rel = latest - low / high - low

    s1 = MonitoringStation("test_s_id", "test_m_id", "Station A", (0, 0), (0.0, 2.0), "test_river", "test_town") #rel = 1.5, above threshold
    s2 = MonitoringStation("test_s_id", "test_m_id", "Station B", (0, 0), (0.5, 2.5), "test_river", "test_town") #rel = 0.75, below threshold
    s3 = MonitoringStation("test_s_id", "test_m_id", "Station C", (0, 0), (0.0, 0.5), "test_river", "test_town") #rel = 1.0, on threshold
    s4 = MonitoringStation("test_s_id", "test_m_id", "Station D", (0, 0), (2.0, None), "test_river", "test_town") #rel = None
    s5 = MonitoringStation("test_s_id", "test_m_id", "Station E", (0, 0), (0.5, 1.0), "test_river", "test_town") #no latest level
    s6 = MonitoringStation("test_s_id", "test_m_id", "Station F", (0, 0), (2.5, 4.5), "test_river", "test_town") #rel = 3.25
    s7 = MonitoringStation("test_s_id", "test_m_id", "Station G", (0, 0), (1.0, 0.5), "test_river", "test_town") #inconsistent data (low > high)

    test_list = [s1,s2,s3,s4,s5, s6, s7]

    #setting latest levels for test data: 
    s1.latest_level = 3.0
    s2.latest_level = 2.0
    s3.latest_level = 0.5
    s4.latest_level = 10.0
    s5.latest_level = None
    s6.latest_level = 9.0
    s7.latest_level = 5.0

    #set threshold
    tol = 1.0

    # Expect only Station A (1.5) and station F (3.25), arranged in descending order
    expected = [(s6, 3.25), (s1, 1.5)]

    assert stations_level_over_threshold(test_list, tol) == expected

def test_stations_highest_rel_level():


    s1 = MonitoringStation("test_s_id", "test_m_id", "Station A", (0, 0), (0.0, 2.0), "test_river", "test_town") #rel = 1.5
    s2 = MonitoringStation("test_s_id", "test_m_id", "Station B", (0, 0), (0.5, 2.5), "test_river", "test_town") #rel = 0.75
    s3 = MonitoringStation("test_s_id", "test_m_id", "Station C", (0, 0), (0.0, 0.5), "test_river", "test_town") #rel = 1.0
    s4 = MonitoringStation("test_s_id", "test_m_id", "Station D", (0, 0), (2.0, None), "test_river", "test_town") #rel = None
    s5 = MonitoringStation("test_s_id", "test_m_id", "Station E", (0, 0), (0.5, 1.0), "test_river", "test_town") #no latest level
    s6 = MonitoringStation("test_s_id", "test_m_id", "Station F", (0, 0), (2.5, 4.5), "test_river", "test_town") #rel = 3.25
    s7 = MonitoringStation("test_s_id", "test_m_id", "Station G", (0, 0), (1.0, 0.5), "test_river", "test_town") #inconsistent data (low > high)

    #latest levels
    s1.latest_level = 3.0
    s2.latest_level = 2.0
    s3.latest_level = 0.5
    s4.latest_level = 10.0
    s5.latest_level = None
    s6.latest_level = 9.0
    s7.latest_level = 5.0

    test_list = [s1,s2,s3,s4,s5, s6, s7]

    result1 = stations_highest_rel_level(test_list, 3)

    # Highest 3: F (3.25), A (1.5), C (1.0)
    expected1 = [(s6, 3.25), (s1, 1.5), (s3, 1.0)]
    assert result1 == expected1

    result2 = stations_highest_rel_level(test_list, 6) #asking for more stations than there are that have relative level data
    # Highest '6': F (3.25), A (1.5), C (1.0), B (0.75)
    expected2 = [(s6, 3.25), (s1, 1.5), (s3, 1.0), (s2, 0.75)]
    assert result2 == expected2

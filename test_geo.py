"""Unit test for the geo module"""

from floodsystem.geo import stations_by_distance 
from floodsystem.geo import stations_within_radius
from floodsystem.geo import rivers_with_station
from floodsystem.geo import stations_by_river
from floodsystem.geo import rivers_by_station_number


from floodsystem.station import MonitoringStation

def test_stations_by_distance():

    #test data
    coord = (52.2053, 0.1218)
    s1 = MonitoringStation("test_s_id", "test_m_id", "Bourton Dickler", (51.874767, -1.740083), "test_trange", "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "Surfleet Sluice", (52.845991, -0.100848), "test_trange", "test_river", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "Gaw Bridge", (50.976043, -2.793549), "test_trange", "test_river", "test_town")
    s4 = MonitoringStation("test_s_id", "test_m_id", "Hemingford", (52.323618, -0.101287), "test_trange", "test_river", "test_town")
    s5 = MonitoringStation("test_s_id", "test_m_id", "Swindon", (52.51274, -2.205945), "test_trange", "test_river", "test_town")
    test_list = [s1,s2,s3,s4,s5]

    expected = [('Hemingford', 20.089233515210974), ('Surfleet Sluice', 72.81650441006931), ('Bourton Dickler', 132.5410306597496), ('Swindon', 161.7194149358198), ('Gaw Bridge', 243.37456716557446)]

    assert stations_by_distance(test_list,coord) == expected

def test_stations_within_radius():
    
    #test data
    coord = (52.2053, 0.1218)
    radius = 100
    s1 = MonitoringStation("test_s_id", "test_m_id", "Bourton Dickler", (51.874767, -1.740083), "test_trange", "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "Surfleet Sluice", (52.845991, -0.100848), "test_trange", "test_river", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "Gaw Bridge", (50.976043, -2.793549), "test_trange", "test_river", "test_town")
    s4 = MonitoringStation("test_s_id", "test_m_id", "Hemingford", (52.323618, -0.101287), "test_trange", "test_river", "test_town")
    s5 = MonitoringStation("test_s_id", "test_m_id", "Swindon", (52.51274, -2.205945), "test_trange", "test_river", "test_town")
    test_list = [s1,s2,s3,s4,s5]

    result = stations_within_radius(test_list,coord,radius)

    assert len(result) == 2
    assert [station.name for station in result] == ['Surfleet Sluice', 'Hemingford']

def test_rivers_with_station():

    #test data
    s1 = MonitoringStation("test_s_id", "test_m_id", "Bourton Dickler", (51.874767, -1.740083), "test_trange", "test_river1", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "Surfleet Sluice", (52.845991, -0.100848), "test_trange", "test_river2", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "Gaw Bridge", (50.976043, -2.793549), "test_trange", "test_river3", "test_town")
    s4 = MonitoringStation("test_s_id", "test_m_id", "Hemingford", (52.323618, -0.101287), "test_trange", "test_river3", "test_town")
    s5 = MonitoringStation("test_s_id", "test_m_id", "Swindon", (52.51274, -2.205945), "test_trange", "test_river2", "test_town")
    test_list = [s1,s2,s3,s4,s5]

    result = rivers_with_station(test_list)

    assert len(result) == 3
    assert result == {'test_river1','test_river2','test_river3'}

def test_stations_by_river():

    #test data
    s1 = MonitoringStation("test_s_id", "test_m_id", "Bourton Dickler", (51.874767, -1.740083), "test_trange", "test_river1", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "Surfleet Sluice", (52.845991, -0.100848), "test_trange", "test_river2", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "Gaw Bridge", (50.976043, -2.793549), "test_trange", "test_river3", "test_town")
    s4 = MonitoringStation("test_s_id", "test_m_id", "Hemingford", (52.323618, -0.101287), "test_trange", "test_river3", "test_town")
    s5 = MonitoringStation("test_s_id", "test_m_id", "Swindon", (52.51274, -2.205945), "test_trange", "test_river2", "test_town")
    test_list = [s1,s2,s3,s4,s5]

    result = stations_by_river(test_list)

    assert len(result) == 3
    assert result['test_river1'] == ['Bourton Dickler']
    assert result['test_river2'] == ['Surfleet Sluice','Swindon']
    assert result['test_river3'] == ['Gaw Bridge','Hemingford']

def test_rivers_by_station_number():
    #test data 
    s1 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River A", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River B", "test_town")
    s3 = MonitoringStation("test_s_id", "test_m_id", "test_name",(0.0, 0.0), (0.0, 1.0), "River C", "test_town")
    s4 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River A", "test_town")
    s5 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River B", "test_town")
    s6 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River B", "test_town")
    s7 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.0, 1.0), "River C", "test_town")

    test_list = [s1, s2, s3, s4, s5, s6, s7]

    result = rivers_by_station_number(test_list, 2)
    assert result == [("River B", 3), ("River A", 2), ("River C", 2)]
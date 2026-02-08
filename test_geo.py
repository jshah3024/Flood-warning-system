"""Unit test for the geo module"""

from floodsystem.geo import stations_by_distance
from floodsystem.station import MonitoringStation

def test_stations_by_distance():

    #test data
    coord = (52.2053, 0.1218)
    s1 = MonitoringStation("Bourton Dickler", "test_m_id", "test_label", (51.874767, -1.740083), "test_trange", "test_river", "test_town")
    s2 = MonitoringStation("Surfleet Sluice", "test_m_id", "test_label", (52.845991, -0.100848), "test_trange", "test_river", "test_town")
    s3 = MonitoringStation("Gaw Bridge", "test_m_id", "test_label", (50.976043, -2.793549), "test_trange", "test_river", "test_town")
    s4 = MonitoringStation("Hemingford", "test_m_id", "test_label", (52.323618, -0.101287), "test_trange", "test_river", "test_town")
    s5 = MonitoringStation("Swindon", "test_m_id", "test_label", (52.51274, -2.205945), "test_trange", "test_river", "test_town")
    test_list = [s1,s2,s3,s4,s5]

    expected = [('Hemingford', 20.089233515210974), ('Surfleet Sluice', 72.81650441006931), ('Bourton Dickler', 132.5410306597496), ('Swindon', 161.7194149358198), ('Gaw Bridge', 243.37456716557446)]

    assert stations_by_distance(test_list,coord) == expected
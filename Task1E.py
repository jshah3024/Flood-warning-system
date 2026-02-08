from floodsystem.geo import rivers_by_station_number
from floodsystem.stationdata import build_station_list


def run():
    """Requirements for Task 1E"""

    # Print the N rivers with the greatest number of monitoring stations, sorted by the number of stations (list may be greater than N if there are rivers with equal monitoring stations as the Nth river). 

    N = 9
    stations = build_station_list()
    print(rivers_by_station_number(stations, N))

if __name__ == "__main__":
    print("*** Task 1E: CUED Part IA Flood Warning System ***")
    run()

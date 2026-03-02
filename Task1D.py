from floodsystem.stationdata import build_station_list
from floodsystem.geo import rivers_with_station
from floodsystem.geo import stations_by_river

def run():
    """
    Requirements for Task 1D
    """
    #define variables
    stations = build_station_list()
    rivers_with_station_list = list(rivers_with_station(stations))
    stations_by_river_dict = stations_by_river(stations)
    rivers_to_test = ['River Aire','River Cam','River Thames']
    
    rivers_with_station_list.sort()

    #fulfill first bullet point requirement
    print(len(rivers_with_station_list),"stations. First 10 -",rivers_with_station_list[:10])

    #fulfill second bullet point requirement
    for river in rivers_to_test:
        stations_on_river = stations_by_river_dict[river]
        print(river)
        print(sorted(station.name for station in stations_on_river))
    

if __name__ == "__main__":
    print("*** Task 1D: CUED Part IA Flood Warning System ***")
    run()

from floodsystem.stationdata import build_station_list
from floodsystem.station import inconsistent_typical_range_stations

def run():
    """Requirements for Task 1F"""

    # Print the names of all stations with inconsistent typical range data in alphabetical order. 

    stations = build_station_list()

    #make list of station objects with inconsistent data
    inconsistent_stations = inconsistent_typical_range_stations(stations)

    #find station names and sort the above
    list_of_stations = []
    for each_station in inconsistent_stations: 
        list_of_stations.append(each_station.name)

    list_of_stations.sort() #alphabetically sort

    print(list_of_stations)

if __name__ == "__main__":
    print("*** Task 1F: CUED Part IA Flood Warning System ***")
    run()

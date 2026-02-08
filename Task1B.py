from floodsystem.stationdata import build_station_list
from floodsystem.geo import stations_by_distance
from floodsystem.utils import sorted_by_key

def run():
    """
    Requirements for Task 1B
    """
    
    #define variables
    stations = build_station_list()
    test_coords = (52.2053, 0.1218)
    sorted_stations = stations_by_distance(stations,test_coords)
    nearest = []
    farthest = []

    #need to iterate through all stations to find relevant town names
    for station in stations:

        #check if station is one of the 10 nearest
        for check in sorted_stations[:10]:
            if station.name == check[0]:

                #if so, append to nearest 
                nearest.append((station.name, station.town, check[1]))
        
        #check if station is one of the 10 farthest
        for check in sorted_stations[-10:]:
            if station.name == check[0]:

                #if so, append to farthest
                farthest.append((station.name, station.town, check[1]))

    #sort nearest and farthest by distance (smallest first)
    nearest = sorted_by_key(nearest,2)
    farthest = sorted_by_key(farthest,2)

    #display nearest and farthest
    print("Nearest 10 stations:", nearest)
    print("Farthest 10 stations:", farthest)

def test():
    stations = build_station_list()[:5]
    print(stations)
    sorted_stations = stations_by_distance(stations,(52.2053, 0.1218))
    print(sorted_stations)


if __name__ == "__main__":
    print("*** Task 1B: CUED Part IA Flood Warning System ***")
    test()
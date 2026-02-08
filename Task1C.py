from floodsystem.stationdata import build_station_list
from floodsystem.geo import stations_within_radius

def run():
    """
    Requirements for Task 1C
    """
    #define variables
    stations = build_station_list()
    coords = (52.2053, 0.1218)
    radius = 10

    #use stations_within_radius function from geo
    stations_in_radius = stations_within_radius(stations,coords,radius)
    
    #extract and sort names of stations into new list
    name_list = [station.name for station in stations_in_radius]
    name_list.sort()

    print(name_list)

if __name__ == "__main__":
    print("*** Task 1C: CUED Part IA Flood Warning System ***")
    run()
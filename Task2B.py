from floodsystem.stationdata import build_station_list, update_water_levels
from floodsystem.flood import stations_level_over_threshold


def run():
    """Requirements for Task 2B"""
    # Build list of stations
    stations = build_station_list()

    # Update water levels
    update_water_levels(stations)

    # Use function in flood.py to create list of tuples of stations with relative water level over 0.8
    
    over_tol_stations = stations_level_over_threshold(stations, 0.8)

    for each_station, each_level in over_tol_stations: 
        print(each_station.name, each_level)

if __name__ == "__main__":
    print("*** Task 2B: CUED Part IA Flood Warning System ***")
    run()
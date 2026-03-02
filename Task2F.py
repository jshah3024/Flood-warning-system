from floodsystem.stationdata import build_station_list, update_water_levels
from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.flood import stations_highest_rel_level
from floodsystem.plot import plot_water_level_with_fit
import datetime
import matplotlib.pyplot as plt

def run():
    """Requirements for Task 2F"""

    #define variables
    n_stations = 5
    poly_order = 4
    n_days = 2
    stations = build_station_list()
    update_water_levels(stations)

    #find n stations with highest relative water level
    highest_stations = stations_highest_rel_level(stations, n_stations)

    #plot level data and best fit polynomial for each of these stations
    for station, rel_level in highest_stations:
        
        dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=n_days))
        
        if not dates or not levels:
            continue
        plot_water_level_with_fit(station, dates, levels,poly_order)
        plt.show()


if __name__ == "__main__":
    print("*** Task 2F: CUED Part IA Flood Warning System ***")
    run()
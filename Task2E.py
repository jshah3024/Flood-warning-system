from floodsystem.plot import plot_water_levels
from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.flood import stations_highest_rel_level
from floodsystem.stationdata import build_station_list, update_water_levels
import matplotlib.pyplot as plt
import datetime

def run():
    """Requirements for Task 2E"""

    #Using task 2C, finds the 5 stations where the current relative water level is the highest 
    N = 5
    stations = build_station_list()
    update_water_levels(stations)
    highest_stations = stations_highest_rel_level(stations, N)

    #like task 2D, takes each station, finds the levels over the last 10 days. Instead of printing, it feeds this into the plot module.
    for station, rel_level in highest_stations: #unpacking tuple so it is a station object with measure.id 
        dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=10))
        print(type(dates[0]), dates[0])
        if not dates or not levels:
            continue
        plot_water_levels(station, dates, levels)
        plt.show()
    
    


if __name__ == "__main__":
    print("*** Task 2E: CUED Part IA Flood Warning System ***")
    run()
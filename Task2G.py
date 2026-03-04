from floodsystem.stationdata import build_station_list, update_water_levels
from floodsystem.geo import stations_within_radius, rivers_with_station, stations_by_river
from floodsystem.flood import stations_level_over_threshold
from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.analysis import polyfit
from floodsystem.plot import plot_water_level_with_fit
from floodsystem.utils import sorted_by_key
import datetime
import numpy as np
import matplotlib.dates as mdates


def run():
    """Requirements for Task 2G"""

    #define global variables 
    global stations
    stations = build_station_list()

    print("Stations Retrieved")

    update_water_levels(stations)

    print("Water levels updated")
    
    global rivers_to_stations_dictionary
    rivers_to_stations_dictionary = stations_by_river(stations)

    ("Rivers to Stations dictionary created")

    #local variables
    town_directory = stations_by_town(stations)
    no_of_towns = len(town_directory)
    
    ### Tuning parameters
    relevance_radius=10 #radius around town centre where other stations are included in the risk calculation
    include_stations_on_rivers = True #True -> all stations on rivers passing through town are included in risk calculation
    n_days = 2 #No. of days over which data is taken for curve fitting
    poly_order = 4 #Order of polynomial used for curve fitting
    ###

    ### Control parameters
    do_all_towns = False #set whether to stop after a number of towns have been evaluated
    no_to_evaluate = 3 #set stop value
    ###

    print(f"Towns to evaluate: {no_of_towns}")

    town_weight_sum_list = []
    town_counter = 0
    
    #calculate risk weight for each town
    for each_town in town_directory:
        town_stations = town_directory[each_town]
        weight_sum = 0
        
        relevant_stations = find_relevant_stations(town_stations,relevance_radius,include_stations_on_rivers)
        
        n_total = len(relevant_stations)
        #find number of relevant stations above each threshold value
        n_above2 = len(stations_level_over_threshold(relevant_stations,2))
        n_above1dot5 = len(stations_level_over_threshold(relevant_stations,1.5))
        n_above1 = len(stations_level_over_threshold(relevant_stations,1))

        #add contributions to risk weight of each threshold band
        weight_sum += 4*(n_above2)/(n_total) + 2*(n_above1dot5-n_above2)/(n_total) + (n_above1-n_above1dot5)/n_total

        #find number of stations where level is increasing
        increasing_counter = 0 
        for each_station in relevant_stations:
            #fetch dates and levels for particular station
            dates, levels = fetch_measure_levels(each_station.measure_id, dt=datetime.timedelta(days=n_days))

            #if level data does not exist, remove station from contribution calculation
            if not dates or not levels:
                n_total -= 1
            else:
                fit_curve, offset = polyfit(dates, levels, poly_order)
                d_fit_curve = np.polyder(fit_curve)
                converted_dates = mdates.date2num(dates)
                if d_fit_curve(converted_dates[-1]-offset) > 0:
                    increasing_counter += 1
        
        #add contributions to risk weight of proportion of stations where level is increasing
        increasing_ratio = increasing_counter/n_total
        if increasing_ratio > 0.65 and increasing_ratio <= 0.85:
            weight_sum += increasing_ratio
        elif increasing_ratio >0.85:
            weight_sum += 2 * increasing_ratio

        town_weight_sum_list.append((each_town,weight_sum))

        town_counter += 1

        print(f"Towns evaluated: {town_counter}/{no_of_towns}")

        if not do_all_towns:
            if town_counter == no_to_evaluate:
                break
    
    #uncomment to view weight sums to adjust margins
    #print(town_weight_sum_list)

    town_weight_sum_list_sorted = sorted_by_key(town_weight_sum_list, 1, True)

    town_risk_level_out = {}

    #assign risk level based on risk weight
    for town in town_weight_sum_list_sorted:
        if town[1] < 1.5:
            town_risk_level_out[town[0]] = "Low"
        elif town[1] < 3.0:
            town_risk_level_out[town[0]] = "Moderate"
        elif town[1] < 4.5:
            town_risk_level_out[town[0]] = "High"
        else:
            town_risk_level_out[town[0]] = "Severe"
    
    print(town_risk_level_out)


def stations_by_town(stations):
    """Returns dictionary mapping town to list of monitoring stations in that town"""

    #create output dictionary
    stations_by_town_out = {}

    for station in stations:
        #check the town of each station to see if it is in the dictionary, if so, add name of station to corresponding list, if not, add town and station name.

        town = station.town
        if town in stations_by_town_out:
            stations_by_town_out[town].append(station)
        else:
            stations_by_town_out[town] = [station]

    return stations_by_town_out

def find_relevant_stations(town_stations,radius,incl_rivers=True):
    """takes a list of all of the stations in a town and returns a list of stations on rivers that flow through
      the town and other stations within particular radius"""
    
    #find (approximate) geographic centre of town (straightforward mean good enough for small distances involved)
    #!! need to adapt this to discard outliers
    coords = []
    for town_station in town_stations:
        coords.append((town_station).coord)
    lat_avg = sum(lat for lat, _ in coords) / len(coords)
    lon_avg = sum(lon for _, lon in coords) / len(coords)
    centre = (lat_avg,lon_avg)
    
    #create list of nearby stations within specified radius
    nearby_stations = stations_within_radius(stations, centre, radius)

    #if stations on the rivers through the town are to be included, generate a list of them
    stations_on_rivers = []
    if incl_rivers:
        rivers_through_town = rivers_with_station(town_stations)
        for river in rivers_through_town:
            stations_on_rivers += (rivers_to_stations_dictionary[river])
    
    #create output list of relevant stations (without duplicates)
    relevant_stations_out = nearby_stations
    for station in stations_on_rivers:
        if station not in relevant_stations_out:
            relevant_stations_out.append(station)

    return relevant_stations_out


if __name__ == "__main__":
    print("*** Task 2G: CUED Part IA Flood Warning System ***")
    run()
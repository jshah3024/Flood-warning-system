"""
This module provides functionality for performing mathematical analysis and computation

"""

import numpy as np
import matplotlib.dates as mdates

def polyfit(dates, levels, p):
    """
    Computes a least-squares fit of a polynomial of degree p to water level data
    
    :param dates: List of datetime objects
    :param levels: List of corresponding water levels in metres as float objects
    :param p: degree of polynomial
    """

    #deal with non-existent data
    if not dates or not levels:
        return None, None
    else:
        #convert list of datetime objects to list of floats
        date_floats = mdates.date2num(dates)
        
        d0 = date_floats[0] #shift of time axis (to avoid large round-off errors due to large date_float values)

        # Using shifted x values, find coefficient of best-fit polynomial f(x) of degree p
        p_coeff = np.polyfit(date_floats - d0, levels, p)

        # Convert coefficient into a polynomial that can be evaluated
        poly = np.poly1d(p_coeff)

        return poly, d0
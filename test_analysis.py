from datetime import datetime
import matplotlib.dates as mdates
import numpy as np
from floodsystem.analysis import polyfit


def test_polyfit():

    #test data
    test_dates = [datetime(2022, 1, 1), datetime(2022, 1, 2),datetime(2022, 1, 3), datetime(2022, 1, 4),datetime(2022, 1, 5), datetime(2022, 1, 6),]
    test_levels = [0.6,0.8,1.4,1.2,1.1,1.5]
    test_p = 3

    poly, d0 = polyfit(test_dates,test_levels,test_p)

    #assert outputs are as expected
    assert d0 == mdates.date2num(test_dates[0])
    assert np.allclose(poly.coeffs,[ 0.02962963, -0.25436508,  0.71521164,  0.53253968])
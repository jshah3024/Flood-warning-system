"""Unit test for the plot module"""

from floodsystem.plot import plot_water_levels

from floodsystem.station import MonitoringStation

import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def test_plot_water_levels():

    #test data
    s1 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), (0.5, 1.5), "test_river", "test_town")
    s2 = MonitoringStation("test_s_id", "test_m_id", "test_name", (0.0, 0.0), None, "test_river", "test_town") #inconsistent values (low > high)

    dates = [
        datetime.datetime(2022, 1, 1),
        datetime.datetime(2022, 1, 2),]
    
    levels = [0.6, 1.4]

    #case 1 - typical value lines stored in collections 

    plot_water_levels(s1, dates, levels)
    ax1 = plt.gcf().axes[0]
    assert len(ax1.lines) == 1 # 1 plotted line curve
    assert len(ax1.collections) == 1 #1 plotted (set of 2) typical range horizontal lines
    plt.close()

    # Case 2: no range, so 0 hlines
    plot_water_levels(s2, dates, levels)
    ax2 = plt.gcf().axes[0]
    assert len(ax2.lines) == 1 # 1 plotted line curve
    assert len(ax2.collections) == 0 #no horizontal typical range lines
    plt.close()


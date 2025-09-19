import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    plt.scatter(x, y)

    # Create first line of best fit
    res = linregress(x, y)
    slope = res.slope
    intercept = res.intercept
    
    x_pred = pd.Series(range(1880, 2051))
    y_pred = slope * x_pred + intercept
    
    plt.plot(x_pred, y_pred, 'r', label='Best Fit Line 1880-2013')

    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]
    x_recent = df_recent['Year']
    y_recent = df_recent['CSIRO Adjusted Sea Level']
    
    res_recent = linregress(x_recent, y_recent)
    slope_recent = res_recent.slope
    intercept_recent = res_recent.intercept
    
    x_pred2 = pd.Series(range(2000, 2051))
    y_pred2 = slope_recent * x_pred2 + intercept_recent
    
    plt.plot(x_pred2, y_pred2, 'green', label='Best Fit Line 2000-2013')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
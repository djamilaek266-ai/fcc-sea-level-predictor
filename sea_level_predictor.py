import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', label='Original Data', s=10)

    # 3. Create first line of best fit (using all data)
    # Calculate slope and intercept
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Create a new series of years from 1880 to 2050 to plot the line
    years_all = pd.Series([i for i in range(1880, 2051)])
    # Line equation: y = mx + c
    line_all = res_all.slope * years_all + res_all.intercept
    ax.plot(years_all, line_all, 'r', label='Fits all data (1880-2050)')

    # 4. Create second line of best fit (from year 2000 to latest data)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Create a new series of years from 2000 to 2050
    years_recent = pd.Series([i for i in range(2000, 2051)])
    line_recent = res_recent.slope * years_recent + res_recent.intercept
    ax.plot(years_recent, line_recent, 'green', label='Fits recent data (2000-2050)')

    # 5. Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
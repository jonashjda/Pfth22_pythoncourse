"""
Title: Assignment 4.1 - Custom plotting function
Author: Jonas Hjøllund Davidsen
Date: 21/11-2022

This script plots the average values of given series and saves them as .png files
"""

# Python libraries
import numpy as np # Handling numbers and arrays
import matplotlib.pyplot as plt # Plotting

# Loading the files
series_01 = np.loadtxt(fname='dat/series-01.csv', delimiter=',')
series_02 = np.loadtxt(fname='dat/series-02.csv', delimiter=',')
series_03 = np.loadtxt(fname='dat/series-03.csv', delimiter=',')
series_04 = np.loadtxt(fname='dat/series-04.csv', delimiter=',')

def visualizer(series, filename):
    """Visualizer function which plots the average of a given series document and saves it as a .png

    Args:
        series (numpy array): the series to be plotted
        filename (str): the name to save the plotted figure as
    """
    ave_value = np.mean(series, axis=0) # Calculates the average of a given series
    plt.plot(ave_value) # Plots the average value onto a figure
    plt.savefig(f'figs/{filename}.png') # Saves the figure with the name passed to the function

def main(): # The main function of the script, calls the visualizer()-function 4 timed on different series and with different file names to save the plot as
    visualizer(series_01, 'Series 01 visualization')
    visualizer(series_02, 'Series 02 visualization')
    visualizer(series_03, 'Series 03 visualization')
    visualizer(series_04, 'Series 04 visualization')

if __name__ == "__main__":
    main()
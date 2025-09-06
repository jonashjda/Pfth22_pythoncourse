"""
Title: Assignment 4.2 - Modify Property Figures
Author: Jonas Hjøllund Davidsen
Date: 21/11-2022

This script plots the average values of given series and saves them as .png files
In this script, several additional parameters have been added to the function to allow for customization
of the figure
"""

# Python libraries
import numpy as np # Handling numbers and arrays
import matplotlib.pyplot as plt # Plotting

#Loading the files
series_01 = np.loadtxt(fname='dat/series-01.csv', delimiter=',')
series_02 = np.loadtxt(fname='dat/series-02.csv', delimiter=',')
series_03 = np.loadtxt(fname='dat/series-03.csv', delimiter=',')
series_04 = np.loadtxt(fname='dat/series-04.csv', delimiter=',')

def visualizer(series, filename, plotcolor, plotlinewidth, ylabel, xlabel, title):
    """A function which plots the average of the series passed to it with
    the parameters passed

    Args:
        series (numpy array): the series to be plotted
        filename (str): the name to give the saved file
        plotcolor (str): the color of the line
        plotlinewidth (int): the width of the line
        ylabel (str): the label to put on the y-axis of the figure
        xlabel (str): the label to put on the x-axis of the figure
        title (str): the title to give the figure
    """
    ave_value = np.mean(series, axis=0) # Calculates the average of a given series
    plt.ylabel(ylabel) # Sets the y-label according to the argument passed to the function
    plt.xlabel(xlabel)  # Sets the x-label according to the argument passed to the function
    plt.title(title) # Gives the figure a title according to the argument passed to the function
    plt.plot(ave_value, color=plotcolor, linewidth=plotlinewidth) # Plots the average value with the parameters according to the arguments passed to the function
    plt.savefig(f'figs/{filename}.png')

def main(): # The main function of the script, calls visualizer() 4 times with different parameters and on different series
    visualizer(series_01, 'Series 01 visualization2', 'red', 3, 'Y-axis', 'X-axis', 'Series 01')
    visualizer(series_02, 'Series 02 visualization2', 'blue', 4, 'Y-axis', 'X-axis', 'Series 02')
    visualizer(series_03, 'Series 03 visualization2', 'green', 5, 'Y-axis', 'X-axis', 'Series 03')
    visualizer(series_04, 'Series 04 visualization2', 'yellow', 5, 'Y-axis', 'X-axis', 'Series 04')

if __name__ == "__main__":
    main()
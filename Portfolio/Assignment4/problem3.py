"""
Title: Assignment 4.3 - To Stack or not to Stack
Author: Jonas Hjøllund Davidsen
Date: 21/11-2022

This script plots both grouped plots and stacked plots in order to figure out the advantages and disadvantages of both.
"""

# Python libraries
import numpy as np # Handling numbers and arrays
import matplotlib.pyplot as plt # Plotting

# Loads the series
data = np.loadtxt(fname='dat/series-01.csv', delimiter=',')

def groupedPlots(data):
    """Plots 8 rows of the series-file by giving each their own subplot (i.e. grouped plots)

    Args:
        data (numpy array): the series to be plotted
    """
    fig = plt.figure() # Creates an empty figure
    for i in range(8): # For-loop which handles plotting the individual subplots
        axes = fig.add_subplot(2, 4, i+1) # Adds a subplot with a new index on every iteration
        plt.title(f"Row {i + 1}") # Adds a title to the subplot according to the current row in the series
        axes.plot(data[i]) # Plots the row onto the given subplot
    plt.tight_layout() # Corrects the layout of the figure
    plt.savefig('figs/groupedplots.png') # Saves the figure

def stackedPlots(data):
    """Plots the 8 rows onto the same plot

    Args:
        data (numpy array): the series to be plotted
    """
    plt.figure() # Creates an empty figure
    for i in range(8): # For-loop which handles plotting the 8 rows onto the same plot
        plt.plot(data[i + 1])
    plt.title("Stacked rows") # Gives the figure a title
    plt.savefig('figs/stackedplots.png') # Saves the figure

def main(): # The main function of the script, calls each function once on the same file
    groupedPlots(data)
    stackedPlots(data)

if __name__ == "__main__":
    main()
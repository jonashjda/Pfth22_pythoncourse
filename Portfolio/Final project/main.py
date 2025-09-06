"""
Title: My project on GDP and Broadband Speed
Author: Jonas Hjøllund Davidsen
Date: 08/12-2022

This script handles and analyzes data from two csv files containing data about GDPs and Internet Speeds around the world.
Linear regression is used two compare the two factors and to measure the accuracy of the relationship between them.
"""

# Python libraries
import numpy as np # Handling arrays and numbers
import matplotlib.pyplot as plt # Plotting data
from sklearn.model_selection import train_test_split # Data splitting
from sklearn import linear_model # Linear regression
from sklearn.metrics import r2_score # R2-score calculation
# Custom modules for preparing the data
from prepare_data import getCleanDf # Getting clean dfs
from prepare_data import equalizer # Equalizing dfs
from prepare_data import combiner # Combining dfs


def getGdpData(path_gdp, path_ispeed):
    """Gets a clean and equalized df for the GDP-data using the imported functions.
    Starts out by getting the clean dfs and then equalizing the GDP-df to the ispeed-df before returning the GDP-df

    Args:
        path_gdp (str): The path to the csv-file containing GDP-data
        path_ispeed (str): The path to the csv-file containing Internet Speed-Data

    Returns:
        df: The clean df which can be used for data analysis and comparison
    """
    df_initial = getCleanDf(path_gdp, "Country Name", "2021", "GDP")
    df_ispeed = getCleanDf(path_ispeed, "country", "broadband", "Broadband Speed")
    df_equal = equalizer(df_initial, df_ispeed, "Country")
    return df_equal

def getIspeedData(path_ispeed, df_gdp):
    """Gets a clean and equalized df for the ispeed-data using the imported functions.
    Starts out by getting the clean dfs and then equalizing the ispeed-df to the GDP-df before returning the ispeed-df.
    Using equalizer() twice ensures that the two new dfs are equal two each other.

    Args:
        fname_ispeed (str): The path to the csv-file containing Internet Speed-Data
        df_gdp (df): The clean df created by using the previous function

    Returns:
        df: _description_
    """
    df_initial = getCleanDf(path_ispeed, "country", "broadband", "Broadband Speed")
    df_equal = equalizer(df_initial, df_gdp, "Country")
    return df_equal

def combineDfs(df_gdp, df_ispeed):
    """Combines the two dfs using the imported combiner()-function

    Args:
        df_gdp (df): the GDP-df
        df_ispeed (df): the ispeed-df

    Returns:
        df: a combined df
    """
    df = combiner(df_gdp, df_ispeed, "GDP", "Broadband Speed")
    return df

def linearRegression(df_combined):
    """Does linear regression on the combined dataframe

    Args:
        df_combined (df): the combined dataframe to do the linear regression on
    """
    X = df_combined.loc[:, ['GDP', 'Broadband Speed']]
    x = X['GDP'].values.reshape(-1, 1).astype(float)    # Defines the x-variable as the GDP-column turned into floats
    y = X['Broadband Speed'].values.reshape(-1, 1).astype(float)    # Defines the y-variable as the ispeed-column turned into floats

    X_train, X_test, y_train, y_test = train_test_split(    # Seperates the df into testing- and training-sets
        x,
        y, 
        test_size=0.25, 
        random_state=23
        )

    reg = linear_model.LinearRegression()   # Creates a linear regression-model
    reg.fit(X_train, y_train)   # Fits the training-sets onto the model

    y_pred = reg.predict(X_test)    # Creates a predictor to test the accuracy
    acc = r2_score(y_test, y_pred)  # Measures the accuracy as an r2-score
    print(f'[INFO] Accuracy measured as r2: {acc}')

    x, y = x.ravel(), y.ravel()
    m, b = np.polyfit(x, y, 1)
    fig = plt.figure(figsize=(4, 3))    # Creates a figure
    plt.plot(x, y, '.g')    # Plots x and y onto the figure
    plt.plot(x, m * x + b, 'r') # Plots x and y as a linear regression line on the figure
    plt.title("GDP and Broadband Speed")
    plt.xlabel('GDP (US$)')
    plt.ylabel('Broadband Speed (Mb/s)')
    plt.annotate(f"R^2-score: {acc}", (0,1))
    plt.tight_layout()
    plt.savefig("figs/linear_regression.png")

def main(): # The main function of the script
    gdp_path = "dat/gdp_data.csv"
    ispeed_path = "dat/internet_speed_data.csv"
    
    df_gdp = getGdpData(gdp_path, ispeed_path) # Creates a gdp-df
    df_ispeed = getIspeedData(ispeed_path, df_gdp) # Creates an ispeed-df
    df = combineDfs(df_gdp, df_ispeed) # Creates a combined df
    
    print("[INFO] Countries and their GDP:")
    print(df_gdp)
    
    print("[INFO] Countries and their Broadband Speed:")
    print(df_ispeed)
    
    print("[INFO] Countries and their GDP and Broadband Speed:")
    print(df)
    
    linearRegression(df) # Calls the linearRegression()-function with the combined df passed to it
    
if __name__ == "__main__":
    main()
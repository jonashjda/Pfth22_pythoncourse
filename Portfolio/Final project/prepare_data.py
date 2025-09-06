"""
Functions to be used for preparing data
- Getting a file
- Getting a clean dataframe
- Sorting a dataframe
- Equalizing dataframes
- Combining two dataframes

Author: Jonas Hjøllund Davidsen
Date: 08/12-2022
"""

import pandas as pd # Data handling

def getFile(path):
    """Reads the given file as a pandas dataframe

    Args:
        path (str): the path to the file to be read

    Returns:
        df: the csv file converted to a pandas dataframe
    """
    df = pd.read_csv(path)
    return df

def getCleanDf(fname, country_col, old_data_col, new_data_col):
    """Makes a clean dataframe with only the data actually needed

    Args:
        fname (str): path to the file
        country_col (str): the name of the column containing the country names
        old_data_col (str): the name of the column containing the relevant data in the df
        new_data_col (str): the name to give the column containing the data in the returned df

    Returns:
        df: a clean, sorted, and reindexed df
    """
    df = getFile(fname) # Calls getFile() to get a df to work with
    clean_dict = {"Country": df.loc[:, country_col], new_data_col: df.loc[:, old_data_col]} # Creates a dictionary with two columns based on the arguments passed
    clean_df = pd.DataFrame(clean_dict) # Turns the dictionary into a df
    clean_df.dropna(inplace=True) # Drops all the rows containing empty cells
    clean_df.reset_index(inplace=True, drop=True) # Reindexes the df
    return clean_df

def sort(df, sort_by):
    """Sorts a df by the given parameter

    Args:
        df (df): the df to be sorted
        sort_by (str): what the df needs to be sorted by

    Returns:
        df: a sorted df
    """
    df.sort_values(by=[sort_by], inplace=True)
    df.reset_index(inplace=True, drop=True) # Reindexes the df
    return df

def equalizer(to_equalize, equalize_with, country_col):
    """Equalizes one df to another, i.e., gets rid of all the rows in 'to_equalize' which have country names that don't appear in 'equalize_with'
    Does this by creating a new df and iterating over the df passed as 'to_equalize'. If the country name of the current iteration
    exists in the country column of 'equalize_with', the row corresponding to the current iteration is added to the newly
    created df. If not, 'continue' is used to skip to the next iteration. Then, the df is sorted and returned.

    This makes the data comparable as two dfs containing different countries are difficult to compare.
    
    Args:
        to_equalize (df): the df which needs to be equalized
        equalize_with (df): the df to use as a reference for equalizing
        list_name (str): the name of the column containing the country names in both dfs (is the same for both since the df has already been cleaned using getCleanDf())

    Returns:
        df: the equalized and sorted df
    """
    new_df = pd.DataFrame() # Creates a new df
    for index, item in enumerate(to_equalize.loc[:,country_col]):
        if item in list(equalize_with.loc[:,country_col]):
            new_df = pd.concat([new_df, to_equalize.loc[index].to_frame().T],ignore_index=True)
        else:
            continue
    
    sort(new_df, country_col) # Sorts and reindexes the new df by the country names, i.e. sorted alphabetically by country.

    return new_df

def combiner(df1, df2, df1_datacol, df2_datacol):
    """Combines two dataframes into one by creating a dictionary with 3 columns with names corresponding to the arugments passed
    to the function by using the data from the dataframes passed to the function

    Args:
        df1 (df): One of the dfs to be combined
        df2 (df): The other of the dfs to be combined
        df1_datacol (str): The name of the column containing 'actual data', i.e., not country names, in df1
        df2_datacol (str): The name of the column containing 'actual data', i.e., not country names, in df2

    Returns:
        df: a combined df with 3 columns
    """
    gdp_clean_dict = {"Country": df1.loc[:, "Country"], df1_datacol: df1.loc[:, df1_datacol], df2_datacol: df2.loc[:, df2_datacol]}
    df_combined = pd.DataFrame(gdp_clean_dict)
    return df_combined
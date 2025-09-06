import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def getFile(fname):
    df = pd.read_csv(fname)
    return df

def getCleanDf(fname, country_col, old_data_col, new_data_col):
    df = getFile(fname)
    clean_dict = {"Country": df.loc[:, country_col], new_data_col: df.loc[:, old_data_col]}
    clean_df = pd.DataFrame(clean_dict)
    clean_df.dropna(inplace=True)
    clean_df.reset_index(inplace=True, drop=True)
    return clean_df

def sort(df, sort_by):
    df.sort_values(by=[sort_by], inplace=True)
    df.reset_index(inplace=True, drop=True) 
    return df

def equalizer(to_equalize, equalize_with, list_name):
    new_df = pd.DataFrame()
    for index, item in enumerate(to_equalize.loc[:,list_name]):
        if item in list(equalize_with.loc[:,list_name]):
            new_df = pd.concat([new_df, to_equalize.loc[index].to_frame().T],ignore_index=True)
        else:
            continue
    
    sort(new_df, list_name)

    return new_df

def combiner(df1, df2, df1_datacol, df2_datacol):
    gdp_clean_dict = {"Country": df1.loc[:, "Country"], df1_datacol: df1.loc[:, df1_datacol], df2_datacol: df2.loc[:, df2_datacol]}
    df_combined = pd.DataFrame(gdp_clean_dict)
    return df_combined

def df_to_list(df, axis):
    df_list = list(df.loc[:,axis])
    return df_list
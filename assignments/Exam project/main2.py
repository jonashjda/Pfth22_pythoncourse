import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def cleaner(fname, country_col, old_data_col, new_data_col):
    clean_dict = {"Country": fname.loc[:, country_col], new_data_col: fname.loc[:, old_data_col]}
    clean_df = pd.DataFrame(clean_dict)
    clean_df.dropna(inplace=True)
    clean_df.reset_index(inplace=True, drop=True)
    return clean_df

def equalizer(to_equalize, equalize_with, list_name):
    num = 0
    new_df = pd.DataFrame()
    for index, item in enumerate(to_equalize.loc[:,list_name]):
        if item in list(equalize_with.loc[:,list_name]):
            new_df = pd.concat([new_df, to_equalize.loc[index].to_frame().T],ignore_index=True)
        else:
            continue
        num += 1
    
    new_df.sort_values(by=[list_name], inplace=True)
    new_df.reset_index(inplace=True, drop=True) 

    return new_df


def combiner(df1, df2):
    gdp_clean_dict = {"Country": df1.loc[:, "Country"], "GDP": df1.loc[:, "GDP"], "Broadband Speed": df2.loc[:, "Broadband Speed"]}
    df_combined = pd.DataFrame(gdp_clean_dict)
    return df_combined

def df_to_list(df, axis):
    df_list = list(df.loc[:,axis])
    return df_list

def sort(df, sort_by):
    df.sort_values(by=[sort_by], inplace=True)
    df.reset_index(inplace=True, drop=True) 
    return df

def difference(df1, df2, df1_col, df2_col):
    df1_sorted = sort(df1, df1_col)
    df2_sorted = sort(df2, df2_col)
    df1_list = df_to_list(df1_sorted, "Country")
    df2_list = df_to_list(df2_sorted, "Country")
    
    return list(set(df1_list).difference(set(df2_list)))

def scatter_plot_trendline(data, data_axis1, data_axis2):
    data1_list = df_to_list(data, data_axis1)
    data2_list = df_to_list(data, data_axis2)
    x = np.array(data1_list)
    y = np.array(data2_list)

    plt.scatter(x, y)

    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    plt.plot(x, p(x))

    plt.xlabel(data_axis1)
    plt.ylabel(data_axis2)
    plt.title("Scatter plot")
    plt.tight_layout()
    
    plt.savefig('scatterplot.png')
    return 


def main():
    gdp_data_raw = pd.read_csv("gdp_data.csv")
    ispeed_data_raw = pd.read_csv("internet_speed_data.csv")

    gdp_clean = cleaner(gdp_data_raw, "Country Name", "2021", "GDP")
    ispeed_clean = cleaner(ispeed_data_raw, "country", "broadband", "Broadband Speed")

    df_gdp = equalizer(gdp_clean, ispeed_clean, "Country")
    df_ispeed = equalizer(ispeed_clean, df_gdp, "Country")
    df_combined = combiner(df_gdp, df_ispeed)

    # print("GDP by country:")
    # print(df_gdp)

    # print("Broadband speed by country:")
    # print(df_ispeed)

    # print("Broadband speed and gdp by country:")
    # print(df_combined)

    # print("Sorted by GDP:")
    # print(sort(df_combined, "GDP"))

    # print("Sorted by Broadband Speed:")
    # print(sort(df_combined, "Broadband Speed"))

    # print("The difference between the two lists of country names when sorted by either gdp or broadband speed:")
    # print(difference(df_gdp, df_ispeed, "GDP", "Broadband Speed"))

    scatter_plot_trendline(df_combined, "GDP", "Broadband Speed")

if __name__ == "__main__":
    main()
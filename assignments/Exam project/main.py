import pandas as pd

df_gdp_dirty = pd.read_csv("gdp_data.csv")
df_ispeed_dirty = pd.read_csv("internet_speed_data.csv")


def gdp_cleaner(fname):
    gdp_clean_dict = {"Country": fname.loc[:, "Country Name"], "GDP": fname.loc[:, "2021"]}
    gdp_clean_df = pd.DataFrame(gdp_clean_dict)
    return gdp_clean_df


def ispeed_cleaner(fname):
    ispeed_clean_dict = {"Country": fname.loc[:, "country"], "Broadband Speed": fname.loc[:, "broadband"]}
    ispeed_clean_df = pd.DataFrame(ispeed_clean_dict)
    return ispeed_clean_df


def equalizer(to_equalize, equalize_with):
    how_many = 0
    new_list = dict()
    new_df = pd.DataFrame(new_list)
    num = 0

    for i in list(to_equalize.loc[:, "Country"]):
        if i in list(equalize_with.loc[:, "Country"]):
            # print(i)
            how_many += 1
            new_df = pd.concat([new_df, to_equalize.loc[num].to_frame().T],ignore_index=True)
        else:
            continue
        num += 1

    # print(how_many)



    # for row in to_equalize.itertuples():
    #     does_contain = equalize_with['Country'].str.contains(row[1])
    #     for i in does_contain:
    #         if i == True:
    #             how_many += 1
    #             new_df = pd.concat([new_df, to_equalize.loc[num].to_frame().T],ignore_index=True)
    #         else:
    #             continue
    #     num += 1
    
    return new_df


def sortAndReindex(fname):
    fname.sort_values(by=["Country"], inplace=True)
    fname.reset_index(inplace=True, drop=True)  
    
    return fname

def main():
    df_gdp = gdp_cleaner(df_gdp_dirty)
    df_ispeed = ispeed_cleaner(df_ispeed_dirty)

    equal_gdp = equalizer(df_gdp, df_ispeed)
    equal_ispeed = equalizer(df_ispeed, equal_gdp)
    equal_gdp = equalizer(equal_gdp, equal_ispeed)
    equal_ispeed = equalizer(equal_ispeed, equal_gdp)

    print(equal_gdp)
    print(equal_ispeed)

    sorted_gdp = sortAndReindex(equal_gdp)
    sorted_ispeed = sortAndReindex(equal_ispeed)

    # print(sorted_gdp)
    # print(sorted_ispeed)

    gdp_list = list(sorted_gdp.loc[:, "Country"])
    # print(len(gdp_list))

    ispeed_list = list(sorted_ispeed.loc[:, "Country"])
    # print(len(gdp_list))


if __name__ == "__main__":
    main()
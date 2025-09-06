import pandas as pd

df_gdp_dirty = pd.read_csv("gdp_data.csv")
df_ispeed_dirty = pd.read_csv("internet_speed_data.csv")


"""OLD DF EQUALIZER
"""
num = 0
new_df = pd.DataFrame()
for index, item in enumerate(df_gdp_dirty.loc[:,"Country Name"]):
    if item in list(df_ispeed_dirty.loc[:, "country"]):
        print(item)
        to_add = df_gdp_dirty.loc[index]
        # print(to_add)
        new_df = pd.concat([new_df, to_add.to_frame().T])
    else:
        continue
    num = num + 1

print(new_df)

"""OLD DF CLEANER
"""
def gdp_cleaner(fname):
    gdp_clean_dict = {"Country": fname.loc[:, "Country Name"], "GDP": fname.loc[:, "2021"]}
    gdp_clean_df = pd.DataFrame(gdp_clean_dict)
    gdp_clean_df.dropna(inplace=True)
    gdp_clean_df.reset_index(inplace=True, drop=True)
    return gdp_clean_df


def ispeed_cleaner(fname):
    ispeed_clean_dict = {"Country": fname.loc[:, "country"], "Broadband Speed": fname.loc[:, "broadband"]}
    ispeed_clean_df = pd.DataFrame(ispeed_clean_dict)
    ispeed_clean_df.dropna(inplace=True)
    ispeed_clean_df.reset_index(inplace=True, drop=True)
    return ispeed_clean_df
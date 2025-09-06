import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn import linear_model
from sklearn.metrics import r2_score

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

def scatter_plot_trendline(data, data_axis1, data_axis2):
    data1_list = df_to_list(data, data_axis1)
    data2_list = df_to_list(data, data_axis2)
    x = np.array(data1_list)
    y = np.array(data2_list)

    plt.scatter(x, y)

    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    plt.plot(x, p(x), color="purple", linewidth=3, linestyle="--")

    r2 = r2_score(data1_list, data2_list)
    print(r2)

    plt.xlabel(data_axis1)
    plt.ylabel(data_axis2)
    plt.title("Scatter plot")
    plt.tight_layout()
    
    plt.savefig('scatterplot.png')
    plt.show()
    plt.close()


def main():
    gdp_file = "gdp_data.csv"
    ispeed_file = "internet_speed_data.csv"


    df_gdp = equalizer(getCleanDf(gdp_file, "Country Name", "2021", "GDP"), getCleanDf(ispeed_file, "country", "broadband", "Broadband Speed"), "Country")
    df_ispeed = equalizer(getCleanDf(ispeed_file, "country", "broadband", "Broadband Speed"), df_gdp, "Country")
    df_combined = combiner(df_gdp, df_ispeed, "GDP", "Broadband Speed")
    X = df_combined.loc[:, ['GDP', 'Broadband Speed']]
    x = X['GDP'].values.reshape(-1, 1).astype(float)
    y = X['Broadband Speed'].values.reshape(-1, 1).astype(float)

    X_train, X_test, y_train, y_test = train_test_split(
        x,
        y, 
        test_size=0.25, 
        random_state=23
        )

    reg = linear_model.LinearRegression()
    reg.fit(X_train, y_train)

    y_pred = reg.predict(X_test)
    acc = r2_score(y_test, y_pred)
    print(f'Accuracy measured as r2: {acc}')

    x, y = x.ravel(), y.ravel()
    m, b = np.polyfit(x, y, 1)
    fig = plt.figure(figsize=(4, 3))
    plt.plot(x, y, 'xg')
    plt.plot(x, m * x + b, 'r')
    plt.xlabel('GDP')
    plt.ylabel('Broadband Speed')
    plt.tight_layout()
    plt.show()
    plt.close()
if __name__ == "__main__":
    main()
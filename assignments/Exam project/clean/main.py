import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prepare_data import getCleanDf, equalizer, combiner, df_to_list
from sklearn.model_selection import train_test_split
from sklearn import linear_model
from sklearn.metrics import r2_score

def getGdpData(fname_gdp, fname_ispeed):
    df_initial = getCleanDf(fname_gdp, "Country Name", "2021", "GDP")
    df_ispeed = getCleanDf(fname_ispeed, "country", "broadband", "Broadband Speed")
    df_equal = equalizer(df_initial, df_ispeed, "Country")
    return df_equal

def getIspeedData(fname_ispeed, df_gdp):
    df_initial = getCleanDf(fname_ispeed, "country", "broadband", "Broadband Speed")
    df_equal = equalizer(df_initial, df_gdp, "Country")
    return df_equal

def combineDfs(df_gdp, df_ispeed):
    df = combiner(df_gdp, df_ispeed, "GDP", "Broadband Speed")
    return df

def scatter_plot_trendline(data, data_axis1, data_axis2):
    data1_list = df_to_list(data, data_axis1)
    data2_list = df_to_list(data, data_axis2)
    x = np.array(data1_list)
    y = np.array(data2_list)

    plt.scatter(x, y)

    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    plt.plot(x, p(x), color="purple", linewidth=3, linestyle="--")

    plt.xlabel(data_axis1)
    plt.ylabel(data_axis2)
    plt.title("Scatter plot")
    plt.tight_layout()
    
    plt.savefig('scatterplot.png')
    plt.show()
    plt.close()

def linearRegression(df_combined):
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
    print(f'[INFO] Accuracy measured as r2: {acc}')

    x, y = x.ravel(), y.ravel()
    m, b = np.polyfit(x, y, 1)
    fig = plt.figure(figsize=(4, 3))
    plt.plot(x, y, 'xg')
    plt.plot(x, m * x + b, 'r')
    plt.xlabel('GDP')
    plt.ylabel('Broadband Speed')
    plt.tight_layout()
    plt.savefig("linear_regression.png")


def main():
    gdp_path = "gdp_data.csv"
    ispeed_path = "internet_speed_data.csv"
    
    df_gdp = getGdpData(gdp_path, ispeed_path)
    df_ispeed = getIspeedData(ispeed_path, df_gdp)
    df = combineDfs(df_gdp, df_ispeed)
    
    print("[INFO] Countries and their GDP and Broadband Speed:")
    print(df)
    
    linearRegression(df)
    

if __name__ == "__main__":
    main()
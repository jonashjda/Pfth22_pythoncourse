import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(fname='dat/series-01.csv', delimiter=',')

def groupPlots(data):
    fig = plt.figure()
    for i in range(8):
        axes = fig.add_subplot(2, 4, i+1)
        plt.title(f"Row {i + 1}")
        axes.plot(data[i])

    plt.tight_layout()
    plt.savefig('figs/groupedplots.png')

def main():
    groupPlots(data)

if __name__ == "__main__":
    main()
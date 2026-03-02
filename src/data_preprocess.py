import matplotlib.pyplot as plt # type: ignore
import numpy as np # type: ignore
import pandas as pd # type: ignore

class DataProcessing:
  def __init__(self, df):
    self.df = df

  def identify_outliers(self, data: pd.DataFrame):
    fig, ax = plt.subplots()
    ax.boxplot(data)
    ax.set_title("Box Plot of Data")
    ax.set_ylabel("Value")
    plt.show()

  def identify_outliers_zscore(self, data: pd.Series, threshold: float = 3):
    mean = np.mean(data)
    std = np.std(data)
    z_scores = (data - mean) / std
    outliers = data[np.abs(z_scores) > threshold]
    return outliers
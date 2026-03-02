import matplotlib.pyplot as plt # type: ignore
import numpy as np # type: ignore
import pandas as pd # type: ignore

class DataProcessing:
  def __int__(self, df):
    self.df = df

  def indentify_outliers(self, data: pd.DataFrame):
    fig, ax = plt.subplot()
    ax.boxplot(data)
    ax.set_title("Box Plot of Data")
    ax.set_ylabel("Value")
    plt.show()

  def indentify_outliers_zscore(self, data: pd.Series, threshold: float = 3):
    mean = np.mean(data)
    std = np.std(data)
    z_scores = (data - mean) / std
    outliers = data[np.abs(z_scores) > threshold]
    return outliers
import pandas as pd # type: ignore

class DataIngestion:
  '''
  Class for ingesting advertising, spending and sales data form a csv file.
  '''

  def __init__(self, file_path):
    self.file_path = file_path
  
  def load_data(self):
    data = pd.read_csv(self.file_path)
    return data
  
  def get_X_y(self):
    data = self.load_data()
    X = data["TV"]
    Y = data["Sales"]

    df = pd.concat((X, Y), axis=1)
    return X, Y, df
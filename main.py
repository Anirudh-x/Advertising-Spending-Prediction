from src.data_ingest import DataIngestion

if __name__ == "__main__":
  data_ingest = DataIngestion("./data/advertising.csv")

  X, Y, df = data_ingest.get_X_y()
  df.to_csv("./data/sample_df.csv", index=False)
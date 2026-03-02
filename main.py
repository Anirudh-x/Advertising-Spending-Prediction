from src.data_ingest import DataIngestion
from src.data_preprocess import DataProcessing
from src.build_model import SimpleLinearRegression

if __name__ == "__main__":
  data_ingest = DataIngestion("./data/advertising.csv")

  X, Y, df = data_ingest.get_X_y()
  df.to_csv("./data/sample_df.csv", index=False)

  data_process = DataProcessing(df)
  outliers = data_process.indentify_outliers_zscore(df["TV"])

  lr_model = SimpleLinearRegression(X, Y)
  model = lr_model.summary()

  
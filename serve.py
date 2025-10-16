from fastapi import FastAPI
import mlflow
import pandas as pd

# Create FastAPI app
app = FastAPI()

# Load model from MLflow registry (champion alias)
model_uri= "models:/anomaly-detection-prod@champion"
model = mlflow.pyfunc.load_model(model_uri)

@app.get("/")
def home():
  return {"message": "MLflow model is live inside Docker!"}

@app.post("/predict")
def predict(data:dict):
  """
  Expects input like:
  {
  "feature1": 0.5,
  "feature2": 1.2,
  "feature3": -8.8
  }
  """
  #Convert input dict DataFrame
  df= pd.DataFrame ([data])
  #Predict
  prediction= model.predict(df)
  return {"prediction": prediction.tolist()}

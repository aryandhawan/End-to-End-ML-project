from flask import Flask, jsonify, request, render_template
import os
import numpy as np
import pandas as pd
from dataScienceproject.pipeline.prediction_pipeline import PredictionPipeline

app=Flask(__name__)

@app.route('/',methods=['GET']) # route to display the home page
def home():
    return render_template('index.html')

@app.route('/train',methods=['GET']) # route to display the training page
def train():
    os.system('python main.py') # this functions runs the main.py file which contains the training pipeline
    return "Training completed successfully!"

@app.route('/predict',methods=['POST','GET']) # route to display the prediction page
def predict():
    if request.method == "POST":
        try:
            data = request.form.to_dict() # get the data from the form
            data = pd.DataFrame(data,index=[0]) # convert the data to a dataframe
            data.columns = [col.replace("_", " ") for col in data.columns] # match training feature names
            data = data.drop(columns=["register"], errors="ignore") # drop submit button field
            prediction_pipeline = PredictionPipeline() # create an object of the PredictionPipeline class
            prediction = prediction_pipeline.predict(data) # make the prediction
            return render_template('results.html', prediction=prediction) # render the results page with the prediction
        except Exception as e:
            return f"Error: {str(e)}"
        
    else:
        return render_template('index.html') # render the home page
    
if __name__=="__main__":
    app.run(host="0.0.0.0",port=8080,debug=True) # run the app on port 8080
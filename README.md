### AutoFuel - Car Fuel Efficiency Prediction

About the Project

This is my Machine Learning project. I built it to predict a car’s fuel efficiency based on its specifications.


I used Python and different regression models to find the model that gives the best results.


## Dataset

I worked with the Auto MPG dataset. The project uses car information such as cylinders, displacement, horsepower, weight, acceleration, and model year.

The goal is to predict fuel efficiency in km/L.

## Data Preparation

I started by exploring the dataset and checking its data. I handled missing values in the horsepower column, removed unnecessary columns, and converted the weight from pounds to kilograms.

After that, I created some visualizations to understand the data and the relationships between the features.

## Model Training

I tried Linear Regression and Polynomial Regression with different degrees. I also used Ridge Regression to improve the model.

I used Cross-Validation and GridSearchCV to compare the results and find the best alpha value.

## Results

The best model I got was Polynomial Ridge Regression with degree 2 and alpha = 1.

The model achieved an R² score of 0.893 on the test data and an average cross-validation R² score of 0.855.

## Web Application

I also built a simple web application using Streamlit. It allows users to enter car specifications and get a prediction of fuel efficiency in km/L.

## Tools Used

Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Joblib, and Streamlit.

## Running the Project

Install the required libraries using requirements.txt, then run the application with:

streamlit run app.py

## What I Learned

Working on this project helped me practice data cleaning, data visualization, feature preparation, regression models, model evaluation, and deploying a trained model in a simple web application. 

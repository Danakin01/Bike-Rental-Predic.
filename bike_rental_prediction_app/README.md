# Bike Rental Demand Prediction App

This project is a Streamlit application designed to predict bike rental demand based on various input parameters. The application utilizes a trained machine learning model to provide accurate predictions.

## Project Structure

```
bike_rental_prediction_app
├── src
│   ├── app.py               # Main entry point for the Streamlit application
│   ├── model
│   │   └── model.pkl        # Serialized trained model for predictions
│   └── utils
│       └── preprocess.py     # Functions for preprocessing input data
├── requirements.txt         # List of dependencies for the project
└── README.md                # Documentation for the project
```

## Installation

To run this application, you need to have Python installed on your machine. Follow these steps to set up the project:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd bike_rental_prediction_app
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

To start the Streamlit app, run the following command in your terminal:

```
streamlit run src/app.py
```

This will launch the application in your default web browser.

## Input Parameters

The application requires the following input parameters for bike rental demand prediction:

- Temperature (°C)
- Humidity (%)
- Windspeed (m/s)
- Visibility (10m)
- Dew point temperature (°C)
- Solar radiation (MJ/m²)
- Rainfall (mm)
- Snowfall (cm)
- Hour of the day
- Season (Winter, Spring, Summer, Autumn)
- Holiday (Yes/No)
- Functioning Day (Yes/No)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
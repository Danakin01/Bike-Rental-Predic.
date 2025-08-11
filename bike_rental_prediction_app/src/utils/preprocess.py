import pandas as pd

def preprocess_input(input_data):
    # Ensure input_data is a DataFrame
    if isinstance(input_data, pd.DataFrame):
        input_data = input_data.iloc[0]  # Extract the first row as a Series

    processed_data = {}
    processed_data['temp'] = input_data['temp']
    processed_data['humidity'] = input_data['humidity']
    processed_data['wind'] = input_data['wind']
    processed_data['visibility'] = input_data['visibility']
    processed_data['dew_temp'] = input_data['dew_temp']
    processed_data['sunlight'] = input_data['sunlight']
    processed_data['rain'] = input_data['rain']
    processed_data['snow'] = input_data['snow']
    processed_data['hour'] = input_data['hour']
    processed_data['holiday'] = 1 if input_data['holiday'] == 'Holiday' else 0
    processed_data['functioning_day'] = 1 if input_data['functioning_day'] == 'Yes' else 0

    # One-hot encode the season
    seasons = ['Spring', 'Summer', 'Autumn', 'Winter']
    for season in seasons:
        processed_data[season] = 1 if input_data['season'] == season else 0

    # Add any missing features with default values (e.g., 0)
    expected_features = [
        'temp', 'humidity', 'wind', 'visibility', 'dew_temp', 'sunlight', 'rain', 'snow', 'hour',
        'holiday', 'functioning_day', 'Spring', 'Summer', 'Autumn', 'Winter', 'timeshift', 'weekend'
    ]
    for feature in expected_features:
        if feature not in processed_data:
            processed_data[feature] = 0

    return pd.DataFrame([processed_data])
    # Perform necessary preprocessing steps
    # This function should include steps like encoding categorical variables,
    # scaling numerical features, and any other transformations needed.

    # Example of preprocessing steps (to be customized based on your model's requirements):
    processed_data = {}

    # Encoding categorical features
    processed_data['season'] = input_data['season']  # Assuming season is already encoded
    processed_data['holiday'] = 1 if input_data['holiday'] == 'Holiday' else 0
    processed_data['functioning_day'] = 1 if input_data['functioning_day'] == 'Yes' else 0
    processed_data['timeshift'] = {'night': 0, 'day': 1, 'evening': 2}[input_data['timeshift']]
    
    # Scaling numerical features
    numerical_features = ['temp', 'humidity', 'wind', 'visibility', 'dew_temp', 'sunlight', 'rain', 'snow']
    for feature in numerical_features:
        processed_data[feature] = input_data[feature]  # Add scaling logic if needed

    return processed_data

def load_model(model_path):
    import joblib
    model = joblib.load(model_path)
    return model
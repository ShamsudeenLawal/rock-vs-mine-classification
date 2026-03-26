
import json
import requests
import numpy as np
import pandas as pd



# load data
features = pd.read_csv('data/sonar_test_features.csv')
labels = pd.read_csv('data/sonar_test_labels.csv')

# prepare data to send

batch_signal = features.values
data = {"batches": batch_signal}

# get prediction
url = "http://127.0.0.1:5000/predict"
resp = requests.post(url, data=data)


# # fetch and match with data to compare
predictions = json.loads(resp.text)["predictions"]
# predictions = res.json()["predictions"]

predictions_df = pd.DataFrame(data=predictions, columns=["predictions"])
predicted_df = pd.concat([features, labels, predictions_df], axis=1)

# save predictions to file
predicted_df.to_csv("data/server_predictions.csv", index=False)

print(predicted_df)

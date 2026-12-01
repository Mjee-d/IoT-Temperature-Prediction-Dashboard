from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


DATA_FILE = Path(__file__).with_name("energydata_complete.csv")
FEATURES = ["Temperature", "Humidity"]
TARGET = "Next temperature"
INTERVAL = pd.Timedelta(minutes=10)


def load_readings():
    readings = pd.read_csv(DATA_FILE, usecols=["date", "T1", "RH_1"])
    return readings.rename(columns={
        "date": "Time", "T1": "Temperature", "RH_1": "Humidity"
    })


def clean_readings(readings):
    readings = readings.copy()
    readings["Time"] = pd.to_datetime(readings["Time"], errors="coerce")
    for column in FEATURES:
        readings[column] = pd.to_numeric(readings[column], errors="coerce")

    return readings.dropna().drop_duplicates("Time").sort_values("Time")


def make_examples(readings):
    examples = readings.copy()
    examples["Prediction time"] = examples["Time"].shift(-1)
    examples[TARGET] = examples["Temperature"].shift(-1)

    is_next_reading = examples["Prediction time"] - examples["Time"] == INTERVAL
    return examples[is_next_reading]


def train_and_test(examples):
    split = int(len(examples) * 0.8)
    train = examples.iloc[:split]
    test = examples.iloc[split:]

    model = LinearRegression()
    model.fit(train[FEATURES], train[TARGET])

    results = test[["Prediction time", TARGET, "Temperature"]].copy()
    results = results.rename(columns={TARGET: "Actual", "Temperature": "No change"})
    results["Predicted"] = model.predict(test[FEATURES])
    return model, results, len(train)


def measure_errors(results):
    scores = {}
    for name, column in [("Linear Regression", "Predicted"), ("No change", "No change")]:
        scores[name] = {
            "MAE (°C)": mean_absolute_error(results["Actual"], results[column]),
            "RMSE (°C)": mean_squared_error(results["Actual"], results[column]) ** 0.5,
        }
    return pd.DataFrame.from_dict(scores, orient="index")

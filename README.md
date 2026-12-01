# IoT Temperature Prediction Dashboard

This project was built for IT351, Data Science for the Internet of Things. It
uses kitchen temperature and humidity readings to predict the temperature
10 minutes ahead with Linear Regression.

## What the dashboard shows

- Temperature and humidity trends over time
- Actual and predicted temperatures for the test period
- Prediction errors for Linear Regression and a simple no-change guess

## Run the dashboard

Download or clone the repository. Keep `energydata_complete.csv` in the same
folder as `app.py` and `model.py`. Open a terminal in that folder and run:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal if the dashboard does not open
automatically.

## Explore the notebook

Open `IT351_Temperature_Prediction.ipynb` in Jupyter or VS Code. Select a Python
kernel with the project dependencies installed and run all cells. The notebook
walks through data cleaning, charts, model training, and evaluation.

## Results

The model was trained on the earliest 80% of examples and tested on the latest
20%. The no-change guess assumes that the next temperature will equal the
current reading.

| Method | MAE (°C) | RMSE (°C) |
| --- | ---: | ---: |
| Linear Regression | 0.0271 | 0.0428 |
| No-change guess | 0.0235 | 0.0424 |

The no-change guess had slightly lower errors on this test set.

## Dataset

Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning
Repository. [Dataset and citation](https://doi.org/10.24432/C5VC8G).
The original CSV is included under the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
The code uses the timestamp (`date`), kitchen temperature (`T1`), and kitchen
humidity (`RH_1`).

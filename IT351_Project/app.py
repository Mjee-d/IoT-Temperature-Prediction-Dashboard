import streamlit as st

from model import (
    FEATURES, INTERVAL, clean_readings, load_readings, make_examples,
    measure_errors, train_and_test,
)


st.title("IoT Temperature Prediction Dashboard")
st.write("Explore kitchen sensor readings and predict the temperature 10 minutes ahead.")

readings = clean_readings(load_readings())
model, results, train_count = train_and_test(make_examples(readings))
scores = measure_errors(results)

st.header("Sensor readings")
st.dataframe(readings.head(10), hide_index=True)
st.write(f"{len(readings):,} readings after cleaning")
sensor = st.selectbox("Choose a sensor", FEATURES)
unit = "°C" if sensor == "Temperature" else "%"
st.line_chart(readings.set_index("Time")[[sensor]].rename(columns={
    sensor: f"{sensor} ({unit})"
}))

st.header("Temperature predictions")
st.caption(f"Trained on {train_count:,} earlier examples and tested on {len(results):,} later examples.")
days = st.selectbox("Days to show at the end of the test period", [1, 3, 7])
chart = results.set_index("Prediction time")[["Actual", "Predicted"]]
from_time = chart.index.max() - days * 144 * INTERVAL
st.line_chart(chart.loc[chart.index > from_time], y_label="Temperature (°C)")

latest_reading = readings.iloc[[-1]]
forecast = model.predict(latest_reading[FEATURES])[0]
forecast_time = latest_reading["Time"].iloc[0] + INTERVAL
st.metric("Forecast after the last recorded reading", f"{forecast:.2f} °C")
st.caption(f"Forecast time in the historical dataset: {forecast_time:%Y-%m-%d %H:%M}")

st.header("Model performance")
st.dataframe(scores.round(4))
st.caption("Lower errors are better. The no-change guess uses the current temperature as the prediction.")

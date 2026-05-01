import pickle
from pathlib import Path

import pandas as pd
from flask import Flask, render_template, request


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "car_price_model.pkl"
COLUMNS_PATH = BASE_DIR / "model" / "model_columns.pkl"

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)

with COLUMNS_PATH.open("rb") as file:
    model_columns = list(pickle.load(file))


def get_options(prefix):
    prefix_text = f"{prefix}_"
    return sorted(
        column.replace(prefix_text, "", 1)
        for column in model_columns
        if column.startswith(prefix_text)
    )


BRANDS = get_options("brand")
FUEL_TYPES = ["CNG"] + get_options("fuel_type")
SELLER_TYPES = ["Dealer"] + get_options("seller_type")
TRANSMISSION_TYPES = ["Automatic"] + get_options("transmission_type")


def format_indian_currency(amount):
    amount = int(round(amount))
    amount_text = str(amount)

    if len(amount_text) <= 3:
        return f"₹{amount_text}"

    last_three = amount_text[-3:]
    remaining = amount_text[:-3]
    parts = []

    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return f"₹{','.join(parts)},{last_three}"


@app.route("/", methods=["GET"])
def home():
    return render_template(
        "index.html",
        brands=BRANDS,
        fuel_types=FUEL_TYPES,
        seller_types=SELLER_TYPES,
        transmission_types=TRANSMISSION_TYPES,
        prediction=None,
    )


@app.route("/predict", methods=["POST"])
def predict():
    age = float(request.form.get("age", 0))
    km_driven = float(request.form.get("km_driven", 0))
    mileage = float(request.form.get("mileage", 0))
    engine = float(request.form.get("engine", 0))
    max_power = float(request.form.get("max_power", 0))
    seats = float(request.form.get("seats", 0))

    brand = request.form.get("brand", "")
    fuel_type = request.form.get("fuel_type", "")
    seller_type = request.form.get("seller_type", "")
    transmission_type = request.form.get("transmission_type", "")

    input_data = {column: 0 for column in model_columns}

    numeric_values = {
        "age": age,
        "km_driven": km_driven,
        "mileage": mileage,
        "engine": engine,
        "max_power": max_power,
        "seats": seats,
    }

    for column, value in numeric_values.items():
        if column in input_data:
            input_data[column] = value

    if "power_to_engine" in input_data:
        input_data["power_to_engine"] = max_power / engine if engine else 0

    categorical_values = {
        "brand": brand,
        "fuel_type": fuel_type,
        "seller_type": seller_type,
        "transmission_type": transmission_type,
    }

    for column_name, value in categorical_values.items():
        encoded_column = f"{column_name}_{value}"
        if encoded_column in input_data:
            input_data[encoded_column] = 1

    input_df = pd.DataFrame([input_data], columns=model_columns)
    predicted_price = model.predict(input_df)[0]
    prediction = format_indian_currency(predicted_price)

    return render_template(
        "index.html",
        brands=BRANDS,
        fuel_types=FUEL_TYPES,
        seller_types=SELLER_TYPES,
        transmission_types=TRANSMISSION_TYPES,
        prediction=prediction,
        form_data=request.form,
    )


if __name__ == "__main__":
    app.run(debug=True)

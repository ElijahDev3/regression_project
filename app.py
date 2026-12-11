
import os
import pandas as pd
import gradio as gr
from catboost import CatBoostRegressor

# 1. Load the dataset
data = pd.read_csv("nigeria_houses_data.csv")

# 2. Clean the data
data.dropna(inplace=True)

# Convert house prices to millions of naira
data["price_millions"] = data["price"] / 1_000_000
data.drop(columns=["price"], inplace=True)

# 3. Remove extreme prices using the 15th and 85th percentiles
q1, q9 = data["price_millions"].quantile([0.15, 0.85])
trimmed_data = data[
    data["price_millions"].between(q1, q9)
].copy()

# 4. Remove states with fewer than 100 records
records = trimmed_data["state"].value_counts()
trimmed_data = trimmed_data[
    ~trimmed_data["state"].isin(records[records < 100].index)
].copy()

# 5. Prepare training data
features = [
    "bedrooms",
    "bathrooms",
    "toilets",
    "parking_space",
    "title",
    "town",
    "state"
]

X = trimmed_data[features]
y = trimmed_data["price_millions"]

# 6. Train the CatBoost model
categorical_features = ["title", "town", "state"]

catboost_model = CatBoostRegressor(
    cat_features=categorical_features,
    random_state=42,
    verbose=0
)

catboost_model.fit(X, y)

# 7. Create dropdown options
titles = sorted(trimmed_data["title"].unique().tolist())
towns = sorted(trimmed_data["town"].unique().tolist())
states = sorted(trimmed_data["state"].unique().tolist())

# 8. Prediction function
def predict_house_price(
    bedrooms,
    bathrooms,
    toilets,
    parking_space,
    title,
    town,
    state
):
    input_data = pd.DataFrame({
        "bedrooms": [int(bedrooms)],
        "bathrooms": [int(bathrooms)],
        "toilets": [int(toilets)],
        "parking_space": [int(parking_space)],
        "title": [title],
        "town": [town],
        "state": [state]
    })

    predicted_price = catboost_model.predict(input_data)

    return f"₦{predicted_price[0]:,.2f} million"

# 9. Create Gradio interface
with gr.Blocks() as interface:

    gr.Markdown("# 🏠 Nigeria House Price Predictor")

    gr.Markdown(
        "Predict Nigerian property prices using a CatBoost "
        "regression model."
    )

    with gr.Row():
        bedrooms = gr.Number(label="Number of Bedrooms", value=3)
        bathrooms = gr.Number(label="Number of Bathrooms", value=2)
        toilets = gr.Number(label="Number of Toilets", value=2)
        parking_space = gr.Number(label="Parking Space", value=1)

    with gr.Row():
        title = gr.Dropdown(choices=titles, label="Property Type")
        town = gr.Dropdown(choices=towns, label="Town")
        state = gr.Dropdown(choices=states, label="State")

    predict_button = gr.Button("Predict House Price")

    prediction_output = gr.Textbox(
        label="Predicted House Price"
    )

    predict_button.click(
        fn=predict_house_price,
        inputs=[
            bedrooms,
            bathrooms,
            toilets,
            parking_space,
            title,
            town,
            state
        ],
        outputs=prediction_output
    )

# 10. Launch application on Render
if __name__ == "__main__":
    interface.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 10000))
    )
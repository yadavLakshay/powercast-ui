import gradio as gr
import requests
import numpy as np
import matplotlib.pyplot as plt

# Backend API endpoint
API_URL = "https://lakshay31-powercast-api.hf.space/predict"

def forecast(inputs, return_scaled=False):
    try:
        arr = np.array(eval(inputs), dtype=np.float32)

        # 🔹 Ensure shape = [batch, timesteps, features]
        if arr.ndim == 1:
            arr = arr.reshape(1, 1, -1)
        elif arr.ndim == 2:
            arr = arr.reshape(1, *arr.shape)

        payload = {"inputs": arr.tolist(), "return_scaled": return_scaled}
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            preds = np.array(data["preds"], dtype=np.float32)

            # take first batch & first horizon
            preds = preds[0][0] if preds.ndim == 3 else preds[0]

            zones = ["⚡ Zone A", "⚡ Zone B", "⚡ Zone C"]
            results = {zones[i]: float(round(preds[i], 2)) for i in range(len(zones))}

            # 🔹 Bar chart
            fig, ax = plt.subplots()
            ax.bar(zones, list(results.values()), color=["#1f77b4", "#ff7f0e", "#2ca02c"])
            ax.set_ylabel("Predicted Consumption")
            ax.set_title("Energy Forecast per Zone")

            return results, fig
        else:
            return {"❌ Error": response.text}, None
    except Exception as e:
        return {"❌ Exception": str(e)}, None

with gr.Blocks() as demo:
    gr.Markdown("# ⚡ PowerCast Forecast UI")
    gr.Markdown(
        "Enter recent **time-series data** to predict **energy consumption** for three zones."
    )

    with gr.Row():
        inputs_box = gr.Textbox(
            label="Input Data (shape: [batch, timesteps, features])",
            value="[[[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4, 0.2, 0.1, 0.8, 0.9, 0.7, 0.5]]]",
            lines=6,
        )
        return_scaled = gr.Checkbox(label="Return Scaled Values", value=False)

    predict_btn = gr.Button("🔮 Predict Forecast")

    with gr.Row():
        output_json = gr.JSON(label="Forecast Results")
        output_plot = gr.Plot(label="Forecast Visualization")

    with gr.Accordion("ℹ️ Example Usage", open=False):
        gr.Markdown(
            """
            Example Input:
            ```python
            [[[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4, 0.2, 0.1, 0.8, 0.9, 0.7, 0.5]]]
            ```
            Shape = [1 batch, 1 timestep, 14 features]
            """
        )

    predict_btn.click(forecast, inputs=[inputs_box, return_scaled], outputs=[output_json, output_plot])

demo.launch()
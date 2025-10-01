import gradio as gr
import requests
import numpy as np

# Your backend API endpoint
API_URL = "https://lakshay31-powercast-api.hf.space/predict"

def forecast(inputs, return_scaled=False):
    try:
        # Convert input string into nested list [[[]]]
        arr = np.array(eval(inputs), dtype=np.float32).tolist()

        payload = {
            "inputs": arr,
            "return_scaled": return_scaled
        }
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            data = response.json()
            preds = np.array(data["preds"])
            return f"✅ Forecast:\n{preds}", data["model_info"]
        else:
            return f"❌ Error: {response.status_code} {response.text}", None
    except Exception as e:
        return f"❌ Exception: {e}", None

with gr.Blocks() as demo:
    gr.Markdown("# ⚡ PowerCast Forecast UI")
    gr.Markdown("Enter recent weather/time-series data and get power consumption forecasts.")

    with gr.Row():
        inputs_box = gr.Textbox(
            label="Input Data (nested list of shape [batch, timesteps, features])",
            value="[[[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4, 0.2, 0.1, 0.8, 0.9, 0.7, 0.5]]]",
            lines=5
        )
        return_scaled = gr.Checkbox(label="Return Scaled Values", value=False)

    with gr.Row():
        btn = gr.Button("🔮 Predict")

    with gr.Row():
        output_text = gr.Textbox(label="Forecast Output")
        model_info = gr.JSON(label="Model Info")

    btn.click(forecast, inputs=[inputs_box, return_scaled], outputs=[output_text, model_info])

demo.launch()
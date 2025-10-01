import gradio as gr
import requests
import numpy as np
import json

# Backend API endpoint
API_URL = "https://lakshay31-powercast-api.hf.space/predict"

def forecast(input_data, window_size, n_features):
    try:
        # Parse input JSON
        arr = np.array(json.loads(input_data), dtype=np.float32).tolist()
        payload = {"inputs": [arr], "return_scaled": False}
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            preds = response.json()["preds"][0]
            return {
                "⚡ Zone A Consumption": round(preds[0], 2),
                "⚡ Zone B Consumption": round(preds[1], 2),
                "⚡ Zone C Consumption": round(preds[2], 2)
            }
        else:
            return {"❌ Error": response.text}
    except Exception as e:
        return {"❌ Exception": str(e)}

with gr.Blocks() as demo:
    gr.Markdown("# ⚡ PowerCast Forecast UI")
    gr.Markdown(
        "This app predicts **energy consumption** across different zones "
        "using recent weather/time-series data."
    )

    with gr.Row():
        input_data = gr.Textbox(
            label="Input Data (JSON format: [window_size, n_features])",
            value=json.dumps([[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4] for _ in range(10)]),
            lines=12
        )
        with gr.Column():
            window_size = gr.Number(value=10, label="Window Size (steps)")
            n_features = gr.Number(value=8, label="Number of Features")

    predict_btn = gr.Button("🔮 Predict Forecast")

    with gr.Row():
        output = gr.Label(label="Forecast Results")

    with gr.Accordion("ℹ️ How to Use", open=False):
        gr.Markdown(
            """
            - Input must be a JSON array of shape `[window_size, n_features]`.  
            - Each row = one timestep, each column = one feature (e.g., temp, humidity).  
            - Model outputs **energy consumption forecasts** for:  
              - Zone A  
              - Zone B  
              - Zone C  

            ✅ Example:
            ```json
            [[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4],
             [0.6, 0.7, 0.8, 0.9, 1.0, 0.4, 0.5, 0.6]]
            ```
            """
        )

    predict_btn.click(forecast, inputs=[input_data, window_size, n_features], outputs=output)

demo.launch()
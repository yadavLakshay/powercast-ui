# ⚡ PowerCast UI (Frontend)

This is the **Gradio frontend** for the PowerCast project.

- **Backend API:** [PowerCast FastAPI Space](https://lakshay31-powercast-api.hf.space/docs)  
- **Frontend UI:** This Space

## 🚀 How it works
1. Users enter recent weather/time-series data as a nested list (`[batch, timesteps, features]`).  
2. The Gradio UI sends the data to the backend FastAPI model.  
3. Forecast results are displayed in the UI.  

## Example Input
```json
[[[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4, 0.2, 0.1, 0.8, 0.9, 0.7, 0.5]]]

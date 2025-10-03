# ⚡ PowerCast UI (Frontend)

This is the **Gradio frontend** for the PowerCast project. It provides a clean and interactive interface to predict **energy consumption across multiple zones** using recent time-series data.

- **Backend API:** [PowerCast FastAPI Space](https://lakshay31-powercast-api.hf.space/docs)  
- **Frontend UI:** [PowerCast Gradio Space](https://lakshay31-powercast-ui.hf.space/)

---

## 🚀 Live App

🔗 [Click here to try the deployed app](https://lakshay31-powercast-ui.hf.space/)

---

## 💡 How it Works

1. Users provide recent **weather/time-series input** as a nested list (`[batch, timesteps, features]`).  
2. The Gradio UI sends this input to the **backend FastAPI model**.  
3. Forecasted energy consumption is displayed as both **JSON output** and a **bar chart visualization** for better interpretability.  

---

## 📥 Example Input

```json
[[[0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.3, 0.4, 0.2, 0.1, 0.8, 0.9, 0.7, 0.5]]]
```

## Example Output
```json
{
  "Zone A": 0.60,
  "Zone B": 0.26,
  "Zone C": 0.32
}
```

A bar chart is also shown to make predictions more user-friendly.

## 📊 UI Preview

Here’s how the **PowerCast Forecast UI** looks when running predictions:

![Forecast UI Output](UI.png)


## 📦 Tech Stack
- Python 3.10  
- Gradio 4.x  
- NumPy  
- Requests  

## 🛠️ Run Locally
```bash
git clone https://github.com/Lakshay31/powercast-ui.git
cd powercast-ui
pip install -r requirements.txt
python app.py
```

## 📦 Source Project

This deployment is based on my original submission to the SDS-CP036 PowerCast.

- [🔗 View the full project (EDA, modeling, experiments, deployment)](https://github.com/yadavLakshay/SDS-CP036-powercast/tree/main/advanced/submissions/team-members/lakshay-yadav)
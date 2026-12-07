# ENV-01: Automated Analysis of Surface Ambient Temperature and Carbon Monoxide (CO) Accumulation Using Flask

- **Student Name:** Dela Cruz
- **Student Number:** TUPM-26-1251
- **Assigned Topic ID:** ENV-01 (Environmental Engineering — Thermal Inversion and CO Trapping)
- **Course / Lab Continuation:** Computer Programming 1 — Extension of Activity 10 (Flask Authentication & Protected Dashboard)

## 1. Project Overview & Research Question
This project extends Activity 10 into a full-stack scientific web application built with Python, Flask, NumPy, Pandas, Matplotlib, and Plotly. 
- **Research Question:** How does hourly surface Carbon Monoxide ($\text{CO}$) concentration vary between cold ($T < 12^\circ\text{C}$) and mild/warm ($T \geq 12^\circ\text{C}$) daytime conditions during the autumn-to-winter transition period?
- **Analytical Scope Caveat:** Because surface meteorological stations do not measure vertical atmospheric temperature profiles (radiosonde soundings), this study evaluates surface temperature–$\text{CO}$ associations rather than claiming direct physical proof of an elevated thermal inversion layer.

## 2. Dataset Metadata & Unique Subset Filter
- **Dataset Name:** UCI Air Quality Dataset (`AirQualityUCI.csv`)
- **Provider / Source URL:** UCI Machine Learning Repository (`https://uci.edu`)
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Variables & Units:**
  - `Datetime`: Hourly timestamp (`DD/MM/YYYY HH:MM:SS`)
  - `CO(GT)`: True hourly averaged Carbon Monoxide concentration ($\text{mg/m}^3$)
  - `T`: Ambient Surface Temperature ($^\circ\text{C}$)
  - `RH`: Relative Humidity ($\%$)
- **Unique Subset Filter:** Filtered to **October 1, 2004 – February 28, 2005** and **daytime traffic hours (`07:00 – 19:00`)** to isolate seasonal cooling transitions and prevent subset duplication.
- **Data Cleaning Rules:** UCI missing-value sentinel codes (`-200`) are converted to `NaN`, malformed timestamps are coerced, and records missing `Datetime`, `CO(GT)`, `T`, or `RH` are removed via complete-case deletion.

## 3. Setup & Execution Instructions
1. Open the repository folder `EDS_TUPM-26-1251_DELACRUZ` in VS Code.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Ensure `AirQualityUCI.csv` is located at `data/raw/AirQualityUCI.csv`.
5. Run the Flask server:
   ```bash
   python app.py
   ```
6. Navigate to `http://127.0.0.1:5000`, register via `/signup`, sign in via `/signin`, and view the automated pipeline outputs on `/dashboard`.

## 4. Generated Visualizations
- `static/outputs/static_1_histogram.png`: Frequency distribution of hourly $\text{CO(GT)}$ concentration ($\text{mg/m}^3$).
- `static/outputs/static_2_boxplot.png`: Group comparison boxplot contrasting $\text{CO(GT)}$ across Cold ($<12^\circ\text{C}$) and Mild/Warm ($\geq 12^\circ\text{C}$) regimes.
- `static/outputs/static_3_scatter.png`: Bivariate scatter plot of Ambient Temperature ($^\circ\text{C}$) vs. $\text{CO(GT)}$ ($\text{mg/m}^3$).
- `static/outputs/anim_1_timeseries.html`: Playable Plotly time-series reveal of daily mean $\text{CO}$ progression.
- `static/outputs/anim_2_distribution.html`: Playable Plotly monthly transition animation of Temperature vs. $\text{CO}$ clustering.

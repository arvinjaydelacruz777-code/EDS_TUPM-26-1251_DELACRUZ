from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import plotly.express as px


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "static" / "outputs"


def generate_visualizations(data):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    co = data["CO(GT)"].dropna()
    if co.empty:
        raise ValueError("No valid CO(GT) readings are available for visualization.")

    figure, axis = plt.subplots()
    axis.hist(co, bins=20, color="#0284c7", edgecolor="white")
    axis.set(title="Carbon Monoxide Distribution", xlabel="CO (mg/m³)", ylabel="Records")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "static_1_histogram.png", dpi=150)
    plt.close(figure)

    figure, axis = plt.subplots()
    axis.boxplot(co, vert=True)
    axis.set(title="Carbon Monoxide Outliers", ylabel="CO (mg/m³)")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "static_2_boxplot.png", dpi=150)
    plt.close(figure)

    paired_readings = data[["T", "CO(GT)"]].dropna()
    figure, axis = plt.subplots()
    axis.scatter(paired_readings["T"], paired_readings["CO(GT)"], alpha=0.6)
    axis.set(
        title="Temperature vs. Carbon Monoxide",
        xlabel="Temperature (°C)",
        ylabel="CO (mg/m³)",
    )
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "static_3_scatter.png", dpi=150)
    plt.close(figure)

    dated_readings = data.dropna(subset=["CO(GT)"]).copy()
    dated_readings["Study date"] = dated_readings["Date"].dt.strftime("%Y-%m-%d")
    timeseries = px.line(
        dated_readings,
        x="Datetime",
        y="CO(GT)",
        animation_frame="Study date",
        title="Hourly Carbon Monoxide Readings",
        labels={"Datetime": "Date and time", "CO(GT)": "CO (mg/m³)"},
    )
    timeseries.write_html(OUTPUT_DIR / "anim_1_timeseries.html", include_plotlyjs="cdn")

    distribution = px.histogram(
        dated_readings,
        x="CO(GT)",
        animation_frame="Study date",
        nbins=20,
        title="Daily Carbon Monoxide Distribution",
        labels={"CO(GT)": "CO (mg/m³)"},
    )
    distribution.write_html(
        OUTPUT_DIR / "anim_2_distribution.html", include_plotlyjs="cdn"
    )
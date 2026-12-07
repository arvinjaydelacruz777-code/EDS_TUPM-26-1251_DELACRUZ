def compute_statistics(data):
    co = data["CO(GT)"].dropna()
    if co.empty:
        raise ValueError("No valid CO(GT) readings are available for analysis.")

    first_quartile = co.quantile(0.25)
    third_quartile = co.quantile(0.75)
    iqr = third_quartile - first_quartile
    outlier_bounds = (first_quartile - 1.5 * iqr, third_quartile + 1.5 * iqr)
    paired_readings = data[["T", "CO(GT)"]].dropna()
    pearson_r = (
        paired_readings["T"].corr(paired_readings["CO(GT)"])
        if len(paired_readings) >= 2
        else float("nan")
    )

    return {
        "total_records": len(data),
        "mean_co": round(co.mean(), 2),
        "median_co": round(co.median(), 2),
        "std_co": round(co.std(), 2),
        "iqr_co": round(iqr, 2),
        "outlier_count": int(
            ((co < outlier_bounds[0]) | (co > outlier_bounds[1])).sum()
        ),
        "pearson_r": round(pearson_r, 3) if pearson_r == pearson_r else "N/A",
    }
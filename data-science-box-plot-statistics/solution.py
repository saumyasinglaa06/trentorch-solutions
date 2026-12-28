import numpy as np


def five_number_summary(x: np.ndarray) -> tuple:

    minimum = np.min(x)
    q1 = np.percentile(x, 25)
    median = np.percentile(x, 50)
    q3 = np.percentile(x, 75)
    maximum = np.max(x)

    return (
        float(minimum),
        float(q1),
        float(median),
        float(q3),
        float(maximum)
    )


def box_plot_stats(x: np.ndarray, whisker: float = 1.5) -> dict:

    q1 = np.percentile(x, 25)
    median = np.percentile(x, 50)
    q3 = np.percentile(x, 75)

    iqr = q3 - q1

    lower_fence = q1 - whisker * iqr
    upper_fence = q3 + whisker * iqr

    lower_whisker = np.min(x[x >= lower_fence])
    upper_whisker = np.max(x[x <= upper_fence])

    outliers = np.sort(
        x[(x < lower_fence) | (x > upper_fence)]
    )

    return {
        "q1": float(q1),
        "median": float(median),
        "q3": float(q3),
        "lower_whisker": float(lower_whisker),
        "upper_whisker": float(upper_whisker),
        "outliers": outliers.astype(float)
    }

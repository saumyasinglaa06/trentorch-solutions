
import numpy as np

def ecdf(x: np.ndarray) -> tuple:
    values = np.sort(x)
    n = len(x)
    probabilities = np.arange(1, n + 1) / n

    return values, probabilities


def ecdf_at(x: np.ndarray, points: np.ndarray) -> np.ndarray:
    sorted_x = np.sort(x)
    positions = np.searchsorted(sorted_x, points, side='right')

    probabilities = positions / len(x)

    return probabilities


def ks_distance(x: np.ndarray, y: np.ndarray) -> float:
    points = np.sort(np.concatenate((x, y)))

    ecdf_x = ecdf_at(x, points)
    ecdf_y = ecdf_at(y, points)

    differences = np.abs(ecdf_x - ecdf_y)

    return float(np.max(differences))

import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    gradient = np.array(gradient, dtype=float)

    mag = np.linalg.norm(gradient)

    if mag == 0:
        direction = np.zeros_like(gradient)
    else:
        direction = gradient / mag

    descent_direction = -direction

    result = {
        "magnitude": float(mag),
        "direction": direction.tolist(),
        "descent_direction": descent_direction.tolist()
    }

    return result
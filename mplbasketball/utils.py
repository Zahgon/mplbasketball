from typing import Literal

import numpy as np

from mplbasketball.court_params import _get_court_params_in_desired_units


def transform(
    x: np.ndarray,
    y: np.ndarray,
    fr: Literal["h", "hl", "hr", "v", "vu", "vd"],
    to: Literal["h", "hl", "hr", "v", "vu", "vd"],
    origin: Literal["center", "top-left", "bottom-left", "top-right", "bottom-right"],
    court_type: Literal["nba", "wnba", "ncaa", "fiba"] = "nba",
) -> tuple[np.ndarray, np.ndarray]:
    """
    Function to transform a set of x, y values to match orientations desired for plotting.

    Parameters:
    -----------
    - x: np.array
        x-coordinates of the data points.
    - y: np.array
        y-coordinates of the data points.
    - fr: str
        Current orientation of the data points. Can be one of 'h', 'hl', 'hr', 'v', 'vu', 'vd'.
    - to: str
        Desired orientation of the data points. Can be one of 'h', 'hl', 'hr', 'v', 'vu', 'vd'.
    - origin: str
        Origin of the court. Can be one of 'center', 'top-left', 'bottom-left', 'top-right', 'bottom-right'.
    - court_type: str
        Court type. Can be one of 'nba', 'wnba', 'ncaa', 'fiba'.

    Returns:
    --------
    - x: np.array
        Transformed x-coordinates.
    - y: np.array
        Transformed y-coordinates.
    """
    pass

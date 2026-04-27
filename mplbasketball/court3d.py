from typing import Literal, Union, Optional, Tuple

import matplotlib as mpl
import matplotlib.lines as lines
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from mplbasketball.court_params import _get_court_params_in_desired_units

Color = Union[Tuple[float, float, float], str]


class Court3D:
    """
    A class to represent a basketball court and facilitate its plotting.

    Attributes:
    - court_type (str): Type of the court, either 'nba', 'wnba', 'ncaa' or 'fiba'.
    - units (str): Units of the court dimensions, either 'ft' or 'm'.
    - court_parameters (dict): Parameters defining the dimensions and characteristics of the court.
    - origin (np.array): The origin point of the court.

    Methods:
    - draw(ax, orientation, half, nrows, ncols, dpi, showaxis, court_color, paint_color, line_color, line_alpha, line_width, hoop_alpha, pad):
        Draws the basketball court according to specified parameters.

    Args:
    - court_type (str): Specifies the type of basketball court ('nba', 'wnba', 'ncaa' or 'fiba'). Defaults to 'nba'.

    Raises:
    - AssertionError: If the provided court_type is not 'nba', 'wnba', 'ncaa' or 'fiba'.
    """

    def __init__(self, court_type="nba", origin=np.array([0.0, 0.0]), units="ft"):
        assert court_type in [
            "nba",
            "wnba",
            "ncaa",
            "fiba",
        ], "Invalid court_type. Please choose from [nba, wnba, ncaa, fiba]"
        assert units in ["ft", "m"], "Invalid units. Please choose from ['ft', 'm']"

        self.court_type = court_type
        self.units = units
        self.court_parameters = _get_court_params_in_desired_units(self.court_type, self.units)
        self.origin = origin

    def draw(
        self,
        ax: Axes,
        showaxis=False,
        court_color="none",
        paint_color="none",
        line_color="black",
        line_alpha=1.0,
        line_width: float = None,
        hoop_alpha=1.0,
        pad=5.0,
    ) -> Union[Tuple[Figure, Axes], Figure]:
        """
        Draws the basketball court according to specified parameters.

        This method allows customization of the court's appearance and can plot either a full court or half-court in horizontal or vertical orientation.

        Args:
        - ax (matplotlib.axes.Axes, optional): The matplotlib axes to draw on. If None, a new figure and axes are created.
        - orientation (str): Orientation of the court. Defaults to 'h'.
        - nrows (int): Number of rows in the subplot grid. Defaults to 1.
        - ncols (int): Number of columns in the subplot grid. Defaults to 1.
        - dpi (int): Dots per inch for the plot. Defaults to 200.
        - showaxis (bool): Whether to show axis on the plot. Defaults to False.
        - court_color (str): Background color of the court. Defaults to 'none'.
        - paint_color (str): Color of the paint area. Defaults to 'none'.
        - line_color (str): Color of the lines on the court. Defaults to 'black'.
        - line_alpha (float): Transparency of court lines. Defaults to 1.
        - line_width (float): Width of the lines on the court. Defaults to 1/6.
        - hoop_alpha (float): Transparency of the hoop. Defaults to 1.
        - pad (float): Padding around the court. Defaults to 5.

        Returns:
            matplotlib.figure.Figure, matplotlib.axes.Axes: The figure and axes objects containing the court plot.

        Raises:
            AssertionError: If orientation is not 'horizontal' or 'vertical', or if dpi is less than 200.
        """
        pass

    def _draw_horizontal_court(
        self, ax: Axes, court_color, paint_color, line_color, line_alpha, line_width, hoop_alpha, pad
    ):
        pass

    def _draw_rectangle(
        self,
        ax: Axes,
        x0: Union[float, int],
        y0: Union[float, int],
        len_x: Union[float, int],
        len_y: Union[float, int],
        line_width,
        line_color,
        line_style,
        face_color,
        alpha,
    ):
        pass

    def _draw_line(
        self,
        ax: Axes,
        x0: Union[float, int],
        y0: Union[float, int],
        dx: Union[float, int],
        dy: Union[float, int],
        line_width,
        line_color,
        line_style,
        alpha,
    ):
        pass

    def _draw_circle(
        self,
        ax: Axes,
        x0: Union[float, int],
        y0: Union[float, int],
        diameter: Union[float, int],
        line_width: Union[float, int],
        line_color: Color,
        line_style,
        face_color,
        alpha,
    ):
        pass

    def _draw_circular_arc(
        self,
        ax: Axes,
        x0: Union[float, int],
        y0: Union[float, int],
        diameter: Union[float, int],
        angle: Union[float, int],
        theta1: Union[float, int],
        theta2: Union[float, int],
        line_width: Union[float, int],
        line_color: Color,
        line_style,
        alpha,
    ):
        pass


def draw_court_3d(
    ax3d,
    showaxis: bool = False,
    court_type: Literal["nba", "wnba", "ncaa", "fiba"] = "nba",
    units: Literal["ft", "m"] = "ft",
    court_color: str = "none",
    paint_color: str = "none",
    line_color: str = "black",
    line_alpha: float = 1.0,
    line_width: float = 2,
    hoop_color: str = "black",
    hoop_alpha: float = 1.0,
    pad: float = 5.0,
    origin: np.ndarray = np.array([0.0, 0.0]),
):
    pass

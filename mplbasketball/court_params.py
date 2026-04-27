from typing import Literal

nba_court_parameters = {
    "court_dims": [94.0, 50.0],
    # Hoop area
    "hoop_distance_from_edge": 5.25,
    "hoop_radius": 0.75,
    # backboard parameters
    "backboard_distance_from_edge": 4.0,
    "backboard_width": 6.0,
    "backboard_height": 3.5,
    "backboard_inner_rect_width": 2.0,
    "backboard_inner_rect_height": 1.5,
    "backboard_inner_rect_from_bottom": 1.0,
    "charge_circle_radius": 4.0,
    "charge_circle_side_length": 3.0,
    # Inbound lines
    "inbound_line_distance_from_edge": 28.0,
    "inbound_line_length": 3.0,
    "outbound_line_distance_from_center": 4.0 + 1 / 12.0,
    "outbound_line_length": 4.0,
    # Outer paint
    "outer_paint_dims": [18.0 + 5 / 6, 16 - 1 / 3],
    # Inner paint
    "inner_paint_dims": [18.0 + 5 / 6, 12 - 1 / 3],
    # Center circle
    "outer_circle_radius": 6.0,
    "inner_circle_radius": 2.0,
    # Three point area
    "three_point_arc_angle": 68.13,
    "three_point_arc_diameter": 47.5,
    "three_point_line_length": 14.0,
    "three_point_side_width": 3.0,
    # Hoop height
    "hoop_height": 10.0,
}

wnba_court_parameters = {
    "court_dims": [94.0, 50.0],
    # Hoop area
    "hoop_distance_from_edge": 5.25,
    "hoop_radius": 0.75,
    # backboard properties
    "backboard_distance_from_edge": 4.0,
    "backboard_width": 6.0,
    "backboard_height": 3.5,
    "backboard_inner_rect_width": 2.0,
    "backboard_inner_rect_height": 1.5,
    "backboard_inner_rect_from_bottom": 1.0,
    # court properties
    "charge_circle_radius": 4.0,
    "charge_circle_side_length": 3.0,
    # Inbound lines
    "inbound_line_distance_from_edge": 28.0,
    "inbound_line_length": 3.0,
    "outbound_line_distance_from_center": 4.0 + 1 / 12.0,
    "outbound_line_length": 4.0,
    # Outer paint
    "outer_paint_dims": [18.0 + 5 / 6, 16 - 1 / 3],
    # Inner paint
    "inner_paint_dims": [18.0 + 5 / 6, 12 - 1 / 3],
    # Center circle
    "outer_circle_radius": 6.0,
    "inner_circle_radius": 2.0,
    # Three point area
    "three_point_arc_angle": 83.51692630710276,
    "three_point_arc_diameter": 44.365,
    "three_point_line_length": 7.75,
    "three_point_side_width": 3.0,
    # Hoop height
    "hoop_height": 10.0,
}

ncaa_court_parameters = {
    "court_dims": [94.0, 50.0],
    # Hoop area
    "hoop_distance_from_edge": 5.25,
    "hoop_radius": 0.75,
    # backboard properties
    "backboard_distance_from_edge": 4.0,
    "backboard_width": 6.0,
    "backboard_height": 3.5,
    "backboard_inner_rect_width": 2.0,
    "backboard_inner_rect_height": 1.5,
    "backboard_inner_rect_from_bottom": 1.0,
    # court properties
    "charge_circle_radius": 4.0,
    "charge_circle_side_length": 3.0,
    # Inbound lines
    "inbound_line_distance_from_edge": 28.0,
    "inbound_line_length": 3.0,
    "outbound_line_distance_from_center": 4.0 + 1 / 12.0,
    "outbound_line_length": 4.0,
    # Outer paint
    "outer_paint_dims": [18.0 + 5 / 6, 12 - 1 / 3],
    # Inner paint
    "inner_paint_dims": [18.0 + 5 / 6, 12 - 1 / 3],
    # Center circle
    "outer_circle_radius": 6.0,
    "inner_circle_radius": 6.0,
    # Three point area
    "three_point_arc_angle": 78.95,
    "three_point_arc_diameter": 44.218,
    "three_point_line_length": 9.4,
    "three_point_side_width": 3.34375,
    # Hoop height
    "hoop_height": 10.0,
}


fiba_court_parameters = {
    "court_dims": [91.8635, 49.2126],
    # Hoop area
    "hoop_distance_from_edge": 5.167,
    "hoop_radius": 0.75,
    # backboard properties
    "backboard_distance_from_edge": 3.937,
    "backboard_width": 6.0,
    "backboard_height": 3.5,
    "backboard_inner_rect_width": 2.0,
    "backboard_inner_rect_height": 1.5,
    "backboard_inner_rect_from_bottom": 1.0,
    # court properties
    "charge_circle_radius": 3.94,
    "charge_circle_side_length": 3.0,
    # Inbound lines
    "inbound_line_distance_from_edge": 27.32,
    "inbound_line_length": 3.0,
    "outbound_line_distance_from_center": 3.9685 + 1 / 12.0,
    "outbound_line_length": 4.0,
    # Outer paint
    "outer_paint_dims": [18.0289 + 5 / 6, 16.08 - 1 / 3],
    # Inner paint
    "inner_paint_dims": [18.0289 + 5 / 6, 12 - 1 / 3],
    # Center circle
    "outer_circle_radius": 5.90551,
    "inner_circle_radius": 5.90551,
    # Three point area
    "three_point_arc_angle": 78.9,
    "three_point_arc_diameter": 44.218,
    "three_point_line_length": 9.4,
    "three_point_side_width": 2.953,
    # Hoop height
    "hoop_height": 10.0,
}


def _get_court_params_in_desired_units(
    court_type: Literal["nba", "wnba", "ncaa", "fiba"], desired_units: Literal["m", "ft"]
):
    """
    Function to convert court parameters to units of choice.
    """
    pass

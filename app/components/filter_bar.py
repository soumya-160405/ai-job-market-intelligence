from dash import dcc
import dash_bootstrap_components as dbc

from utils import (
    get_locations,
    get_roles,
    get_experience
)

locations = get_locations()["clean_location"].tolist()
roles = get_roles()["clean_title"].tolist()
experience = get_experience()["experience_level"].tolist()


def create_filter_bar():

    return dbc.Card(

        dbc.CardBody(

            dbc.Row(

                [

                    dbc.Col(
                        dcc.Dropdown(
                            id="location-filter",
                            options=[{"label": "All Locations", "value": "ALL"}] +
                            [{"label": x, "value": x} for x in locations],
                            value="ALL",
                            clearable=False,
                        ),
                        md=3,
                    ),

                    dbc.Col(
                        dcc.Dropdown(
                            id="experience-filter",
                            options=[{"label": "All Experience", "value": "ALL"}] +
                            [{"label": x, "value": x} for x in experience],
                            value="ALL",
                            clearable=False,
                        ),
                        md=3,
                    ),

                    dbc.Col(
                        dcc.Dropdown(
                            id="role-filter",
                            options=[{"label": "All Roles", "value": "ALL"}] +
                            [{"label": x, "value": x} for x in roles],
                            value="ALL",
                            clearable=False,
                        ),
                        md=3,
                    ),

                    dbc.Col(
                        dbc.Input(
                            id="company-filter",
                            placeholder="Company name...",
                            type="text",
                        ),
                        md=2,
                    ),

                    dbc.Col(
                        dbc.Button(
                            "Apply Filters",
                            id="apply-filters",
                            color="primary",
                            className="w-100",
                            n_clicks=0,
                        ),
                        md=1,
                    ),

                ],
                className="g-2",
            )

        ),
        className="shadow-sm border-0 rounded-4 mb-4",
    )
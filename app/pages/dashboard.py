from dash import html, dcc
import dash_bootstrap_components as dbc

from components.filter_bar import create_filter_bar

layout = dbc.Container(

    [

        html.H2(
            "AI Job Market Intelligence",
            className="fw-bold"
        ),

        html.P(
            "Explore insights from 38,078 cleaned tech job postings across India.",
            className="text-muted mb-4"
        ),

        create_filter_bar(),

        dbc.Row(

            [

                dbc.Col(
                    html.Div(id="total-jobs-card"),
                    md=3
                ),

                dbc.Col(
                    html.Div(id="companies-card"),
                    md=3
                ),

                dbc.Col(
                    html.Div(id="cities-card"),
                    md=3
                ),

                dbc.Col(
                    html.Div(id="skills-card"),
                    md=3
                )

            ],

            className="mb-4"

        ),

        dbc.Row(

            [

                dbc.Col(

                    dbc.Card(

                        dbc.CardBody(

                            dcc.Graph(
                                id="roles-chart",
                                config={
                                    "displayModeBar": False
                                }
                            )

                        ),

                        className="shadow-sm border-0 rounded-4"

                    ),

                    md=6

                ),

                dbc.Col(

                    dbc.Card(

                        dbc.CardBody(

                            dcc.Graph(
                                id="cities-chart",
                                config={
                                    "displayModeBar": False
                                }
                            )

                        ),

                        className="shadow-sm border-0 rounded-4"

                    ),

                    md=6

                )

            ],

            className="mb-4"

        ),

        dbc.Row(

            [

                dbc.Col(

                    dbc.Card(

                        dbc.CardBody(

                            dcc.Graph(
                                id="salary-chart",
                                config={
                                    "displayModeBar": False
                                }
                            )

                        ),

                        className="shadow-sm border-0 rounded-4"

                    ),

                    width=12

                )

            ]

        )

    ],

    fluid=True

)
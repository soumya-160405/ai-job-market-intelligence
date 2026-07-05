from dash import html, dcc
import dash_bootstrap_components as dbc


layout = dbc.Container(

    [

        html.H2(
            "Role Explorer",
            className="fw-bold"
        ),

        html.P(
            "Explore hiring demand, skills, companies, and salary insights for a selected tech role.",
            className="text-muted mb-4"
        ),

        dbc.Row(

            [

                dbc.Col(

                    dcc.Dropdown(
                        id="role-dropdown",
                        placeholder="Select a Role...",
                        clearable=False
                    ),

                    width=12

                )

            ],

            className="mb-4"

        ),

        dbc.Row(

            [

                dbc.Col(
                    html.Div(id="role-total-jobs-card"),
                    md=4
                ),

                dbc.Col(
                    html.Div(id="role-average-salary-card"),
                    md=4
                ),

                dbc.Col(
                    html.Div(id="role-companies-card"),
                    md=4
                ),

            ],

            className="mb-4"

        ),

        dbc.Row(

            [

                dbc.Col(

                    dbc.Card(

                        dbc.CardBody(

                            dcc.Graph(
                                id="role-experience-chart",
                                config={"displayModeBar": False}
                            )

                        ),

                        className="shadow-sm border-0 rounded-4"

                    ),

                    width=12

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
                                id="role-companies-chart",
                                config={"displayModeBar": False}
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
                                id="role-cities-chart",
                                config={"displayModeBar": False}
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
                                id="role-skills-chart",
                                config={"displayModeBar": False}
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
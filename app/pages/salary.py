from dash import html, dcc
import dash_bootstrap_components as dbc

layout = dbc.Container(

    [

        html.H2(
            "Salary Intelligence",
            className="fw-bold"
        ),

        html.P(
            "Analyze salary insights from 7,577 tech jobs with disclosed salaries.",
            className="text-muted mb-4"
        ),

        dbc.Row(

            [

                dbc.Col(html.Div(id="highest-salary-card"), md=3),
                dbc.Col(html.Div(id="average-salary-card"), md=3),
                dbc.Col(html.Div(id="median-salary-card"), md=3),
                dbc.Col(html.Div(id="salary-jobs-card"), md=3),

            ],

            className="mb-4"

        ),

        dbc.Row(

            [

                dbc.Col(

                    dbc.Card(

                        dbc.CardBody(

                            dcc.Graph(
                                id="salary-distribution-chart",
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
                                id="highest-paying-roles-chart",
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
                                id="highest-paying-cities-chart",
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
                                id="salary-vs-experience-chart",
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
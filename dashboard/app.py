# ==========================================
# MOVE — BEYOND THE RIDE
# Main Dashboard Application
# ==========================================

import streamlit as st
import plotly.graph_objects as go

from components import (
    load_css,
    brand_header,
    page_header,
    section_header,
    kpi_row,
    key_finding,
    show_chart,
    takeaways,
    footer,
    NAVY,
    TEAL,
    SAGE,
    AMBER,
    CORAL,
    SLATE
)


# ==========================================
# 01. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MOVE | Beyond the Ride",
    page_icon="🚲",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_css()


# ==========================================
# 02. BRAND HEADER & NAVIGATION
# ==========================================

brand_header()

page = st.radio(
    "Dashboard Navigation",
    [
        "Overview",
        "Mobility Intelligence",
        "Solution Mapping"
    ],
    horizontal=True,
    label_visibility="collapsed",
    key="move_nav"
)


# ==========================================
# 03. OVERVIEW
# ==========================================

if page == "Overview":

    page_header(
        "Chapter 01 / Discover",
        "The City's Hidden Rhythm.",
        "Understanding when, where, and how "
        "Chicago moves through its bike-sharing network."
    )

    kpi_row([
        {
            "label": "Total Recorded Trips",
            "value": "5.55M",
            "caption": "5,552,941 trips started in 2025"
        },
        {
            "label": "Unique Station IDs",
            "value": "2,045",
            "caption": "Harmonized station identities"
        },
        {
            "label": "Peak Month",
            "value": "August",
            "caption": "790,317 recorded trips"
        },
        {
            "label": "Member Share",
            "value": "63.99%",
            "caption": "Share of total recorded trips"
        }
    ])

    section_header(
        "01 / Mobility Overview",
        "A City on the Move",
        "How do mobility patterns differ "
        "across rider categories?"
    )

    left, right = st.columns(2)

    with left:

        fig = go.Figure(
            go.Pie(
                labels=["Member", "Casual"],
                values=[3553481, 1999460],
                hole=0.72,
                marker=dict(
                    colors=[TEAL, AMBER],
                    line=dict(
                        color="#FFFFFF",
                        width=3
                    )
                ),
                textinfo="percent"
            )
        )

        fig.update_layout(
            title="Rider Composition",
            annotations=[
                dict(
                    text="<b>5.55M</b><br>Trips",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=22, color=NAVY)
                )
            ]
        )

        show_chart(
            fig,
            "overview_rider",
            height=380
        )

    with right:

        fig = go.Figure(
            go.Bar(
                x=["Member", "Casual"],
                y=[12.17, 19.88],
                marker_color=[TEAL, AMBER],
                text=["12.17 min", "19.88 min"],
                textposition="outside"
            )
        )

        fig.update_layout(
            title="Average Eligible Trip Duration",
            yaxis_title="Minutes",
            showlegend=False
        )

        fig.update_yaxes(range=[0, 24])

        show_chart(
            fig,
            "overview_duration",
            height=380
        )

    key_finding(
        "01",
        "Different riders, different mobility patterns.",
        "Members account for 63.99% of recorded trips, "
        "while casual riders have a longer average "
        "eligible trip duration of 19.88 minutes.",
        "Operational planning should consider "
        "different rider characteristics rather than "
        "treating all trips equally."
    )

    takeaways([
        {
            "title": "Time Matters",
            "description": (
                "Mobility activity changes across "
                "hours, days, and months."
            )
        },
        {
            "title": "Location Matters",
            "description": (
                "Trip activity is concentrated "
                "in particular community areas."
            )
        },
        {
            "title": "Behavior Matters",
            "description": (
                "Members and casual riders "
                "have different travel patterns."
            )
        }
    ])


# ==========================================
# 04. MOBILITY INTELLIGENCE
# ==========================================

elif page == "Mobility Intelligence":

    page_header(
        "Chapter 02 / Understand & Predict",
        "The Anatomy of Imbalance.",
        "Uncovering hidden station pressures "
        "and anticipating the next hour."
    )

    kpi_row([
        {
            "label": "Station IDs Analyzed",
            "value": "1,150",
            "caption": "Eligible for quadrant analysis"
        },
        {
            "label": "Critical Pressure",
            "value": "86",
            "caption": "High activity and imbalance"
        },
        {
            "label": "Rush Hour Reversal",
            "value": "889",
            "caption": "Opposing morning and evening flows"
        },
        {
            "label": "Forecast Coverage",
            "value": "200",
            "caption": "Selected station IDs"
        }
    ])

    section_header(
        "01 / Station Intelligence",
        "The Popularity Paradox",
        "Does higher activity always mean "
        "higher flow imbalance?"
    )

    left, right = st.columns(2)

    with left:

        fig = go.Figure(
            go.Bar(
                x=[
                    "Critical Pressure",
                    "Hidden Imbalance",
                    "Stable Hub",
                    "Low Pressure"
                ],
                y=[86, 489, 489, 86],
                marker_color=[
                    CORAL,
                    AMBER,
                    SAGE,
                    SLATE
                ],
                text=[86, 489, 489, 86],
                textposition="outside"
            )
        )

        fig.update_layout(
            title="Station Quadrant Distribution",
            yaxis_title="Station IDs",
            showlegend=False
        )

        fig.update_yaxes(range=[0, 580])

        show_chart(
            fig,
            "quadrant_distribution"
        )

    with right:

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                name="Seasonal Naive",
                x=["Arrivals", "Departures", "Net Flow"],
                y=[0.8209, 0.8444, 1.0144],
                marker_color=SLATE
            )
        )

        fig.add_trace(
            go.Bar(
                name="Random Forest",
                x=["Arrivals", "Departures", "Net Flow"],
                y=[0.6432, 0.6408, 0.6886],
                marker_color=TEAL
            )
        )

        fig.update_layout(
            title="Prediction Error Comparison",
            barmode="group",
            yaxis_title="Mean Absolute Error"
        )

        show_chart(
            fig,
            "prediction_comparison"
        )

    key_finding(
        "01",
        "Popularity does not always mean balance.",
        "489 station IDs belong to the Hidden Imbalance "
        "category, exhibiting relatively high imbalance "
        "despite lower activity levels.",
        "Prioritize monitoring based on both activity "
        "and flow imbalance, not popularity alone."
    )

    takeaways([
        {
            "title": "Look Beyond Popularity",
            "description": (
                "Lower-activity locations may "
                "also require operational attention."
            )
        },
        {
            "title": "Direction Changes",
            "description": (
                "Morning and evening flows "
                "can move in opposite directions."
            )
        },
        {
            "title": "Predict with Caution",
            "description": (
                "Random Forest outperforms the baseline, "
                "but net flow predictions remain limited."
            )
        }
    ])


# ==========================================
# 05. SOLUTION MAPPING
# ==========================================

elif page == "Solution Mapping":

    page_header(
        "Chapter 03 / Act",
        "From Imbalance to Impact.",
        "Transforming mobility intelligence "
        "into targeted operational strategies."
    )

    kpi_row([
        {
            "label": "Potential Surplus",
            "value": "440",
            "caption": "Predicted station-hour signals"
        },
        {
            "label": "Potential Deficit",
            "value": "321",
            "caption": "Predicted station-hour signals"
        },
        {
            "label": "Candidate Pairs",
            "value": "540",
            "caption": "Potential redistribution connections"
        },
        {
            "label": "Improved Simulations",
            "value": "39 / 48",
            "caption": "Historical evaluation hours"
        }
    ])

    section_header(
        "01 / Decision Intelligence",
        "Turning Predictions into Action",
        "How can redistribution support "
        "better operational decisions?"
    )

    left, right = st.columns(2)

    with left:

        fig = go.Figure(
            go.Bar(
                x=["0", "5", "10", "20"],
                y=[0, 41.39, 57.95, 57.95],
                marker_color=TEAL,
                text=[
                    "0%",
                    "41.39%",
                    "57.95%",
                    "57.95%"
                ],
                textposition="outside"
            )
        )

        fig.update_layout(
            title="Historical What-if Scenarios",
            xaxis_title="Available Bike Budget",
            yaxis_title="Simulated Reduction (%)",
            showlegend=False
        )

        fig.update_yaxes(range=[0, 75])

        show_chart(
            fig,
            "scenario_comparison"
        )

    with right:

        fig = go.Figure(
            go.Pie(
                labels=[
                    "Improved",
                    "Unchanged",
                    "Worsened"
                ],
                values=[39, 7, 2],
                hole=0.72,
                marker=dict(
                    colors=[SAGE, AMBER, CORAL],
                    line=dict(
                        color="#FFFFFF",
                        width=3
                    )
                ),
                textinfo="percent"
            )
        )

        fig.update_layout(
            title="Historical Simulation Evaluation",
            annotations=[
                dict(
                    text="<b>81.25%</b><br>Improved",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=20, color=NAVY)
                )
            ]
        )

        show_chart(
            fig,
            "simulation_evaluation"
        )

    key_finding(
        "01",
        "More resources do not always mean better results.",
        "In the selected historical case, transferring "
        "seven bikes produced a simulated imbalance "
        "reduction of 57.95%. Increasing the available "
        "budget beyond ten bikes produced no further "
        "reduction.",
        "Verify actual inventory and station capacity "
        "before carrying out redistribution."
    )

    takeaways([
        {
            "title": "Prioritize Intelligently",
            "description": (
                "Different station characteristics "
                "require different strategies."
            )
        },
        {
            "title": "Allocate Efficiently",
            "description": (
                "Match available resources "
                "with estimated redistribution needs."
            )
        },
        {
            "title": "Verify Before Acting",
            "description": (
                "Simulations support decisions but "
                "do not replace operational verification."
            )
        }
    ])


# ==========================================
# 06. FOOTER
# ==========================================

st.caption(
    "Initial dashboard build — annual analytical "
    "summaries. Detailed datasets, geographic maps "
    "and filters will be integrated in the next stage."
)

footer()

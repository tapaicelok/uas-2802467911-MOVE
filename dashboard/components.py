# ==========================================
# MOVE — BEYOND THE RIDE
# Premium Editorial Analytics
# Reusable Dashboard Components
# ==========================================

import streamlit as st

from pathlib import Path
from html import escape


# ==========================================
# 01. DESIGN SYSTEM
# ==========================================

NAVY = "#142E3D"
TEAL = "#267C89"
SAGE = "#78A99B"
AMBER = "#D8AA64"
CORAL = "#CA796D"
SLATE = "#64748B"
BACKGROUND = "#F5F7FA"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"

COLORS = [TEAL, NAVY, SAGE, AMBER, CORAL]

QUADRANT_COLORS = {
    "Critical Pressure": CORAL,
    "Hidden Imbalance": AMBER,
    "Stable Hub": SAGE,
    "Low Pressure": SLATE
}

RIDER_COLORS = {
    "member": TEAL,
    "casual": AMBER
}

SIGNAL_COLORS = {
    "Potential Surplus": SAGE,
    "Potential Deficit": CORAL,
    "Monitor": SLATE
}

MAP_COLOR_SCALE = [
    [0.0, "#EDF5F5"],
    [0.25, "#C4DEDD"],
    [0.50, "#78A99B"],
    [0.75, "#267C89"],
    [1.0, "#142E3D"]
]


# ==========================================
# 02. LOAD GLOBAL CSS
# ==========================================

def load_css():

    css_path = Path(__file__).parent / "styles.css"

    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )


# ==========================================
# 03. BRAND HEADER
# ==========================================

def brand_header():

    st.markdown(
        """
        <div class="brand-header">

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                flex-wrap:wrap;
                gap:12px;
            ">

                <div class="brand-name">
                    M<span class="brand-accent">O</span>VE.
                </div>

                <div style="
                    color:#B5D4DA;
                    font-size:12px;
                    letter-spacing:1px;
                ">
                    CHICAGO / 2025
                </div>

            </div>

            <div class="brand-subtitle">
                MOBILITY OPTIMIZATION & VISUAL EXPLORER
            </div>

            <div style="
                border-top:1px solid #45616E;
                margin-top:22px;
                padding-top:24px;
            ">

                <div style="
                    color:#78A99B;
                    font-size:11px;
                    font-weight:600;
                    letter-spacing:2px;
                    margin-bottom:12px;
                ">
                    URBAN MOBILITY INTELLIGENCE
                </div>

                <div style="
                    color:#FFFFFF;
                    font-size:clamp(28px,4vw,42px);
                    font-weight:800;
                    letter-spacing:-1.5px;
                    line-height:1.2;
                ">
                    Beyond the Ride.
                </div>

                <div style="
                    color:#FFFFFF;
                    font-size:21px;
                    font-weight:500;
                    margin-top:12px;
                    line-height:1.5;
                ">
                    Uncovering Hidden Imbalances
                    in Chicago's Urban Mobility
                </div>

                <div style="
                    color:#B5D4DA;
                    font-size:14px;
                    line-height:1.7;
                    margin-top:12px;
                    max-width:850px;
                ">
                    Discover mobility patterns,
                    anticipate bike flows, and transform
                    insights into smarter operational
                    decisions.
                </div>

            </div>

            <div style="
                border-top:1px solid #45616E;
                margin-top:24px;
                padding-top:16px;
                display:flex;
                justify-content:space-between;
                flex-wrap:wrap;
                gap:8px;
                color:#B5D4DA;
                font-size:11px;
            ">

                <span>Powered by Divvy Trip Data</span>

                <span>January — December 2025</span>

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 04. PAGE HEADER
# ==========================================

def page_header(chapter, title, description):

    st.markdown(
        f"""
        <div class="hero">

            <div class="eyebrow">
                {escape(chapter)}
            </div>

            <div class="hero-title">
                {escape(title)}
            </div>

            <div class="hero-description">
                {escape(description)}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 05. KPI CARDS
# ==========================================

def kpi_card(label, value, caption=""):

    st.markdown(
        f"""
        <div class="kpi-card">

            <div class="kpi-label">
                {escape(str(label))}
            </div>

            <div class="kpi-value">
                {escape(str(value))}
            </div>

            <div class="kpi-caption">
                {escape(str(caption))}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


def kpi_row(metrics):

    columns = st.columns(len(metrics))

    for column, metric in zip(columns, metrics):

        with column:

            kpi_card(
                metric["label"],
                metric["value"],
                metric.get("caption", "")
            )


# ==========================================
# 06. SECTION HEADER
# ==========================================

def section_header(number, title, question):

    st.markdown(
        f"""
        <div class="section-header">

            <div class="section-number">
                {escape(number)}
            </div>

            <div class="section-title">
                {escape(title)}
            </div>

            <div class="section-description">
                {escape(question)}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 07. KEY FINDING & BUSINESS IMPLICATION
# ==========================================

def key_finding(number, title, description,
                implication=""):

    implication_html = ""

    if implication:

        implication_html = f"""
        <div class="business-implication">
            <b>Business implication:</b>
            {escape(implication)}
        </div>
        """

    st.markdown(
        f"""
        <div class="insight">

            <div class="insight-label">
                KEY FINDING / {escape(str(number))}
            </div>

            <div class="insight-title">
                {escape(title)}
            </div>

            <div class="insight-description">
                {escape(description)}
            </div>

            {implication_html}

        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 08. GLOBAL CHART THEME
# ==========================================

def style_chart(fig, height=380):

    fig.update_layout(
        template="plotly_white",

        height=height,

        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,

        colorway=COLORS,

        font=dict(
            family="Inter, Arial, sans-serif",
            size=12,
            color=NAVY
        ),

        title=dict(
            font=dict(
                size=17,
                color=NAVY
            ),
            x=0.02,
            xanchor="left"
        ),

        margin=dict(
            l=45,
            r=25,
            t=60,
            b=55
        ),

        legend=dict(
            orientation="h",
            y=-0.18,
            x=0,
            font=dict(size=11)
        ),

        hoverlabel=dict(
            bgcolor=NAVY,
            font_color=WHITE,
            font_size=12
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor=BORDER,
        zeroline=False,
        automargin=True
    )

    fig.update_yaxes(
        gridcolor=BORDER,
        zeroline=False,
        automargin=True
    )

    return fig


# ==========================================
# 09. DISPLAY INTERACTIVE CHART
# ==========================================

def show_chart(fig, key, height=380):

    fig = style_chart(fig, height)

    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        key=key,
        config={
            "displaylogo": False,
            "responsive": True
        }
    )


# ==========================================
# 10. DISPLAY INTERACTIVE MAP
# ==========================================

def show_map(fig, key, height=500):

    fig.update_layout(
        height=height,

        paper_bgcolor=WHITE,

        font=dict(
            family="Inter, Arial, sans-serif",
            color=NAVY,
            size=12
        ),

        margin=dict(
            l=0,
            r=0,
            t=45,
            b=20
        ),

        title=dict(
            x=0.02,
            font=dict(size=17)
        ),

        hoverlabel=dict(
            bgcolor=NAVY,
            font_color=WHITE
        )
    )

    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        key=key,
        config={
            "displaylogo": False,
            "responsive": True,
            "scrollZoom": True
        }
    )


# ==========================================
# 11. PAGE TAKEAWAYS
# ==========================================

def takeaways(items):

    st.divider()

    st.markdown("### Key Takeaways")

    columns = st.columns(len(items))

    for column, item in zip(columns, items):

        with column:

            st.markdown(
                f"""
                <div style="
                    border-top:3px solid {TEAL};
                    background:{WHITE};
                    padding:20px;
                    border-radius:8px;
                    min-height:140px;
                    box-sizing:border-box;
                ">

                    <div style="
                        color:{NAVY};
                        font-size:17px;
                        font-weight:700;
                        margin-bottom:10px;
                    ">
                        {escape(item["title"])}
                    </div>

                    <div style="
                        color:{SLATE};
                        font-size:13px;
                        line-height:1.7;
                    ">
                        {escape(item["description"])}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


# ==========================================
# 12. DASHBOARD FOOTER
# ==========================================

def footer():

    st.markdown(
        """
        <div class="move-footer">

            <div class="footer-title">
                MOVE — Smarter Mobility.
                Better Decisions.
            </div>

            Beyond the Ride:
            Uncovering Hidden Imbalances
            in Chicago's Urban Mobility.

            <br>

            Data Sources: Divvy Trip Data 2025
            & Chicago Community Areas.

            <br>

            Enterprise Analytics Research Project

        </div>
        """,
        unsafe_allow_html=True
    )

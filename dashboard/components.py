"""Shared layout and Plotly theme for MOVE."""
from contextlib import contextmanager
from html import escape
from pathlib import Path
import streamlit as st

NAVY='#142E3D'; TEAL='#267C89'; SAGE='#78A99B'; AMBER='#D8AA64'; CORAL='#CA796D'; SLATE='#64748B'; WHITE='#FFFFFF'; BORDER='#E2E8F0'
QUADRANT_COLORS={'Critical Pressure':CORAL,'Hidden Imbalance':AMBER,'Stable Hub':TEAL,'Low Pressure':SLATE}
RIDER_COLORS={'member':TEAL,'casual':NAVY}
SIGNAL_COLORS={'Potential Surplus':TEAL,'Potential Deficit':CORAL,'Monitor':'#BCC8CD'}
SCALE=[[0,'#EDF5F5'],[.25,'#C4DEDD'],[.5,SAGE],[.75,TEAL],[1,NAVY]]

def load_css():
    st.html('<style>'+Path(__file__).with_name('styles.css').read_text(encoding='utf-8')+'</style>')

def navigation():
    with st.container(key='move_top'):
        brand, nav = st.columns([2, 3], vertical_alignment='center')

        with brand:
            st.html(
                '<div class="move-brand">'
                '<div class="move-wordmark">M<span>O</span>VE</div>'
                '<div class="move-brand-sub">'
                'Mobility Optimization &amp; Visual Explorer'
                '</div>'
                '</div>'
            )

        with nav:
            page = st.segmented_control(
                'Navigation',
                ['Overview', 'Mobility Intelligence', 'Solution Mapping'],
                default='Overview',
                label_visibility='collapsed',
                key='move_nav',
                width='stretch'
            )

    return page or 'Overview'

def page_header(title,subtitle,period):
    st.html(f'<div class="move-page"><div><h1>{escape(title)}</h1><p>{escape(subtitle)}</p></div><div class="move-period">{escape(period)}</div></div>')

def kpis(items):
    for col,(label,value,note) in zip(st.columns(len(items),gap='small'),items):
        with col:
            st.html(f'<div class="move-kpi"><div class="move-kpi-label">{escape(str(label))}</div><div class="move-kpi-value">{escape(str(value))}</div><div class="move-kpi-note">{escape(str(note))}</div></div>')

@contextmanager
def panel(key,number,title,question=''):
    with st.container(border=True,key=f'move_panel_{key}'):
        st.html(f'<div class="move-panel-header"><span class="move-index">{escape(str(number))}</span><div><div class="move-panel-title">{escape(title)}</div><div class="move-question">{escape(question)}</div></div></div>')
        yield

def insight(finding, implication=''):
    extra=f'<div class="implication"><b>Operational implication:</b> {escape(implication)}</div>' if implication else ''
    st.html(f'<div class="move-insight"><strong>Key finding</strong><br>{escape(finding)}{extra}</div>')

def takeaways(items):
    for title,desc in items:
        st.html(f'<div class="move-takeaway"><b>{escape(title)}</b><br>{escape(desc)}</div>')

def strategy(title,stats,desc,color):
    st.html(f'<div class="move-strategy"><span style="width:4px;border-radius:3px;background:{color};flex-shrink:0"></span><div><b>{escape(title)}</b><div class="move-strategy-stat">{escape(stats)}</div>{escape(desc)}</div></div>')

def chart(fig,key,title=None,height=260,map_chart=False):
    fig.update_layout(template='plotly_white',height=height,paper_bgcolor=WHITE,plot_bgcolor=WHITE,font=dict(family='Inter, Arial, sans-serif',size=11,color=NAVY),colorway=[TEAL,NAVY,SAGE,AMBER,CORAL],margin=dict(l=6 if map_chart else 36,r=6 if map_chart else 15,t=38,b=8 if map_chart else 42),title=dict(text=title or '',font=dict(size=13,color=NAVY),x=.02,xanchor='left'),legend=dict(orientation='h',y=-.18 if not map_chart else 0,x=0,font=dict(size=10),bgcolor='rgba(255,255,255,.85)'),hoverlabel=dict(bgcolor=NAVY,font_color=WHITE,font_size=11))
    if not map_chart:
        fig.update_xaxes(showgrid=False,automargin=True,zeroline=False)
        fig.update_yaxes(gridcolor=BORDER,automargin=True,zeroline=False)
    st.plotly_chart(fig,width='stretch',theme=None,key=key,config={'displaylogo':False,'responsive':True,'scrollZoom':False})

def footer():
    st.html('<div class="move-footer"><b>MOVE — Smarter Mobility. Better Decisions.</b><span>Academic research · Divvy trip data 2025 · Chicago Community Areas</span></div>')
    st.caption('Historical analysis, not live inventory. Predictions and simulations are decision-support estimates. Data: [Divvy System Data](https://divvybikes.com/system-data) · [Divvy Data License](https://divvybikes.com/data-license-agreement) · [Chicago Data Portal](https://data.cityofchicago.org/).')

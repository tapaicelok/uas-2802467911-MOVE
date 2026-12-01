"""MOVE: 3-page landscape dashboard using the final notebook outputs."""
from pathlib import Path
import json
import calendar
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from components import (NAVY,TEAL,SAGE,AMBER,CORAL,SLATE,QUADRANT_COLORS,RIDER_COLORS,SIGNAL_COLORS,SCALE,load_css,navigation,page_header,kpis,panel,insight,takeaways,strategy,chart,footer)

st.set_page_config(page_title='MOVE | Urban Mobility Intelligence',page_icon='🚲',layout='wide',initial_sidebar_state='collapsed')
DATA = Path(__file__).resolve().parent / 'data'
DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
MONTHS=['Full year']+list(calendar.month_name)[1:]

@st.cache_data(show_spinner=False)
def csv(name):
    return pd.read_csv(DATA/f'{name}_2025.csv',dtype={'station_id':str})

@st.cache_data(show_spinner=False)
def pq(name):
    d=pd.read_parquet(DATA/f'{name}_2025.parquet')
    if 'hour_timestamp' in d: d['hour_timestamp']=pd.to_datetime(d['hour_timestamp'])
    for c in ['station_id','station_id_source','station_id_destination']:
        if c in d: d[c]=d[c].astype(str)
    return d

@st.cache_data(show_spinner=False)
def geography():
    g=json.loads((DATA/'chicago_community_areas.geojson').read_text(encoding='utf-8'))
    for f in g['features']:
        f['properties']['community']=f['properties']['community'].strip().casefold()
    return g

def heatmap(hourly,month):
    d=hourly.copy(); d['start_date']=pd.to_datetime(d['start_date'])
    if month: d=d[d.start_date.dt.month==month]
    matrix=d.pivot_table(index='day',columns='start_hour',values='total_trips',aggfunc='mean').reindex(index=DAYS,columns=range(24))
    return go.Figure(go.Heatmap(z=matrix.values,x=list(range(24)),y=[x[:3] for x in DAYS],colorscale=SCALE,colorbar=dict(thickness=8,len=.7),hovertemplate='%{y} %{x}:00<br>Avg trips %{z:,.1f}<extra></extra>')).update_layout(yaxis=dict(autorange='reversed'),xaxis=dict(dtick=4,title='Hour (Chicago)'))

def community_map(zones):
    g=geography(); d=zones.copy(); d['key']=d.origin_zone.str.strip().str.casefold()
    keys=pd.DataFrame({'key':[f['properties']['community'] for f in g['features']]})
    d=keys.merge(d,on='key',how='left'); d['origin_zone']=d.origin_zone.fillna(d.key.str.title()); d['total_trips']=d.total_trips.fillna(0)
    fig=px.choropleth_map(d,geojson=g,locations='key',featureidkey='properties.community',color='total_trips',hover_name='origin_zone',hover_data={'key':False,'total_trips':':,'},color_continuous_scale=SCALE,map_style='carto-positron',center={'lat':41.84,'lon':-87.68},zoom=9.2,opacity=.72,labels={'total_trips':'Trips'})
    fig.update_layout(coloraxis_colorbar=dict(thickness=8,len=.6,title='Trips'))
    return fig

def sankey(od):
    d=od.nlargest(10,'total_trips').copy(); a=list(d.origin_zone.unique()); b=list(d.destination_zone.unique()); labels=a+b
    links=dict(source=[a.index(v) for v in d.origin_zone],target=[len(a)+b.index(v) for v in d.destination_zone],value=d.total_trips.tolist(),color='rgba(38,124,137,.22)')
    return go.Figure(go.Sankey(node=dict(label=labels,pad=13,thickness=10,color=[TEAL]*len(a)+[NAVY]*len(b)),link=links))

def overview():
    monthly=csv('monthly_mobility'); rider=csv('rider_summary'); total=int(monthly.total_trips.sum()); peak=monthly.loc[monthly.total_trips.idxmax()]; member=rider.set_index('member_casual').loc['member']
    page_header('Chicago Urban Mobility Overview','Discover when, where, and how Chicago moves.','JAN – DEC 2025')
    kpis([('Recorded trips',f'{total/1e6:.2f}M',f'{total:,} trips started in 2025'),('Unique station IDs','2,045','Harmonized IDs; not physical-station count'),('Peak month',calendar.month_name[int(peak.month)],f'{int(peak.total_trips):,} trips'),('Member share',f'{member.trip_share:.2f}%','Share of recorded trips')])
    left,right=st.columns([1.15,1],gap='medium')
    with left:
        with panel('rhythm','01','The Rhythm of the City','When does Chicago move the most?'):
            month_name=st.selectbox('Month — heatmap & spatial flow',MONTHS,key='ov_month'); month=MONTHS.index(month_name)
            a,b=st.columns(2)
            with a:
                f=go.Figure(go.Scatter(x=monthly.month_name,y=monthly.total_trips,mode='lines+markers',line=dict(color=TEAL,width=2.5),fill='tozeroy',fillcolor='rgba(38,124,137,.12)',hovertemplate='%{x}<br>%{y:,} trips<extra></extra>'))
                f.add_annotation(x=peak.month_name,y=peak.total_trips,text=f'{int(peak.total_trips):,}',showarrow=True,arrowhead=0,yshift=8,font=dict(size=10)); f.update_yaxes(tickformat='~s',rangemode='tozero')
                chart(f,'ov_trend','Monthly trips · full year',250)
            with b:
                chart(heatmap(csv('hourly_mobility'),month),'ov_heat','Average trips by day & hour',250)
            insight('August is the annual peak (790,317 trips). The full-year hourly profile peaks on Thursday at 17:00.','Plan staffing and monitoring around high-activity periods. Monthly heatmaps use recorded hours.')
        with panel('where','02','Where the City Moves','Where are trips concentrated and how do riders move between areas?'):
            if month:
                zones=csv('zone_monthly'); zones=zones[zones.start_month==month][['origin_zone','total_trips']]; od=pq('origin_destination'); od=od[(od.start_month==month)&(od.flow_type=='Inter-zone')].groupby(['origin_zone','destination_zone'],as_index=False).total_trips.sum()
            else:
                zones=csv('zone_activity'); od=csv('od_flows')
            a,b=st.columns([1,1])
            with a: chart(community_map(zones),'ov_map','Trips by origin community',325,True)
            with b: chart(sankey(od),'ov_sankey','Top 10 inter-zone flows',325)
            top=zones.nlargest(1,'total_trips').iloc[0]; lead=od.nlargest(1,'total_trips').iloc[0]
            insight(f'{top.origin_zone} leads the selected period with {int(top.total_trips):,} departures. The leading inter-zone flow is {lead.origin_zone} → {lead.destination_zone} ({int(lead.total_trips):,} trips).','Prioritize high-activity areas and directional flows. Annual mapped trips: 59.49% inter-zone, 40.51% intra-zone.')
    with right:
        with panel('riders','03','Two Riders, Two Cities','How do member and casual riders behave differently? · full-year data'):
            a,b=st.columns(2)
            with a:
                f=go.Figure(go.Pie(labels=rider.member_casual.str.title(),values=rider.total_trips,hole=.7,marker=dict(colors=[RIDER_COLORS[x] for x in rider.member_casual]),textinfo='percent',sort=False)); f.add_annotation(text='63.99%<br>Member',x=.5,y=.5,showarrow=False,font=dict(size=14,color=NAVY)); chart(f,'ov_donut','Rider composition',235)
            with b:
                bins=csv('rider_duration_bins'); f=go.Figure()
                for r in ['member','casual']:
                    d=bins[bins.member_casual==r]; values=np.repeat(d.duration_bin.to_numpy()+.5,d['count'].astype(int).to_numpy()); f.add_trace(go.Violin(y=values,name=r.title(),line_color=RIDER_COLORS[r],fillcolor=RIDER_COLORS[r],opacity=.65,box_visible=True,meanline_visible=True,points=False,spanmode='hard',showlegend=False))
                f.update_yaxes(title='Minutes',range=[0,62]); chart(f,'ov_violin','Trip duration · sampled, binned',235)
            day=st.segmented_control('Rider day type',['Weekday','Weekend'],default='Weekday',key='ov_day') or 'Weekday'; d=csv('rider_hourly'); d=d[d.day_type==day]
            f=px.line(d,x='start_hour',y='hourly_share',color='member_casual',color_discrete_map=RIDER_COLORS,labels={'hourly_share':'Share (%)','start_hour':'Hour','member_casual':'Rider'}); f.update_xaxes(dtick=4); chart(f,'ov_hourly',f'{day} rider activity profile',225)
            insight('Members contribute 63.99% of trips. Casual riders average 19.88 minutes vs 12.17 for members (eligible trips).','Adapt service planning to commuting-like weekday peaks and weekend leisure patterns. Violin uses 1-minute bins of the original eligible duration sample (1–60 min).')
        with panel('ov_take','04','Key Takeaways'):
            takeaways([('Time matters','Prepare around peak hours and seasonal changes.'),('Direction matters','Monitor high-activity areas and flows between them.'),('Behavior matters','Different rider groups exhibit different trip patterns.')])

def point_map(d,color,colors,hover,zoom=9.5):
    d=d.dropna(subset=['latitude','longitude']).copy()
    return px.scatter_map(d,lat='latitude',lon='longitude',color=color,color_discrete_map=colors,hover_name='station_name',hover_data=hover,map_style='carto-positron',center={'lat':41.88,'lon':-87.65},zoom=zoom).update_traces(marker_size=7,marker_opacity=.75)

def mobility():
    q=csv('popularity_paradox'); rev=csv('rush_hour_reversal'); summary=csv('station_quadrant_summary'); test=csv('test_metrics')
    page_header('Mobility Intelligence','Understand station imbalance and anticipate the next hour.','2025 · HISTORICAL ANALYSIS')
    kpis([('Station IDs analyzed',f'{len(q):,}','Quadrant analysis'),('Critical Pressure',str(int((q.quadrant=='Critical Pressure').sum())),'High activity & imbalance'),('Rush hour reversal',f'{len(rev):,}','Opposing annual weekday flows'),('Forecast coverage','200','Selected station IDs')])
    left,right=st.columns([1.15,1],gap='medium')
    with left:
        with panel('quadrant','01','The Popularity Paradox','Does higher activity always mean higher flow imbalance?'):
            groups=st.multiselect('Station groups',list(QUADRANT_COLORS),default=list(QUADRANT_COLORS),key='mi_groups'); filtered=q[q.quadrant.isin(groups)]
            a,b=st.columns(2)
            with a:
                f=px.scatter(filtered,x='total_activity',y='imbalance_percentage',color='quadrant',color_discrete_map=QUADRANT_COLORS,hover_name='station_name',hover_data=['station_id','community_area'],labels={'total_activity':'Annual activity','imbalance_percentage':'Imbalance (%)','quadrant':'Group'},log_x=True); f.add_vline(x=q.total_activity.median(),line_dash='dash',line_color=SLATE); f.add_hline(y=q.imbalance_percentage.median(),line_dash='dash',line_color=SLATE); f.update_traces(marker=dict(size=6,opacity=.65)); chart(f,'mi_scatter','Activity vs. imbalance',300)
            with b:
                chart(point_map(filtered,'quadrant',QUADRANT_COLORS,['station_id','imbalance_percentage']),'mi_map','Station pressure map',300,True)
            insight('489 Hidden Imbalance IDs average 79.63% imbalance; 86 Critical Pressure IDs combine high activity and high imbalance.','Monitor imbalance as well as activity. Groups are relative to the full-year medians, not stockout categories.')
        with panel('reversal','02','The Rush Hour Reversal','How does weekday morning flow differ from evening flow?'):
            n=st.slider('Number of station IDs',5,15,7,key='mi_rev_n'); r=rev.nlargest(n,'reversal_strength').copy(); r['label']=r.station_name.fillna(r.station_id)+' · '+r.station_id
            f=go.Figure(); f.add_bar(y=r.label,x=r.morning_net_flow,orientation='h',name='Morning (07–09)',marker_color=TEAL); f.add_bar(y=r.label,x=r.evening_net_flow,orientation='h',name='Evening (16–18)',marker_color=NAVY); f.update_layout(barmode='relative',yaxis=dict(autorange='reversed',tickfont=dict(size=9))); f.add_vline(x=0,line_color=SLATE); chart(f,'mi_rev','Annual weekday net flow',315)
            insight(f'{len(rev):,} of {len(q):,} IDs show opposing morning and evening flow direction.','Adjust checks and potential transfers to time of day. Values are annual sums, not single-day inventories.')
    with right:
        with panel('predict','03','Anticipating the Next Hour','How reliable is one-hour-ahead Random Forest prediction?'):
            p=pq('prescriptive_data'); ids=p[['station_id','station_name']].drop_duplicates('station_id').set_index('station_id').station_name.to_dict(); options=['All 200 IDs']+sorted(ids,key=lambda x:str(ids[x])); station=st.selectbox('Forecast station',options,format_func=lambda x:x if x=='All 200 IDs' else f'{ids[x]} ({x})',key='mi_station')
            a,b=st.columns(2)
            with a: target=st.selectbox('Target',['Arrivals','Departures','Net flow'],key='mi_target')
            with b: dates=st.date_input('Test period',value=(pd.Timestamp('2025-11-01').date(),pd.Timestamp('2025-12-30').date()),min_value=pd.Timestamp('2025-11-01').date(),max_value=pd.Timestamp('2025-12-30').date(),key='mi_dates')
            subset=p if station=='All 200 IDs' else p[p.station_id==station]; subset=subset.assign(day=subset.hour_timestamp.dt.normalize()); col_a={'Arrivals':'arrivals','Departures':'departures','Net flow':'actual_net_flow'}[target]; col_p={'Arrivals':'predicted_arrivals','Departures':'predicted_departures','Net flow':'predicted_net_flow'}[target]; daily=subset.groupby('day').agg(actual=(col_a,'sum'),predicted=(col_p,'sum'),n=(col_a,'size')); daily=daily[daily.n==(4800 if station=='All 200 IDs' else 24)]; daily=daily.reindex(pd.date_range('2025-11-01','2025-12-30')); dr=list(dates) if isinstance(dates,(tuple,list)) else [dates]; start=dr[0] if dr else pd.Timestamp('2025-11-01').date(); end=dr[-1] if dr else start; daily=daily.loc[str(start):str(end)]
            f=go.Figure(); f.add_scatter(x=daily.index,y=daily.actual,name='Actual',mode='lines',line=dict(color=NAVY),connectgaps=False); f.add_scatter(x=daily.index,y=daily.predicted,name='Random Forest',mode='lines',line=dict(color=TEAL,dash='dot'),connectgaps=False); chart(f,'mi_actual','Actual vs. predicted · complete days',245)
            a,b=st.columns(2)
            with a:
                f=px.bar(test,x='Target',y='MAE',color='Model',barmode='group',color_discrete_map={'Seasonal Naive':SLATE,'Random Forest':TEAL}); chart(f,'mi_mae','Test MAE · all IDs',230)
            with b:
                imp=csv('feature_importance'); model='Departures' if target=='Departures' else 'Arrivals'; imp=imp.nlargest(5,model).sort_values(model); f=go.Figure(go.Bar(x=imp[model]*100,y=imp.feature.str.replace('_',' '),orientation='h',marker_color=TEAL)); f.update_xaxes(title='Importance (%)'); f.update_yaxes(tickfont=dict(size=9)); chart(f,'mi_imp',f'{model} · top features',230)
            rf=test[test.Model=='Random Forest'].set_index('Target'); st.dataframe(rf[['MAE','RMSE','R2']].round(4),width='stretch',height=145)
            insight('Random Forest reduces test MAE vs Seasonal Naive for all three targets. Net flow R² is only 0.1304.','Use forecasts to prioritize checks, not to infer current inventory. Missing or incomplete days are not connected; model evaluation covers the full test set.')
        with panel('mi_take','04','Key Takeaways'):
            takeaways([('Popularity is not everything','Flow imbalance adds an operational perspective.'),('Direction changes over time','Morning and evening patterns need different attention.'),('Prediction supports decisions','Use the forecast alongside operational verification.')])

def simulate(hour_pairs,budget):
    """Same greedy ordering and quantity limits as the final notebook."""
    p=hour_pairs.sort_values(['quantity_destination','distance_km'],ascending=[False,True]); supply=dict(zip(p.station_id_source,p.quantity_source)); demand=dict(zip(p.station_id_destination,p.quantity_destination)); out=[]
    for r in p.itertuples(index=False):
        s,d=r.station_id_source,r.station_id_destination; moved=int(min(supply[s],demand[d],budget))
        if moved>0:
            out.append(dict(source_id=s,destination_id=d,source_station=r.station_name_source,destination_station=r.station_name_destination,distance_km=r.distance_km,bikes_moved=moved,latitude_source=r.latitude_source,longitude_source=r.longitude_source,latitude_destination=r.latitude_destination,longitude_destination=r.longitude_destination)); supply[s]-=moved; demand[d]-=moved; budget-=moved
        if budget==0: break
    return pd.DataFrame(out,columns=['source_id','destination_id','source_station','destination_station','distance_km','bikes_moved','latitude_source','longitude_source','latitude_destination','longitude_destination'])

def transfer_map(signals,transfers):
    f=go.Figure();
    for status,c in SIGNAL_COLORS.items():
        if status=='Monitor': continue
        d=signals[signals.redistribution_status==status].dropna(subset=['latitude','longitude']); f.add_trace(go.Scattermap(lat=d.latitude,lon=d.longitude,mode='markers',marker=dict(size=10,color=c),name=status,text=d.station_name,hovertemplate='%{text}<extra></extra>'))
    for i,r in enumerate(transfers.itertuples(index=False)):
        f.add_trace(go.Scattermap(lat=[r.latitude_source,r.latitude_destination],lon=[r.longitude_source,r.longitude_destination],mode='lines',line=dict(color=NAVY,width=3),name=f'{r.bikes_moved} bikes',showlegend=False,hovertemplate=f'{r.source_station} → {r.destination_station}<br>{r.bikes_moved} bikes · {r.distance_km:.2f} km<extra></extra>'))
    coords=signals.dropna(subset=['latitude','longitude']); center={'lat':float(coords.latitude.mean()),'lon':float(coords.longitude.mean())} if len(coords) else {'lat':41.88,'lon':-87.65}; f.update_layout(map=dict(style='carto-positron',center=center,zoom=11 if len(coords) else 9.5)); return f

def solutions():
    p=pq('prescriptive_data'); pairs=pq('redistribution_pairs'); eligible=pq('redistribution_signals'); summary=csv('redistribution_summary').set_index('redistribution_status'); q=csv('station_quadrant_summary'); strategies=csv('station_strategies'); evaluation=csv('redistribution_simulation_evaluation'); reliability=csv('redistribution_signal_evaluation'); improved=int((evaluation.imbalance_reduction>1e-9).sum()); worse=int((evaluation.imbalance_reduction< -1e-9).sum()); same=len(evaluation)-improved-worse
    page_header('Solution Mapping','Turn mobility intelligence into targeted operational decisions.','NOV – DEC 2025 · HISTORICAL TEST')
    kpis([('Potential surplus',f"{int(summary.loc['Potential Surplus','total_observations']):,}",'Predicted station-hour signals'),('Potential deficit',f"{int(summary.loc['Potential Deficit','total_observations']):,}",'Predicted station-hour signals'),('Candidate pairs',f'{len(pairs):,}','Eligible source–destination pairs'),('Improved simulations',f'{improved}/{len(evaluation)}','Selected historical candidate hours')])
    times=pd.DatetimeIndex(p.hour_timestamp.drop_duplicates().sort_values()); days=list(pd.Index(times.date).unique()); default=pd.Timestamp('2025-11-19').date(); a,b,c=st.columns([1,1,2]);
    with a: date=st.selectbox('Historical date (Chicago)',days,index=days.index(default) if default in days else 0,key='sol_date')
    with b:
        hours=[int(t.hour) for t in times[times.date==date]]; hour=st.selectbox('Hour',hours,index=hours.index(15) if 15 in hours else 0,format_func=lambda h:f'{h:02}:00',key=f'sol_hour_{date}')
    selected=pd.Timestamp(date)+pd.Timedelta(hours=hour); current=p[p.hour_timestamp==selected]; ep=eligible[eligible.hour_timestamp==selected]; hp=pairs[pairs.hour_timestamp==selected]; threshold=float(csv('redistribution_threshold').decision_threshold.iloc[0]);
    with c: st.caption(f'Historical forecast · {selected:%d %b %Y, %H:%M} · threshold ±{threshold:.2f} bikes. {len(hp)} candidate pair(s).')
    left,right=st.columns([1.05,1],gap='medium')
    with left:
        with panel('strategy','01','Different Stations, Different Solutions','Annual station quadrants · distinct operational priorities'):
            for r in q.merge(strategies,on='quadrant').itertuples(index=False):
                strategy(r.quadrant,f'{int(r.station_count)} IDs · {r.avg_imbalance:.2f}% avg. imbalance · {r.priority}',r.recommended_strategy,QUADRANT_COLORS[r.quadrant])
            insight('High imbalance exists in low-activity locations too.','Apply quadrant-specific strategies; annual groups are retrospective, not the per-hour transfer rule.')
        with panel('signals','02','Where Should We Act?','Forecast signals at the selected historical hour'):
            counts=current.redistribution_status.value_counts(); a,b=st.columns(2)
            with a: st.metric('Potential surplus',int(counts.get('Potential Surplus',0)))
            with b: st.metric('Potential deficit',int(counts.get('Potential Deficit',0)))
            chart(point_map(current,'redistribution_status',SIGNAL_COLORS,['station_id','predicted_net_flow']),'sol_signalmap','Station-hour forecast signals',355,True)
            f=go.Figure(go.Bar(x=['Deficit','Surplus'],y=[int(counts.get('Potential Deficit',0)),int(counts.get('Potential Surplus',0))],marker_color=[CORAL,TEAL],text=[int(counts.get('Potential Deficit',0)),int(counts.get('Potential Surplus',0))],textposition='auto')); f.update_yaxes(rangemode='tozero',dtick=1 if max(counts.get('Potential Deficit',0),counts.get('Potential Surplus',0))<10 else None); chart(f,'sol_distribution','Actionable signals · selected hour',190)
            st.caption(f"Monitor: {int(counts.get('Monitor',0)):,} IDs (not shown in the actionable-signal chart).")
            insight(f'{int(counts.get("Potential Surplus",0))} surplus and {int(counts.get("Potential Deficit",0))} deficit signals in this hour.','Check actual inventory before action. Monitor does not guarantee balance.')
            st.caption('Only stations with valid coordinates appear on the map. Ambiguous station names are excluded from transfer candidates.')
    with right:
        with panel('lab','03','The Redistribution Lab','What if the number of bikes we can move changes?'):
            budget=st.slider('Available bike budget',0,20,10,1,key='sol_budget'); transfers=simulate(hp,budget); moved=int(transfers.bikes_moved.sum()); initial=float(ep.predicted_net_flow.abs().sum()); remaining=max(0,initial-2*moved); reduction=100*(initial-remaining)/initial if initial else 0
            a,b,c=st.columns(3)
            with a: st.metric('Bikes moved',moved)
            with b: st.metric('Reduction',f'{reduction:.2f}%')
            with c: st.metric('Unused budget',budget-moved)
            if hp.empty: st.info('No feasible source–destination pair at this hour. Choose another date/hour to explore transfers.')
            chart(transfer_map(ep,transfers),'sol_transfermap','Simulated transfer connections',290,True)
            a,b=st.columns(2)
            with a:
                f=go.Figure(go.Bar(x=['Before','After'],y=[initial,remaining],marker_color=[SLATE,TEAL],text=[f'{initial:.2f}',f'{remaining:.2f}'],textposition='auto')); f.update_yaxes(rangemode='tozero'); chart(f,'sol_before','Estimated imbalance',205)
            with b:
                budgets=list(range(21)); reductions=[100*2*simulate(hp,x).bikes_moved.sum()/initial if initial else 0 for x in budgets]; f=go.Figure(go.Scatter(x=budgets,y=reductions,mode='lines',line=dict(color=TEAL,width=2.5),fill='tozeroy',fillcolor='rgba(38,124,137,.1)')); f.add_scatter(x=[budget],y=[reduction],mode='markers',marker=dict(color=NAVY,size=9),showlegend=False); f.update_layout(showlegend=False,xaxis_title='Bike budget',yaxis_title='Reduction (%)'); chart(f,'sol_curve','Budget vs. impact',205)
            if not transfers.empty:
                st.dataframe(transfers[['source_station','destination_station','bikes_moved','distance_km']].round(2),hide_index=True,width='stretch',height=min(210,35*(len(transfers)+1)+4))
            insight(f'{moved} of {budget} available bikes are allocated, reducing the estimated eligible-signal imbalance from {initial:.2f} to {remaining:.2f} ({reduction:.2f}%).','Greedy allocation uses same-hour candidates within 0.05–3 km straight-line distance. Not actual stock, cost or vehicle routing; verify feasibility.')
        with panel('evaluation','04','Does the Strategy Work?','Historical evaluation · 48 candidate hours · 10-bike budget'):
            a,b=st.columns(2)
            with a:
                f=go.Figure(go.Pie(labels=['Improved','Unchanged','Worsened'],values=[improved,same,worse],hole=.67,marker=dict(colors=[TEAL,SLATE,CORAL]),textinfo='percent')); f.add_annotation(text=f'{improved/len(evaluation):.2%}<br>Improved',x=.5,y=.5,showarrow=False,font=dict(size=13,color=NAVY)); chart(f,'sol_eval','Simulation outcomes',210)
            with b:
                f=go.Figure(); f.add_bar(x=reliability.status.str.replace('Potential ',''),y=reliability.precision_pct,name='Precision',marker_color=TEAL); f.add_bar(x=reliability.status.str.replace('Potential ',''),y=reliability.recall_pct,name='Recall',marker_color=CORAL); f.update_layout(barmode='group',yaxis=dict(range=[0,100],ticksuffix='%')); chart(f,'sol_reliability','Signal precision & recall',210)
            insight(f'{improved}/{len(evaluation)} selected hours improve in historical simulation; {worse} worsen. Recall is only 7.99% (surplus) and 6.11% (deficit).','81.25% is conditional on those evaluated hours, not model accuracy. Verify before acting.')
        with panel('sol_take','05','Key Takeaways'):
            takeaways([('Prioritize intelligently','Different stations require different strategies.'),('Allocate efficiently','Budget increases may produce no extra benefit.'),('Verify before acting','Use actual inventory and capacity before a transfer.')])

load_css()
page=navigation()
try:
    if page=='Overview': overview()
    elif page=='Mobility Intelligence': mobility()
    else: solutions()
except FileNotFoundError as e:
    st.error(f'Missing dashboard data: {Path(e.filename).name if e.filename else str(e)}. Upload the supplied dashboard/data folder.')
footer()

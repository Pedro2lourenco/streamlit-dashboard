import numpy as np
import pandas as pd
import streamlit as stl
import plotly.express as px

stl.set_page_config(page_title="Spotify Dashboard", page_icon="🎧", layout="wide")
stl.title("Pedro's Spotify Dashboard")
stl.markdown("---")

df = pd.read_json(r'StreamingHistory_music_0.json')

df['endTime'] = pd.to_datetime(df['endTime'])

col1, col2, col3 = stl.columns(3)


horas_totais = round(df['msPlayed'].sum() / 1000 / 3600, 1)
artistas_unicos = df['artistName'].nunique()
musicas_unicas = df['trackName'].nunique()


col1.metric("Hours played", f"{horas_totais}h")
col2.metric("Artists", artistas_unicos) 
col3.metric("Top Musics", musicas_unicas)

stl.markdown("<br>", unsafe_allow_html=True)

col_artist, col_music = stl.columns(2)

colorspotify = '#1DB954' 

with col_artist:
    stl.subheader("#10 Artists")

    artists = df.groupby('artistName').size().sort_values(ascending=False).head(10).reset_index(name='Plays')

    fig_art = px.bar(artists, x='Plays', y='artistName', orientation='h',color_discrete_sequence=[colorspotify])

    fig_art.update_layout(yaxis={'categoryorder':'total ascending'}, xaxis_title="", yaxis_title="", plot_bgcolor="rgba(0,0,0,0)")

    stl.plotly_chart(fig_art, use_container_width=True)

with col_music:
    stl.subheader("#10 Musics")

    topmusics = df.groupby('trackName').size().sort_values(ascending=False).head(10).reset_index(name='Plays')
    
    fig_mus = px.bar(topmusics, x='Plays', y='trackName', orientation='h',color_discrete_sequence=[colorspotify])

    fig_mus.update_layout(yaxis={'categoryorder':'total ascending'},xaxis_title="", yaxis_title="", plot_bgcolor="rgba(0,0,0,0)")

    stl.plotly_chart(fig_mus, use_container_width=True)

stl.markdown("---")

col_mes, col_hora = stl.columns(2)

with col_mes:
    stl.subheader("Hours played by month")
    
    df['mes'] = df['endTime'].dt.to_period('M').astype(str)
    timemonth = df.groupby('mes')['msPlayed'].sum().reset_index()
    timemonth['horas_ouvidas'] = (timemonth['msPlayed'] / 1000 / 3600)
    
    
    fig_month = px.line(timemonth, x='mes', y='horas_ouvidas', markers=True,color_discrete_sequence=[colorspotify])

    fig_month.update_layout(xaxis_title="Month", yaxis_title="Hours", plot_bgcolor="rgba(0,0,0,0)")

    stl.plotly_chart(fig_month, use_container_width=True)

with col_hora:
    stl.subheader("Executions by hour")
    df['hora'] = df['endTime'].dt.hour

    hours = df.groupby('hora').size().reset_index(name='Executions')
    
    
    fig_hour = px.area(hours, x='hora', y='Executions',color_discrete_sequence=[colorspotify])
    fig_hour.update_layout(xaxis_title="Hour of the Day", yaxis_title="Number of Plays", xaxis=dict(tickmode='linear', tick0=0, dtick=2), plot_bgcolor="rgba(0,0,0,0)")
    stl.plotly_chart(fig_hour, use_container_width=True)

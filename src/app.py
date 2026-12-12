import streamlit as st
import osmnx as ox
import folium
from streamlit_folium import st_folium

st.set_page_config(layout="wide")
st.title("Análise da Malha Viária")

@st.cache_resource
def carregar_grafo(local):
    return ox.graph_from_place(local, network_type='drive')

local = st.sidebar.text_input("Digite a cidade:", "Pilar do Sul, São Paulo, Brazil")

if local:
    with st.spinner("Carregando malha viária..."):
        try:
            G = carregar_grafo(local)
            st.success(f"Grafo carregado com {len(G.nodes)} nós e {len(G.edges)} arestas.")
            
            # Converte as ruas (arestas) do grafo para formato geográfico
            _, edges = ox.graph_to_gdfs(G)
            
            # Calcula o ponto central do mapa
            centro = [edges.geometry.centroid.y.mean(), edges.geometry.centroid.x.mean()]
            
            # Cria o mapa escuro e desenha a malha viária
            # Cria o mapa e desenha a malha viária
            m = folium.Map(location=centro, zoom_start=13, tiles="OpenStreetMap")
            folium.GeoJson(
                edges[['geometry']],
                style_function=lambda x: {'color': '#0055ff', 'weight': 1.5, 'opacity': 0.8}
            ).add_to(m)
            
            # Exibe o mapa na tela do Streamlit
            st_folium(m, width=1100, height=600, returned_objects=[])
            
        except Exception as e:
            st.error(f"Não foi possível carregar o mapa para '{local}'. Tente especificar Estado e País. Detalhe: {e}")

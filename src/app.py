import streamlit as st
import osmnx as ox
import folium
from streamlit_folium import st_folium

st.set_page_config(layout="wide")
st.title("Análise da Malha Viária")

# Cache para evitar baixar o mapa toda hora que interagir com a tela
@st.cache_resource
def carregar_grafo(cidade):
    return ox.graph_from_place(cidade, network_type='drive')

cidade = st.sidebar.text_input("Digite a cidade:", "São Paulo, Brazil")

if cidade:
    with st.spinner("Carregando malha viária..."):
        G = carregar_grafo(cidade)
        st.success(f"Grafo carregado com {len(G.nodes)} nós e {len(G.edges)} arestas.")
        
        # Aqui entrará o código para plotar o mapa com folium e exibir com st_folium

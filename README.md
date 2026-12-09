
# Análise de Rotas Urbanas em SP com Grafos e Dados Demográficos

> **Responsável pelo projeto:** João Fernando  
> **Tema:** Mobilidade Urbana, Análise Espacial e Teoria dos Grafos

---

## 📌 Sobre o Projeto

São Paulo e as grandes metrópoles brasileiras apresentam desafios diários de mobilidade. Geralmente, os aplicativos de navegação calculam rotas baseando-se apenas na distância física ou no trânsito em tempo real. 

A proposta deste projeto é utilizar **dados demográficos e urbanos públicos** (como densidade populacional do Censo IBGE 2022, índices de segurança ou infraestrutura) aliados a dados de malha viária para enriquecer essa tomada de decisão. Ao modelar a rede viária como um grafo matemático, o sistema busca traçar rotas entre dois pontos que não sejam apenas as mais curtas, mas também as mais adequadas ao contexto socioespacial da região.

*Nota de desenvolvimento:* Na etapa inicial de prototipagem e validação espacial (Sprint 1), o recorte geográfico de testes foi estruturado utilizando a malha viária da região de Limeira - SP (entorno FCA/FT - Unicamp) antes da escalabilidade para a capital.

---

## 🛠️ Ferramentas e Conceitos Abordados

* **Linguagem:** Python
* **Principais Bibliotecas:** `osmnx`, `networkx`, `geopandas`, `pandas`, `osmium`, `folium`, `streamlit`, `matplotlib`.
* **Conceitos Chave:**
  * **Teoria dos Grafos:** Nós representando cruzamentos e arestas representando vias.
  * **Algoritmos de Roteamento:** Cálculo de caminhos mínimos ponderados (Dijkstra / A*).
  * **Geoprocessamento (GIS) e Feature Engineering Espacial:** Cruzamento de coordenadas geográficas com setores censitários/demográficos para geração de pesos customizados nas arestas.

---

## 🚀 Roadmap e Sprints

### ✅ Sprint 1 (7 dias): Coleta, Exploração e Tratamento Espacial (EDA)
* [x] Extração e recorte por *Bounding Box* (BBOX) da malha viária via `osmium` e `osmnx` (15.818 nós e 30.049 arestas mapeadas na área de validação).
* [ ] Busca, limpeza e padronização da base de dados demográficos (IBGE Censo 2022 / GeoSampa).
* [ ] Análise exploratória espacial (EDA) cruzando malha viária e malha censitária.
* [ ] Definição das regras de negócio para ponderação das vias.

### 🔄 Sprint 2 (20 dias): Construção do Grafo e Algoritmos de Roteamento
* [ ] Modelagem da rede viária direcionada/ponderada no `NetworkX`.
* [ ] Cálculo e atribuição de pesos às arestas combinando distância física e indicadores demográficos.
* [ ] Implementação dos algoritmos de roteamento (Dijkstra) entre nós de origem e destino.
* [ ] Testes preliminares e validação de rotas.

### ⏳ Sprint 3 (15 dias): Visualização, Refinamento e Entrega Final
* [ ] Criação de mapas interativos com `Folium` e interface web com `Streamlit`.
* [ ] Análise comparativa de cenários: impacto do peso demográfico vs. menor distância física.
* [ ] Documentação final e apresentação dos insights gerados.

---

## ⚙️ Como Executar o Projeto

1. **Clone o repositório:**
   `git clone https://github.com/Marcosmesticodev/Analise-de-Rotas-Urbanas-em-SP.git`
   `cd Analise-de-Rotas-Urbanas-em-SP`

2. **Instale as dependências:**
   `pip install -r requirements.txt`

3. **Dados Brutos (OpenStreetMap):**
   Devido ao tamanho do arquivo bruto da região Sudeste (`sudeste.osm.pbf`, ~803 MB), ele não está versionado neste repositório. Baixe o extrato pelo [Geofabrik](https://download.geofabrik.de/south-america/brazil/sudeste.html) e coloque-o na pasta `data/raw/` antes de rodar o recorte na Sprint 1.

4. **Execute o Notebook de Exploração (Sprint 1):**
   Abra o arquivo `notebook/sprint1_eda_malha_viaria.ipynb` no Jupyter Notebook, VS Code ou Google Colab e execute as células sequencialmente.


3. **Dados Brutos (OpenStreetMap):**
Devido ao tamanho do arquivo bruto da região Sudeste (`sudeste.osm.pbf`, ~803 MB), ele não está versionado neste repositório. Baixe o extrato pelo [Geofabrik](https://download.geofabrik.de/south-america/brazil/sudeste.html) e coloque-o na pasta `data/raw/` antes de rodar o recorte na Sprint 1.
4. **Execute o Notebook de Exploração (Sprint 1):**
Abra o arquivo `notebook/sprint1_eda_malha_viaria.ipynb` no Jupyter Notebook, VS Code ou Google Colab e execute as células sequencialmente.

---

## 🔗 Fontes de Dados e Referências

* **Malha Viária:** [OpenStreetMap / Geofabrik](https://www.openstreetmap.org/) & [Documentação OSMnx](https://osmnx.readthedocs.io/)
* **Dados Demográficos:** [IBGE Censo 2022](https://censo2022.ibge.gov.br/) & [GeoSampa](http://geosampa.prefeitura.sp.gov.br/)
* **Grafos:** [Documentação NetworkX](https://networkx.org/)


```

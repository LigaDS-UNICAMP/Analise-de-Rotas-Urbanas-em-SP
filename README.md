# Otimização de Rotas com Grafos e Dados Demográficos em SP

> **Responsável pelo projeto:** João Fernando  
> **Tema:** Mobilidade Urbana, Análise Espacial e Teoria dos Grafos

---

## 📌 Sobre o Projeto

São Paulo e as grandes metrópoles brasileiras apresentam desafios diários de mobilidade[cite: 13]. Geralmente, os aplicativos de navegação calculam rotas baseando-se apenas na distância física ou no trânsito em tempo real[cite: 13]. 

A proposta deste projeto é utilizar **dados demográficos e urbanos públicos** (como densidade populacional do Censo IBGE 2022, índices de segurança ou infraestrutura) aliados a dados de malha viária para enriquecer essa tomada de decisão. Ao modelar a rede viária como um grafo matemático, o sistema busca traçar rotas entre dois pontos que não sejam apenas as mais curtas, mas também as mais adequadas ao contexto socioespacial da região[cite: 13].

*Nota de desenvolvimento:* Na etapa inicial de prototipagem e validação espacial (Sprint 1), o recorte geográfico de testes foi estruturado utilizando a malha viária da região de Limeira - SP (entorno FCA/FT - Unicamp) antes da escalabilidade para a capital.

---

## 🛠️ Ferramentas e Conceitos Abordados

* **Linguagem:** Python[cite: 13]
* **Principais Bibliotecas:** `osmnx`, `networkx`, `geopandas`, `pandas`, `osmium`, `folium`, `streamlit`, `matplotlib`[cite: 13, 14].
* **Conceitos Chave:**
  * **Teoria dos Grafos:** Nós representando cruzamentos e arestas representando vias[cite: 13].
  * **Algoritmos de Roteamento:** Cálculo de caminhos mínimos ponderados (Dijkstra / A*)[cite: 13].
  * **Geoprocessamento (GIS) e Feature Engineering Espacial:** Cruzamento de coordenadas geográficas com setores censitários/demográficos para geração de pesos customizados nas arestas[cite: 13].

---

## 🚀 Roadmap e Sprints

### ✅ Sprint 1 (7 dias): Coleta, Exploração e Tratamento Espacial (EDA)
* [x] Extração e recorte por *Bounding Box* (BBOX) da malha viária via `osmium` e `osmnx` (15.818 nós e 30.049 arestas mapeadas na área de validação).
* [ ] Busca, limpeza e padronização da base de dados demográficos (IBGE Censo 2022 / GeoSampa)[cite: 13, 14].
* [ ] Análise exploratória espacial (EDA) cruzando malha viária e malha censitária[cite: 13, 14].
* [ ] Definição das regras de negócio para ponderação das vias[cite: 13, 14].

### 🔄 Sprint 2 (20 dias): Construção do Grafo e Algoritmos de Roteamento
* [ ] Modelagem da rede viária direcionada/ponderada no `NetworkX`[cite: 13].
* [ ] Cálculo e atribuição de pesos às arestas combinando distância física e indicadores demográficos[cite: 13].
* [ ] Implementação dos algoritmos de roteamento (Dijkstra) entre nós de origem e destino[cite: 13].
* [ ] Testes preliminares e validação de rotas[cite: 13].

### ⏳ Sprint 3 (15 dias): Visualização, Refinamento e Entrega Final
* [ ] Criação de mapas interativos com `Folium` e interface web com `Streamlit`[cite: 13, 14].
* [ ] Análise comparativa de cenários: impacto do peso demográfico vs. menor distância física[cite: 13].
* [ ] Documentação final e apresentação dos insights gerados[cite: 13].

---

## ⚙️ Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/otimizacao-rotas-grafos-sp.git](https://github.com/seu-usuario/otimizacao-rotas-grafos-sp.git)
   cd otimizacao-rotas-grafos-sp

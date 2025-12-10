import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt




st.set_page_config(
    page_title="Projeto de Análise de Dados",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Projeto de Análise de Dados")

with st.sidebar:
    st.image("procon.png", width=200)  # ou use URL
    st.divider()



dados = None

with st.sidebar:
    arquivo = st.file_uploader("📥 Carregar arquivo Excel", type=["xlsx"])
    botao_info = st.button("Gera analise")
    if arquivo is not None and botao_info:
        dados = pd.read_excel(arquivo)

    st.markdown("""
        ## Sobre o Projeto
        Este projeto realiza uma análise de dados de preços de combustíveis.
        
        **Funcionalidades:**
        - Visualização dos dados brutos.
        - Análise exploratória com estatísticas descritivas e gráficos.
        - Identificação dos maiores e menores preços por tipo de combustível.
        """)

# verificar se dados foi carregado
if dados is None:
    st.info("⏳ Aguardando dados... Faça upload de um arquivo Excel no sidebar e clique em 'Gera analise'")
else:
    cols = ['comum', 'aditivada', 'etanol', 'diesel', 'diesel_s10', 'gnv']
    for c in cols:
        if c in dados.columns:
            dados[c] = pd.to_numeric(dados[c], errors='coerce')

    tab1, tab2, tab3= st.tabs(["📋 Visualizações","📊 Análise Exploratória", "💰 Maiores e Menores Preços do Mês"])

    with tab1:
        st.header("📋 Visualizações dos Dados")
        st.dataframe(dados)
        

    with tab2:    
        st.header("📊 Análise Exploratória dos Dados")
        st.subheader("🔍 Visão Geral dos Dados")
        media_comum = dados['comum'].mean()
        media_aditivado = dados['aditivada'].mean()
        media_etanol = dados['etanol'].mean()
        media_diesel = dados['diesel'].mean()
        media_deisel_s10 = dados['diesel_s10'].mean()
        media_gnv = dados['gnv'].mean()
        maximo_comum = dados['comum'].max()
        maximo_aditivada = dados['aditivada'].max()
        maximo_etanol = dados['etanol'].max()
        maximo_diesel = dados['diesel'].max()
        maximo_diesel_s10 = dados['diesel_s10'].max()
        maximo_gnv = dados['gnv'].max()
        minimo_comum = dados['comum'].min()
        minimo_aditivado = dados['aditivada'].min()
        minimo_etanol = dados['etanol'].min()
        minimo_diesel = dados['diesel'].min()
        minimo_diesel_s10 = dados['diesel_s10'].min()
        minimo_gnv = dados['gnv'].min()
        diferenca_comum = maximo_comum - minimo_comum
        diferenca_aditivado = maximo_aditivada - minimo_aditivado
        diferenca_etanol = maximo_etanol - minimo_etanol
        diferenca_diesel = maximo_diesel - minimo_diesel
        diferenca_diesel_s10 = maximo_diesel_s10 - minimo_diesel_s10
        diferenca_gnv = maximo_gnv - minimo_gnv
        variancia_comum = dados['comum'].var()*100
        variancia_aditivado = dados['aditivada'].var()*100
        variancia_etanol = dados['etanol'].var()*100
        variancia_diesel = dados['diesel'].var()*100
        variancia_diesel_s10 = dados['diesel_s10'].var()*100
        variancia_gnv = dados['gnv'].var()*100

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📈 Tabela Resumida")
            tabela_resumo = pd.DataFrame({
                'Combustível': ['Comum', 'Aditivado', 'Etanol', 'Diesel', 'Diesel S10', 'GNV'],
                'Média de Preço (R$)': [media_comum, media_aditivado, media_etanol, media_diesel, media_deisel_s10, media_gnv],
                'Preço Máximo (R$)': [maximo_comum, maximo_aditivada, maximo_etanol, maximo_diesel, maximo_diesel_s10, maximo_gnv],
                'Preço Mínimo (R$)': [minimo_comum, minimo_aditivado, minimo_etanol, minimo_diesel, minimo_diesel_s10, minimo_gnv],
                'Diferença(R$)': [diferenca_comum, diferenca_aditivado, diferenca_etanol, diferenca_diesel, diferenca_diesel_s10, diferenca_gnv],
                'Variância do Preço (%)': [variancia_comum, variancia_aditivado, variancia_etanol, variancia_diesel, variancia_diesel_s10, variancia_gnv]
            })
            st.dataframe(tabela_resumo)

            st.subheader("📊 Gráfico de Médias")
            fig, ax = plt.subplots(figsize=(8, 4))
            tabela_resumo_plot = tabela_resumo.set_index('Combustível')['Média de Preço (R$)']

            vals = tabela_resumo_plot.values
            labels = tabela_resumo_plot.index.tolist()
            n = len(vals)

            colors = ['#87CEFA'] * n

            x = range(n)
            bars = ax.bar(x, vals, color=colors)

            ax.set_xticks(x)
            ax.set_xticklabels(labels, rotation=30, ha='right', fontsize=9)

            from matplotlib.ticker import FuncFormatter
            def reais(x, pos):
                s = f"{x:,.2f}"                  
                s = s.replace(',', 'X').replace('.', ',').replace('X', '.')  
                return f"R${s}"
            ax.yaxis.set_major_formatter(FuncFormatter(reais))
            ax.tick_params(axis='y', labelsize=9)

            ax.set_title('Média de Preço por Combustível', fontsize=12)
            ax.grid(axis='y', linestyle='--', alpha=0.5)

            for bar in bars:
                h = bar.get_height()
                s = f"{h:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
                ax.text(bar.get_x() + bar.get_width() / 2, h, f"R${s}", ha='center', va='bottom', fontsize=8)

            st.pyplot(fig)

        with col2:
            st.subheader("🎯 Resumo Geral")
            total_registros = len(dados)
            total_de_combustiveis = sum(1 for c in cols if c in dados.columns)
            st.metric("⛽ Totais de Combustíveis", total_de_combustiveis)
            st.metric("🚗 Total de Postos", total_registros)
            
            st.markdown("---")
            st.subheader("🥧 Participação por Combustível")
            
            combustiveis_presentes = [c for c in cols if c in dados.columns]
            contagens = dados[combustiveis_presentes].notna().sum()

            if contagens.sum() > 0:
                fig2, ax2 = plt.subplots(figsize=(6, 6))
                labels = [c.capitalize().replace('_', ' ').replace('s10', 'S10') for c in contagens.index]
                colors_pie = ['#87CEFA', '#4DB8FF', '#0066cc', '#0052a3', '#003d7a', '#1a3a52']
                
                wedges, texts, autotexts = ax2.pie(
                    contagens.values, 
                    labels=labels, 
                    autopct='%1.1f%%',
                    startangle=90,
                    colors=colors_pie,
                    textprops={'fontsize': 9}
                )
                for t in autotexts:
                    t.set_fontsize(9)
                    t.set_fontweight('bold')
                    t.set_color('white')
                
                ax2.set_title("Participação por Combustível", fontsize=11, fontweight='bold')
                st.pyplot(fig2)
            else:
                st.warning("Não há dados para gráfico de pizza.")

    with tab3:
        col1, col2 = st.columns(2)
        with col1: 
            st.header("📉 Menores Preços por Combustível")

            rows = ["Comum", "Aditivada", "Etanol", "Diesel", "Diesel S10","GNV"]
            cols_men = ["Postos", "Preços (R$)"]
            menores = pd.DataFrame("", index=rows, columns=cols_men).reset_index().rename(columns={"index": "Combustíveis"})

            possible_station = ['posto','nome','estabelecimento','razao_social','nome_posto','station']

            def find_col(candidates):
                return next((c for c in dados.columns if c.lower() in candidates), None)

            mapping = {
                "Comum": "comum",
                "Aditivada": "aditivada",
                "Etanol": "etanol",
                "Diesel": "diesel",
                "Diesel S10": "diesel_s10",
                "GNV": "gnv"
            }

            for linha, colname in mapping.items():
                if colname in dados.columns and not dados[colname].dropna().empty:
                    min_price = dados[colname].min()
                    min_mask = dados[colname] == min_price
                    min_rows = dados[min_mask]

                    station_col = find_col(possible_station)

                    postos_lista = []
                    for idx in min_rows.index:
                        posto_val = str(dados.loc[idx, station_col]) if station_col and pd.notna(dados.loc[idx, station_col]) else f"Posto {idx}"
                        postos_lista.append(posto_val)

                    postos_str = " | ".join(postos_lista)
                    price_str = f"R${min_price:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

                    menores.loc[menores['Combustíveis'] == linha, 'Postos'] = postos_str
                    menores.loc[menores['Combustíveis'] == linha, 'Preços (R$)'] = price_str
                else:
                    menores.loc[menores['Combustíveis'] == linha, 'Preços (R$)'] = "N/A"

            st.dataframe(menores)
        with col2:
            st.header("📈 Maiores Preços por Combustível")

            rows = ["Comum", "Aditivada", "Etanol", "Diesel", "Diesel S10","GNV"]
            cols_men = ["Postos", "Preços (R$)"]
            maiores = pd.DataFrame("", index=rows, columns=cols_men).reset_index().rename(columns={"index": "Combustíveis"})

            for linha, colname in mapping.items():
                if colname in dados.columns and not dados[colname].dropna().empty:
                    max_price = dados[colname].max()
                    max_mask = dados[colname] == max_price
                    max_rows = dados[max_mask]

                    station_col = find_col(possible_station)

                    postos_lista = []
                    for idx in max_rows.index:
                        posto_val = str(dados.loc[idx, station_col]) if station_col and pd.notna(dados.loc[idx, station_col]) else f"Posto {idx}"
                        postos_lista.append(posto_val)

                    postos_str = " | ".join(postos_lista)
                    price_str = f"R${max_price:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

                    maiores.loc[maiores['Combustíveis'] == linha, 'Postos'] = postos_str
                    maiores.loc[maiores['Combustíveis'] == linha, 'Preços (R$)'] = price_str
                else:
                    maiores.loc[maiores['Combustíveis'] == linha, 'Preços (R$)'] = "N/A"

            st.dataframe(maiores)
        
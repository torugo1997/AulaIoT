import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(layout="wide")

st.title("🏭 Simulação: IoT, Manutenção e Planejamento da Produção")

# -----------------------------------
# Inicialização
# -----------------------------------
def init():
    if "estado" not in st.session_state:
        st.session_state.estado = {
            "degradacao": 0.0,
            "custo": 0.0,
            "producao_total": 0.0,
            "falhas": 0,
            "tempo": 0,
            "historico": []
        }

init()

# -----------------------------------
# Sidebar (decisões do usuário)
# -----------------------------------
st.sidebar.header("⚙️ Configurações")

estrategia = st.sidebar.selectbox(
    "Estratégia de manutenção",
    ["Preventiva", "Reativa"]
)

usar_iot = st.sidebar.checkbox("Usar IoT (integrar com produção)", value=True)

threshold = st.sidebar.slider(
    "Limiar de manutenção preventiva",
    0.1, 0.9, 0.7
)

shape = st.sidebar.slider("Shape (Gamma)", 1.0, 10.0, 2.0)
scale = st.sidebar.slider("Scale (Gamma)", 0.001, 0.1, 0.02)

meta_base = st.sidebar.slider("Meta semanal de produção", 500, 2000, 1000)

# Custos e tempos
custo_preventiva = 500
custo_corretiva = 3000

downtime_preventiva = 0.2
downtime_corretiva = 0.7

# -----------------------------------
# Simulação de uma semana
# -----------------------------------
def simular():
    for i in range(52):
        estado = st.session_state.estado
    
        degrad = estado["degradacao"]
    
        # Processo Gamma (incremento de degradação)
        incremento = np.random.gamma(shape, scale)
        degrad += incremento
    
        falhou = False
        manutencao = False
        downtime = 0
    
        # Estratégia
        if estrategia == "Preventiva":
            if degrad >= threshold:
                manutencao = True
                degrad = 0
                estado["custo"] += custo_preventiva
                downtime = downtime_preventiva
    
        elif estrategia == "Reativa":
            if degrad >= 1:
                falhou = True
                manutencao = True
                degrad = 0
                estado["custo"] += custo_corretiva
                estado["falhas"] += 1
                downtime = downtime_corretiva
    
        # Planejamento da produção
        if usar_iot:
            disponibilidade = 1 - degrad
            meta = meta_base * disponibilidade
        else:
            meta = meta_base
    
        # Produção real afetada por downtime
        producao_real = meta * (1 - downtime)
    
        estado["producao_total"] += producao_real
    
        # Salvar histórico
        estado["historico"].append({
            "tempo": estado["tempo"],
            "degradacao": degrad,
            "meta": meta,
            "producao_real": producao_real,
            "downtime": downtime,
            "falhou": falhou,
            "manutencao": manutencao
        })
    
        estado["degradacao"] = degrad
        estado["tempo"] += 1

st.markdown("""
# 🏭 Simulação: IoT, Manutenção e Planejamento da Produção

## 🎯 Objetivo da Simulação

Esta aplicação tem como objetivo demonstrar, de forma prática, como decisões de **manutenção** e o uso de **Internet das Coisas (IoT)** impactam o desempenho operacional e o planejamento da produção em uma empresa.

A simulação representa uma máquina industrial cuja condição se deteriora ao longo do tempo. Esse processo de degradação segue um comportamento estocástico (aleatório), inspirado em modelos reais de confiabilidade. Quando o nível de degradação atinge o valor máximo (igual a 1), a máquina falha.

Ao longo do tempo, você deverá tomar decisões sobre:
- **quando realizar manutenção**
- **qual estratégia de manutenção utilizar**
- **se as informações da máquina serão compartilhadas com o planejamento da produção (IoT)**

---

## ⚙️ Como o sistema funciona

A cada período (semana):

- A máquina sofre um aumento em seu nível de degradação
- Dependendo da estratégia escolhida, pode ocorrer manutenção preventiva ou corretiva
- A produção é planejada e executada
- Paradas (downtime) impactam diretamente a produção real

---

## 🧩 Decisões do Usuário

### 🔧 Estratégia de Manutenção

- **Preventiva**:
  - A manutenção é realizada antes da falha, com base na condição da máquina
  - Menor custo e menor tempo de parada
  - Requer definição de um limiar de intervenção

- **Reativa**:
  - A manutenção só ocorre após a falha da máquina
  - Maior custo e maior tempo de parada
  - Pode gerar interrupções inesperadas

---

### 🌐 Uso de IoT (Integração com Produção)

- **Ativado (com IoT)**:
  - O planejamento da produção recebe informações em tempo real sobre o estado da máquina
  - A meta de produção é ajustada dinamicamente com base na condição do equipamento
  - Resulta em planos mais realistas e menor risco de não cumprimento

- **Desativado (sem IoT)**:
  - O planejamento assume que a máquina está sempre disponível
  - A produção é planejada sem considerar o risco de falha
  - Pode gerar desvios significativos entre o planejado e o realizado

---

### 🎚️ Limiar de Manutenção Preventiva

Define o nível de degradação a partir do qual a manutenção preventiva será realizada.

- Valores **baixos**:
  - Intervenções frequentes
  - Menor risco de falha
  - Maior custo de manutenção

- Valores **altos**:
  - Menos intervenções
  - Maior risco de falha
  - Pode levar a manutenção corretiva

---

### 🎲 Parâmetros do Processo de Degradação (Gamma)

- **Shape**:
  - Controla a variabilidade do processo
  - Valores maiores tornam a degradação mais previsível

- **Scale**:
  - Controla a velocidade média de degradação
  - Valores maiores aceleram o desgaste da máquina

---

### 📦 Meta de Produção Semanal

Define o volume de produção planejado por período.

- No caso com IoT:
  - A meta pode ser ajustada automaticamente conforme a condição da máquina

- No caso sem IoT:
  - A meta permanece fixa, independentemente do estado do equipamento

---

## 📊 Indicadores Observados

Ao longo da simulação, observe:

- **Produção total** → volume produzido ao longo do tempo  
- **Custo total** → inclui manutenção e falhas  
- **Número de falhas** → quantidade de quebras da máquina  
- **Diferença entre produção planejada e realizada**  
- **Impacto do downtime (tempo de parada)**  

---

## 💡 Reflexão esperada

Ao final da simulação, reflita:

- A estratégia preventiva realmente reduz custos?
- Qual o impacto de ignorar o estado da máquina no planejamento?
- O uso de IoT melhora apenas a operação ou também a gestão?

---

## 🚀 Desafio

Tente encontrar a melhor combinação entre:
- Estratégia de manutenção
- Limiar de intervenção
- Uso (ou não) de IoT

para maximizar a produção e minimizar custos e falhas.
""")

# -----------------------------------
# Botões
# -----------------------------------
colb1, colb2 = st.columns(2)

with colb1:
    if st.button("▶️ Rodar 52 semanas"):
        simular()

with colb2:
    if st.button("🔄 Resetar"):
        st.session_state.clear()
        st.rerun()

# -----------------------------------
# Exibição
# -----------------------------------
estado = st.session_state.estado

col1, col2, col3 = st.columns(3)

col1.metric("📦 Produção Total", int(estado["producao_total"]))
col2.metric("💰 Custo Total", int(estado["custo"]))
col3.metric("⚠️ Falhas", estado["falhas"])

# -----------------------------------
# Gráficos
# -----------------------------------
if estado["historico"]:
    df = pd.DataFrame(estado["historico"])

    st.subheader("📉 Degradação da Máquina")
    st.line_chart(df.set_index("tempo")["degradacao"])

    st.subheader("📊 Produção: Planejado vs Real")
    st.line_chart(df.set_index("tempo")[["meta", "producao_real"]])

    st.subheader("⛔ Downtime")
    st.bar_chart(df.set_index("tempo")["downtime"])

    st.subheader("📋 Histórico detalhado")
    st.dataframe(df)
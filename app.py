import streamlit as st

st.set_page_config(page_title="Insulina", page_icon="💉")
st.title("💉 Calculadora de Insulina")

# Preencha com os valores exatos da receita médica
config_refeicoes = {
    "Café da Manhã": {"alvo": 100.0, "razao_carbo": 8.0, "fs": 40.0},
    "Almoço":        {"alvo": 120.0, "razao_carbo": 20.0, "fs": 75.0},
    "Jantar":        {"alvo": 120.0, "razao_carbo": 20.0, "fs": 100.0},
}

refeicao = st.radio("Refeição:", list(config_refeicoes.keys()), horizontal=True)
dados = config_refeicoes[refeicao]

glicemia = st.number_input("Glicemia atual (mg/dL)", min_value=0.0, step=1.0, format="%.1f")
carboidratos = st.number_input("Carboidratos (g)", min_value=0.0, step=1.0, format="%.1f")

if st.button("Calcular Dose", type="primary", use_container_width=True):
    if glicemia == 0:
        st.warning("Informe a glicemia atual.")
    elif glicemia < 70:
        st.error("⚠️ Glicemia abaixo de 70 mg/dL (Hipoglicemia). Trate antes de aplicar insulina.")
    else:
        dose_carbo = carboidratos / dados["razao_carbo"]
        dose_correcao = max(0.0, (glicemia - dados["alvo"]) / dados["fs"])
        dose_total = dose_carbo + dose_correcao

        st.success(f"## Dose Total: {dose_total:.2f} U")
        st.write(f"- **Carboidratos:** {dose_carbo:.2f} U")
        st.write(f"- **Correção:** {dose_correcao:.2f} U")

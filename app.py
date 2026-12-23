import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Insulina", page_icon="💉")
st.title("💉 Calculadora de Insulina")

# Preencha com os valores exatos da receita médica
config_refeicoes = {
    "Café da Manhã": {"alvo": 100.0, "razao_carbo": 8.0, "fs": 40.0},
    "Almoço":        {"alvo": 120.0, "razao_carbo": 20.0, "fs": 75.0},
    "Jantar":        {"alvo": 120.0, "razao_carbo": 20.0, "fs": 100.0},
}


# Arquivo para armazenar as configurações
arquivo = Path("config_insulina.json")

# Carregar configurações salvas
if arquivo.exists():
    with arquivo.open("r", encoding="utf-8") as f:
        config_refeicoes = json.load(f)

# Barra lateral
with st.sidebar:
    st.header("⚙️ Configurações")

    st.info(
        "Altere os valores somente conforme "
        "a orientação da médica."
    )

    with st.form("configuracoes"):
        novos_dados = {}

        for nome, dados in config_refeicoes.items():
            with st.expander(nome):
                alvo = st.number_input(
                    "Glicemia alvo (mg/dL)",
                    min_value=1.0,
                    value=float(dados["alvo"]),
                    step=1.0,
                    key=f"alvo_{nome}"
                )

                razao = st.number_input(
                    "Razão de carboidrato (g/U)",
                    min_value=0.1,
                    value=float(dados["razao_carbo"]),
                    step=0.1,
                    key=f"razao_{nome}"
                )

                fs = st.number_input(
                    "Fator de sensibilidade (mg/dL/U)",
                    min_value=0.1,
                    value=float(dados["fs"]),
                    step=1.0,
                    key=f"fs_{nome}"
                )

                novos_dados[nome] = {
                    "alvo": alvo,
                    "razao_carbo": razao,
                    "fs": fs
                }

        confirmar = st.checkbox(
            "Conferi os valores com a receita médica."
        )

        salvar = st.form_submit_button(
            "💾 Salvar configurações",
            use_container_width=True
        )

        if salvar:
            if confirmar:
                with arquivo.open("w", encoding="utf-8") as f:
                    json.dump(
                        novos_dados,
                        f,
                        indent=4,
                        ensure_ascii=False
                    )

                config_refeicoes = novos_dados
                st.success("Configurações salvas!")
            else:
                st.warning("Confirme os valores antes de salvar.")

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

#pip install streamlit
#streamlit run "nomedoarquivo"
#powershell, seta para baixo, command prompt.
import streamlit as st

st.title("Sistema acadêmico")

menu = st.sidebar.radio(
    "Menu",
    ["Início", "Cadastro", "Relatório"]
)

if menu == "Início":
    st.header("Bem-vindo!")
    st.write("Este é o sistema acadêmico.")

elif menu == "Cadastro":
    st.header("Cadastro de Aluno")

    st.write("Nome: João da Silva")
    st.write("Matrícula: 2024001")

    curso = st.selectbox(
        "Selecione o curso",
        ["GTI", "ADS", "Redes", "Ciência da Computação"]
    )

    st.success(f"Você selecionou o curso: {curso}")

elif menu == "Relatório":
    st.header("Relatório de Desempenho")


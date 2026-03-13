import streamlit as st

nota1 = 9
nota2 = 19
st.title("Painel do Aluno")
col1, col2 = st.columns(2)

with col1:
    st.header("Dados do aluno")
    st.write("Nome: Bruno")
    st.write("Curdo:")
    st.write("Período: ")

with col2:
    st.header("Desempenho Academico")
    st.write("Nota 1:", nota1)
    st.write("Nota 2:", nota2)
    st.write("Média:",(nota1 + nota2) /2)

st.divider()
with st.expander("Informações adicionais"):
    st.write("Email: ibruliveira@gmail.com")
    st.write("Cidade: Recife - PE")
    st.write("Linguagem favorita: Python")

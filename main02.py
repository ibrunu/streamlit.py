import streamlit as st

st.title("CRUD de usuários")

if "usuarios" not in st.session_state:
    st.session_state.usuarios = []

nome = st.text_input("Nome")
email = st.text_input("Email")
cidade = st.text_input("Cidade")
telefone = st.text_input("Telefone")

if st.button("Adicionar usuário"):

    
    if nome and email and cidade and telefone:
        
        
        usuario = {
            "Nome": nome,
            "Email": email,
            "Cidade": cidade,
            "Telefone": telefone
        }

        
        st.session_state.usuarios.append(usuario)

        
        st.success("Usuário adicionado com sucesso!")

    else:
        
        st.warning("Preencha todos os campos!")


st.subheader("Usuários cadastrados")

if st.session_state.usuarios:
    for i, u in enumerate(st.session_state.usuarios):
        st.write(f"{i+1}. {u['Nome']} - {u['Email']} - {u['Cidade']} - {u['Telefone']}")
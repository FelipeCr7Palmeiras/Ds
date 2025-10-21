import streamlit as st
import matplotlib.pyplot as plt
from funcoes import salvar_aluno, ler_alunos

st.title("Sistema de Relatórios de Notas")

menu = st.sidebar.selectbox("Menu", ["Cadastrar", "Relatórios"])

if menu == "Cadastrar":
    st.header("Cadastrar Aluno")

    nome = st.text_input("Nome do aluno")
    serie = st.selectbox("Série", ["1D", "2D", "3D"])
    n1 = st.number_input("Nota 1", 0.0, 10.0, step=0.1)
    n2 = st.number_input("Nota 2", 0.0, 10.0, step=0.1)
    n3 = st.number_input("Nota 3", 0.0, 10.0, step=0.1)

    if st.button("Salvar"):
        if nome:
            salvar_aluno(nome, serie, n1, n2, n3)
            st.success("Aluno cadastrado com sucesso!")
        else:
            st.warning("Digite o nome do aluno!")

elif menu == "Relatórios":
    st.header("Relatórios de Notas")

    alunos = ler_alunos()
    if not alunos:
        st.info("Nenhum aluno cadastrado ainda.")
    else:
        series = sorted(list(set(a["serie"] for a in alunos)))
        serie_escolhida = st.selectbox("Selecione a série", series)

        alunos_serie = [a for a in alunos if a["serie"] == serie_escolhida]

        if alunos_serie:
            medias = []
            nomes = []

            for a in alunos_serie:
                media = sum(a["notas"]) / 3
                medias.append(media)
                nomes.append(a["nome"])

            media_geral = sum(medias) / len(medias)
            st.write(f"Média geral da série {serie_escolhida}: {media_geral:.2f}")

            fig, ax = plt.subplots()
            ax.bar(nomes, medias)
            ax.set_xlabel("Alunos")
            ax.set_ylabel("Média")
            ax.set_title(f"Distribuição das Médias - Série {serie_escolhida}")
            plt.xticks(rotation=45)

            st.pyplot(fig)
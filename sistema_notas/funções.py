ARQUIVO = "notas.txt"

def salvar_aluno(nome, serie, n1, n2, n3):
    with open(ARQUIVO, "a", encoding="utf-8") as f:
        f.write(f"{nome},{serie},{n1},{n2},{n3}\n")

def ler_alunos():
    alunos = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            for linha in f:
                dados = linha.strip().split(",")
                if len(dados) == 5:
                    nome, serie, n1, n2, n3 = dados
                    alunos.append({
                        "nome": nome,
                        "serie": serie,
                        "notas": [float(n1), float(n2), float(n3)]
                    })
    except FileNotFoundError:
        pass
    return alunos
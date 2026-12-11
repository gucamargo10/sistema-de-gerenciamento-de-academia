import pandas as pd
import matplotlib.pyplot as plt
from database import conectar

def mostrar_analise():
    conn = conectar()
    freq = pd.read_sql_query("""
        SELECT f.data, a.nome AS aluno, at.nome AS atividade
        FROM frequencias f
        JOIN alunos a ON a.id = f.aluno_id
        JOIN atividades at ON at.id = f.atividade_id
    """, conn)
    mens = pd.read_sql_query("""
        SELECT a.nome AS aluno, m.mes, m.valor, m.pago
        FROM mensalidades m
        JOIN alunos a ON a.id = m.aluno_id
    """, conn)
    conn.close()

    if freq.empty and mens.empty:
        print("\nNão há dados para analisar ainda.")
        return

    if not mens.empty:
        recebido = mens[mens["pago"] == 1]["valor"].sum()
        pendente = mens[mens["pago"] == 0]["valor"].sum()
        inadimplentes = mens[mens["pago"] == 0]["aluno"].tolist()
        print(f"\nMensalidades recebidas: R$ {recebido:.2f}")
        print(f"Mensalidades pendentes: R$ {pendente:.2f}")
        print("Alunos com mensalidade pendente:", ", ".join(inadimplentes) or "nenhum")

    if freq.empty:
        print("\nNenhuma frequência registrada ainda.")
        return

    print(f"\nTotal de presenças: {len(freq)}")
    por_atividade = freq["atividade"].value_counts()
    por_aluno = freq["aluno"].value_counts()
    print("Atividade mais frequentada:", por_atividade.index[0])
    print("Aluno mais assíduo:", por_aluno.index[0])
    print("Média de presenças por aluno:", round(por_aluno.mean(), 1))

    fig, eixos = plt.subplots(1, 2, figsize=(11, 4))
    por_atividade.plot(kind="bar", ax=eixos[0], title="Presenças por atividade")
    por_aluno.plot(kind="bar", ax=eixos[1], title="Presenças por aluno")
    eixos[0].set_ylabel("Presenças")
    eixos[1].set_ylabel("Presenças")
    plt.tight_layout()
    plt.show()

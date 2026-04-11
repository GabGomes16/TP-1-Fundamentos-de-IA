"""
Trabalho Prático I - Fundamentos de Inteligência Artificial
Jogo do 15 (N-Puzzle)

Implementa:
  Tarefa 1: Verificação de solubilidade (inversões + posição do espaço vazio)
  Tarefa 2: Geração aleatória de configurações iniciais solucionáveis
  Tarefa 3: Busca em Largura (BFS) e Busca em Profundidade (DFS)
  Tarefa 4: Busca A* com heurística de Manhattan + IDA*
  Tarefa 5: Comparação dos métodos em múltiplas configurações
"""

import random
from collections import deque
from structure import Node, Matriz, BuscaMatrizSolucionavel
from algorithms import (
    GeraSucessores,
    BuscaEmLargura,
    BuscaEmProfundidade,
    BuscaAEstrela,
    BuscaIDAEstrela,
)


def gerar_estado_embaralhado(target, tamanho_linha, num_movimentos):
    """
    Gera um estado inicial solucionável embaralhando o estado objetivo
    com num_movimentos movimentos aleatórios válidos.

    Isso garante:
    1. O estado é sempre solucionável
    2. A dificuldade é controlável
    3. A solução ótima tem no máximo num_movimentos movimentos
    """
    estado = target.copy()
    ultimo = None
    OPOSTO = {
        "CIMA": "BAIXO", "BAIXO": "CIMA",
        "ESQUERDA": "DIREITA", "DIREITA": "ESQUERDA",
    }
    for _ in range(num_movimentos):
        sucessores = GeraSucessores(estado, tamanho_linha)
        if ultimo:
            sucessores = [(s, a) for s, a in sucessores if a != OPOSTO[ultimo]]
        novo_estado, acao = random.choice(sucessores)
        estado = novo_estado
        ultimo = acao
    return estado


def executar_bfs(estado_inicial, target, limite_nos=500000):
    no_raiz = Node(estado_inicial.copy())
    fila = deque([no_raiz])
    visitados = set()
    visitados.add(tuple(estado_inicial))
    return BuscaEmLargura(fila, target, visitados, limite_nos)


def executar_dfs(estado_inicial, target, limite_profundidade=50, limite_nos=500000):
    no_raiz = Node(estado_inicial.copy())
    pilha = [no_raiz]
    visitados = set()
    visitados.add(tuple(estado_inicial))
    return BuscaEmProfundidade(pilha, target, visitados, limite_profundidade, limite_nos)


def executar_a_estrela(estado_inicial, target, limite_nos=1000000):
    return BuscaAEstrela(estado_inicial.copy(), target, limite_nos)


def executar_ida_estrela(estado_inicial, target, limite_nos=5000000):
    return BuscaIDAEstrela(estado_inicial.copy(), target, limite_nos)


def imprimir_tabuleiro(vetor, tamanho):
    for i in range(0, len(vetor), tamanho):
        linha = vetor[i : i + tamanho]
        print(" ".join(f"{x:2d}" if x != 0 else "  " for x in linha))
    print()


def imprimir_tabela_resultados(resultados_todos, algoritmos, config_str):
    """Imprime tabela resumo formatada."""
    print(f"\n{'Algoritmo':>10} | {'Resolvidos':>10} | {'Nós (média)':>14} | "
          f"{'Movimentos':>10} | {'Tempo (s)':>10}")
    print("-" * 65)

    for algo_nome in algoritmos:
        resultados = resultados_todos[algo_nome]
        resolvidos = [r for r in resultados if r["solucao_encontrada"]]
        total = len(resultados)
        n_resolvidos = len(resolvidos)

        if resolvidos:
            media_nos = sum(r["nos_expandidos"] for r in resolvidos) / n_resolvidos
            media_mov = sum(r["movimentos"] for r in resolvidos) / n_resolvidos
            media_tempo = sum(r["tempo"] for r in resolvidos) / n_resolvidos
            print(f"{algo_nome:>10} | {n_resolvidos:>5}/{total:<4} | {media_nos:>14.1f} | "
                  f"{media_mov:>10.1f} | {media_tempo:>10.4f}")
        else:
            print(f"{algo_nome:>10} | {n_resolvidos:>5}/{total:<4} | {'N/A':>14} | "
                  f"{'N/A':>10} | {'N/A':>10}")


def main():
    TAMANHO_TABULEIRO = 4
    NUM_TESTES = 5
    tamanho_total = TAMANHO_TABULEIRO ** 2
    target = list(range(1, tamanho_total)) + [0]

    print("=" * 65)
    print("  TRABALHO PRÁTICO I - JOGO DO 15 (N-Puzzle)")
    print("=" * 65)
    print(f"  Tamanho do tabuleiro: {TAMANHO_TABULEIRO}x{TAMANHO_TABULEIRO}")
    print(f"  Estado objetivo: {target}")
    print(f"  Testes por rodada: {NUM_TESTES}")
    print("=" * 65)

    # ===================================================================
    # TAREFA 1 & 2: Demonstração de solubilidade e geração aleatória
    # ===================================================================
    print("\n>>> TAREFA 1 & 2: Geração aleatória e verificação de solubilidade")
    print("-" * 65)

    print("\n[Método 1] Geração totalmente aleatória + teste de solubilidade:")
    demo = BuscaMatrizSolucionavel(TAMANHO_TABULEIRO)
    print(f"  Vetor: {demo.vector}")
    print(f"  Inversões: {demo.inversion_count()}")
    print(f"  Solucionável: {demo.HaveSolution()}")
    imprimir_tabuleiro(demo.vector, TAMANHO_TABULEIRO)

    print("[Método 2] Embaralhamento a partir do estado objetivo (controlado):")
    demo2 = gerar_estado_embaralhado(target, TAMANHO_TABULEIRO, 20)
    m = Matriz(TAMANHO_TABULEIRO)
    m.vector = demo2
    m.transform()
    print(f"  Vetor: {demo2}")
    print(f"  Inversões: {m.inversion_count()}")
    print(f"  Solucionável: {m.HaveSolution()}")
    imprimir_tabuleiro(demo2, TAMANHO_TABULEIRO)

    # ===================================================================
    # RODADA 1: Configurações FÁCEIS (poucos movimentos)
    # Permite que BFS e DFS também encontrem solução
    # ===================================================================
    MOVIMENTOS_FACIL = 15
    LIMITE_NOS_FACIL = 500000

    print(f"\n{'='*65}")
    print(f"  RODADA 1: CONFIGURAÇÕES FÁCEIS ({MOVIMENTOS_FACIL} movimentos)")
    print(f"  Todos os algoritmos devem conseguir resolver")
    print(f"{'='*65}")

    algoritmos_facil = ["BFS", "DFS", "A*", "IDA*"]
    resultados_facil = {a: [] for a in algoritmos_facil}

    for teste_num in range(1, NUM_TESTES + 1):
        print(f"\n--- Teste {teste_num}/{NUM_TESTES} ---")
        estado_inicial = gerar_estado_embaralhado(
            target, TAMANHO_TABULEIRO, MOVIMENTOS_FACIL
        )
        print(f"Estado: {estado_inicial}")
        imprimir_tabuleiro(estado_inicial, TAMANHO_TABULEIRO)

        print("  BFS:", end=" ")
        res = executar_bfs(estado_inicial, target, LIMITE_NOS_FACIL)
        resultados_facil["BFS"].append(res)

        print("  DFS:", end=" ")
        res = executar_dfs(estado_inicial, target, 30, LIMITE_NOS_FACIL)
        resultados_facil["DFS"].append(res)

        print("  A*:", end=" ")
        res = executar_a_estrela(estado_inicial, target, LIMITE_NOS_FACIL)
        resultados_facil["A*"].append(res)

        print("  IDA*:", end=" ")
        res = executar_ida_estrela(estado_inicial, target, LIMITE_NOS_FACIL)
        resultados_facil["IDA*"].append(res)

    print(f"\n{'='*65}")
    print(f"  RESUMO RODADA 1 - FÁCIL ({MOVIMENTOS_FACIL} movimentos)")
    print(f"{'='*65}")
    imprimir_tabela_resultados(resultados_facil, algoritmos_facil,
                               f"{MOVIMENTOS_FACIL} movimentos")

    # ===================================================================
    # RODADA 2: Configurações DIFÍCEIS (mais movimentos)
    # Demonstra a superioridade do A*/IDA*
    # ===================================================================
    MOVIMENTOS_DIFICIL = 40

    print(f"\n\n{'='*65}")
    print(f"  RODADA 2: CONFIGURAÇÕES DIFÍCEIS ({MOVIMENTOS_DIFICIL} movimentos)")
    print(f"  BFS e DFS provavelmente não resolverão")
    print(f"{'='*65}")

    algoritmos_dificil = ["BFS", "DFS", "A*", "IDA*"]
    resultados_dificil = {a: [] for a in algoritmos_dificil}

    for teste_num in range(1, NUM_TESTES + 1):
        print(f"\n--- Teste {teste_num}/{NUM_TESTES} ---")
        estado_inicial = gerar_estado_embaralhado(
            target, TAMANHO_TABULEIRO, MOVIMENTOS_DIFICIL
        )
        print(f"Estado: {estado_inicial}")
        imprimir_tabuleiro(estado_inicial, TAMANHO_TABULEIRO)

        print("  A*:", end=" ")
        res = executar_a_estrela(estado_inicial, target, 1000000)
        resultados_dificil["A*"].append(res)

        print("  IDA*:", end=" ")
        res = executar_ida_estrela(estado_inicial, target, 5000000)
        resultados_dificil["IDA*"].append(res)

        print("  BFS:", end=" ")
        res = executar_bfs(estado_inicial, target, 300000)
        resultados_dificil["BFS"].append(res)

        print("  DFS:", end=" ")
        res = executar_dfs(estado_inicial, target, 80, 300000)
        resultados_dificil["DFS"].append(res)

    print(f"\n{'='*65}")
    print(f"  RESUMO RODADA 2 - DIFÍCIL ({MOVIMENTOS_DIFICIL} movimentos)")
    print(f"{'='*65}")
    imprimir_tabela_resultados(resultados_dificil, algoritmos_dificil,
                               f"{MOVIMENTOS_DIFICIL} movimentos")

    # ===================================================================
    # Análise Comparativa Final
    # ===================================================================
    print(f"\n\n{'='*65}")
    print("  ANÁLISE COMPARATIVA FINAL (TAREFA 5)")
    print(f"{'='*65}")
    print("""
  BFS (Busca em Largura):
    - Garante solução ótima (menor número de movimentos).
    - Complexidade de memória: O(b^d), onde b é o fator de ramificação
      (~3 para o 15-puzzle) e d é a profundidade da solução.
    - Para o 15-puzzle, configurações com mais de ~15 movimentos ótimos
      já tornam a BFS impraticável pelo consumo de memória.

  DFS (Busca em Profundidade):
    - NÃO garante solução ótima (pode encontrar caminhos muito longos).
    - Complexidade de memória: O(b*m), onde m é a profundidade máxima.
    - Com limite de profundidade, pode não encontrar solução.
    - Quando encontra, o caminho geralmente é mais longo que o ótimo.

  A* (A-Estrela):
    - Garante solução ótima com heurística admissível e consistente.
    - Heurística de Manhattan: soma das distâncias de cada peça à sua
      posição objetivo. Admissível e consistente.
    - Função de custo: f(n) = g(n) + h(n)
        g(n) = número de movimentos desde o estado inicial
        h(n) = distância de Manhattan
    - Muito mais eficiente que BFS (expande ordens de grandeza menos nós).
    - Limitação: consumo de memória para configurações muito difíceis.

  IDA* (Iterative Deepening A*):
    - Garante solução ótima (mesma garantia do A*).
    - Usa memória linear O(d), ideal para o 15-puzzle.
    - Reexplora nós a cada iteração, mas na prática é muito rápido.
    - Melhor algoritmo para o 15-puzzle dentre os implementados.

  Conclusão: Para o 15-puzzle, a ordem de eficiência prática é:
    IDA* > A* >> BFS > DFS
""")
    print(f"{'='*65}")
    print("  FIM DA EXECUÇÃO")
    print(f"{'='*65}")


if __name__ == "__main__":
    main()

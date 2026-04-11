import heapq
import time
import sys
from collections import deque
from structure import Node


# Aumentar limite de recursão para IDA*
sys.setrecursionlimit(200000)


# ---------------------------------------------------------------------------
# Funções auxiliares
# ---------------------------------------------------------------------------

def GeraSucessores(estado_atual, tamanho_linha):
    """
    Gera todos os estados filhos válidos a partir do estado atual.
    Retorna lista de tuplas (novo_estado, ação).
    """
    sucessores = []
    i = estado_atual.index(0)

    movimentos = [
        ("CIMA",     i - tamanho_linha, i >= tamanho_linha),
        ("BAIXO",    i + tamanho_linha, i < (tamanho_linha ** 2) - tamanho_linha),
        ("ESQUERDA", i - 1,             i % tamanho_linha != 0),
        ("DIREITA",  i + 1,             (i + 1) % tamanho_linha != 0),
    ]

    for acao, novo_i, eh_valido in movimentos:
        if eh_valido:
            novo_estado = estado_atual.copy()
            novo_estado[i], novo_estado[novo_i] = novo_estado[novo_i], novo_estado[i]
            sucessores.append((novo_estado, acao))

    return sucessores


def reconstruir_caminho(no_final):
    """Reconstrói a lista de movimentos do nó raiz até o nó final."""
    caminho = []
    no = no_final
    while no.pai is not None:
        caminho.append(no.movimento)
        no = no.pai
    caminho.reverse()
    return caminho


# ---------------------------------------------------------------------------
# Heurísticas (Tarefa 4)
# ---------------------------------------------------------------------------

def _construir_tabela_objetivo(target, tamanho_linha):
    """Pré-computa a posição objetivo de cada peça (lookup rápido)."""
    tabela = {}
    for idx, valor in enumerate(target):
        tabela[valor] = (idx // tamanho_linha, idx % tamanho_linha)
    return tabela


def heuristica_manhattan(estado, tabela_obj, tamanho_linha):
    """
    Distância de Manhattan: soma das distâncias horizontais e verticais
    de cada peça até sua posição objetivo.

    Esta é uma heurística admissível (nunca superestima o custo real)
    e consistente, tornando o A* ótimo.
    """
    distancia = 0
    for idx, valor in enumerate(estado):
        if valor == 0:
            continue
        linha_atual = idx // tamanho_linha
        col_atual = idx % tamanho_linha
        linha_obj, col_obj = tabela_obj[valor]
        distancia += abs(linha_atual - linha_obj) + abs(col_atual - col_obj)
    return distancia


# ---------------------------------------------------------------------------
# Busca em Largura - BFS (Tarefa 3)
# ---------------------------------------------------------------------------

def BuscaEmLargura(fila, target, visitados, limite_nos=500000):
    """
    Busca em Largura (Breadth-First Search).

    Garante encontrar a solução ótima (menor número de movimentos)
    pois explora nível por nível.

    Retorna dicionário com métricas.
    """
    tamanho_linha = int(len(target) ** 0.5)
    inicio = time.time()

    while fila:
        if len(visitados) > limite_nos:
            fim = time.time()
            print(f"BFS: Limite de {limite_nos} nós atingido. Abortando.")
            return {
                "algoritmo": "BFS",
                "solucao_encontrada": False,
                "nos_expandidos": len(visitados),
                "movimentos": -1,
                "tempo": fim - inicio,
            }

        no_atual = fila.popleft()

        if no_atual.estado == target:
            fim = time.time()
            caminho = reconstruir_caminho(no_atual)
            print(f"Solução encontrada (BFS)!")
            print(f"  Movimentos: {len(caminho)}")
            print(f"  Nós explorados: {len(visitados)}")
            print(f"  Tempo: {fim - inicio:.4f}s")
            return {
                "algoritmo": "BFS",
                "solucao_encontrada": True,
                "nos_expandidos": len(visitados),
                "movimentos": len(caminho),
                "tempo": fim - inicio,
                "caminho": caminho,
            }

        sucessores = GeraSucessores(no_atual.estado, tamanho_linha)

        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            if estado_congelado not in visitados:
                visitados.add(estado_congelado)
                novo_no = Node(
                    estado_filho,
                    pai=no_atual,
                    movimento=movimento_feito,
                    profundidade=no_atual.profundidade + 1,
                )
                fila.append(novo_no)

    fim = time.time()
    print("BFS: Solução não encontrada.")
    return {
        "algoritmo": "BFS",
        "solucao_encontrada": False,
        "nos_expandidos": len(visitados),
        "movimentos": -1,
        "tempo": fim - inicio,
    }


# ---------------------------------------------------------------------------
# Busca em Profundidade - DFS (Tarefa 3)
# ---------------------------------------------------------------------------

def BuscaEmProfundidade(pilha, target, visitados, limite_profundidade=50, limite_nos=500000):
    """
    Busca em Profundidade (Depth-First Search) com limite de profundidade.

    O limite de profundidade é essencial para evitar que o DFS explore
    caminhos infinitamente longos.

    NÃO garante solução ótima.

    Retorna dicionário com métricas.
    """
    tamanho_linha = int(len(target) ** 0.5)
    inicio = time.time()

    while pilha:
        if len(visitados) > limite_nos:
            fim = time.time()
            print(f"DFS: Limite de {limite_nos} nós atingido. Abortando.")
            return {
                "algoritmo": "DFS",
                "solucao_encontrada": False,
                "nos_expandidos": len(visitados),
                "movimentos": -1,
                "tempo": fim - inicio,
            }

        no_atual = pilha.pop()

        if no_atual.estado == target:
            fim = time.time()
            caminho = reconstruir_caminho(no_atual)
            print(f"Solução encontrada (DFS)!")
            print(f"  Movimentos: {len(caminho)}")
            print(f"  Nós explorados: {len(visitados)}")
            print(f"  Tempo: {fim - inicio:.4f}s")
            return {
                "algoritmo": "DFS",
                "solucao_encontrada": True,
                "nos_expandidos": len(visitados),
                "movimentos": len(caminho),
                "tempo": fim - inicio,
                "caminho": caminho,
            }

        # Limite de profundidade
        if no_atual.profundidade >= limite_profundidade:
            continue

        sucessores = GeraSucessores(no_atual.estado, tamanho_linha)

        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            if estado_congelado not in visitados:
                visitados.add(estado_congelado)
                novo_no = Node(
                    estado_filho,
                    pai=no_atual,
                    movimento=movimento_feito,
                    profundidade=no_atual.profundidade + 1,
                )
                pilha.append(novo_no)

    fim = time.time()
    print("DFS: Solução não encontrada dentro do limite.")
    return {
        "algoritmo": "DFS",
        "solucao_encontrada": False,
        "nos_expandidos": len(visitados),
        "movimentos": -1,
        "tempo": fim - inicio,
    }


# ---------------------------------------------------------------------------
# Busca A* (Tarefa 4)
# ---------------------------------------------------------------------------

def BuscaAEstrela(estado_inicial, target, limite_nos=1000000):
    """
    Busca A* (A-Star) com heurística de Manhattan.

    Usa f(n) = g(n) + h(n) onde:
        g(n) = custo do caminho da raiz até n (número de movimentos)
        h(n) = heurística de Manhattan

    A heurística de Manhattan é admissível e consistente, garantindo
    que o A* encontra a solução ótima.

    Retorna dicionário com métricas.
    """
    tamanho_linha = int(len(target) ** 0.5)
    tabela_obj = _construir_tabela_objetivo(target, tamanho_linha)
    inicio = time.time()

    h_inicial = heuristica_manhattan(estado_inicial, tabela_obj, tamanho_linha)
    no_raiz = Node(estado_inicial, heuristica=h_inicial)

    contador = 0
    fronteira = []
    heapq.heappush(fronteira, (no_raiz.custo_total, contador, no_raiz))

    melhor_g = {tuple(estado_inicial): 0}
    nos_expandidos = 0

    while fronteira:
        if nos_expandidos > limite_nos:
            fim = time.time()
            print(f"A*: Limite de {limite_nos} nós atingido. Abortando.")
            return {
                "algoritmo": "A*",
                "solucao_encontrada": False,
                "nos_expandidos": nos_expandidos,
                "movimentos": -1,
                "tempo": fim - inicio,
            }

        _, _, no_atual = heapq.heappop(fronteira)
        nos_expandidos += 1

        estado_t = tuple(no_atual.estado)

        if no_atual.profundidade > melhor_g.get(estado_t, float('inf')):
            continue

        if no_atual.estado == target:
            fim = time.time()
            caminho = reconstruir_caminho(no_atual)
            print(f"Solução encontrada (A*)!")
            print(f"  Movimentos: {len(caminho)}")
            print(f"  Nós explorados: {nos_expandidos}")
            print(f"  Tempo: {fim - inicio:.4f}s")
            return {
                "algoritmo": "A*",
                "solucao_encontrada": True,
                "nos_expandidos": nos_expandidos,
                "movimentos": len(caminho),
                "tempo": fim - inicio,
                "caminho": caminho,
            }

        sucessores = GeraSucessores(no_atual.estado, tamanho_linha)

        for estado_filho, movimento_feito in sucessores:
            novo_g = no_atual.profundidade + 1
            estado_filho_t = tuple(estado_filho)

            if novo_g < melhor_g.get(estado_filho_t, float('inf')):
                melhor_g[estado_filho_t] = novo_g
                h = heuristica_manhattan(estado_filho, tabela_obj, tamanho_linha)
                novo_no = Node(
                    estado_filho,
                    pai=no_atual,
                    movimento=movimento_feito,
                    profundidade=novo_g,
                    heuristica=h,
                )
                contador += 1
                heapq.heappush(fronteira, (novo_no.custo_total, contador, novo_no))

    fim = time.time()
    print("A*: Solução não encontrada.")
    return {
        "algoritmo": "A*",
        "solucao_encontrada": False,
        "nos_expandidos": nos_expandidos,
        "movimentos": -1,
        "tempo": fim - inicio,
    }


# ---------------------------------------------------------------------------
# IDA* - Iterative Deepening A*
# ---------------------------------------------------------------------------

def BuscaIDAEstrela(estado_inicial, target, limite_nos=5000000):
    """
    IDA* (Iterative Deepening A*).

    Combina a otimalidade do A* com o uso de memória linear do DFS.
    Ideal para o 15-puzzle onde o A* puro pode esgotar a memória.

    Retorna dicionário com métricas.
    """
    tamanho_linha = int(len(target) ** 0.5)
    tabela_obj = _construir_tabela_objetivo(target, tamanho_linha)
    inicio = time.time()

    h_inicial = heuristica_manhattan(estado_inicial, tabela_obj, tamanho_linha)
    limite = h_inicial
    nos_expandidos = [0]

    OPOSTO = {
        "CIMA": "BAIXO", "BAIXO": "CIMA",
        "ESQUERDA": "DIREITA", "DIREITA": "ESQUERDA",
    }

    def busca(estado, g, limite_f, ultimo_movimento, caminho_movimentos):
        nos_expandidos[0] += 1

        if nos_expandidos[0] > limite_nos:
            return -2  # abort

        h = heuristica_manhattan(estado, tabela_obj, tamanho_linha)
        f = g + h

        if f > limite_f:
            return f

        if estado == target:
            return -1  # encontrou

        minimo = float('inf')
        i = estado.index(0)

        movimentos = [
            ("CIMA",     i - tamanho_linha, i >= tamanho_linha),
            ("BAIXO",    i + tamanho_linha, i < (tamanho_linha ** 2) - tamanho_linha),
            ("ESQUERDA", i - 1,             i % tamanho_linha != 0),
            ("DIREITA",  i + 1,             (i + 1) % tamanho_linha != 0),
        ]

        for acao, novo_i, eh_valido in movimentos:
            if not eh_valido:
                continue
            if ultimo_movimento and acao == OPOSTO[ultimo_movimento]:
                continue

            estado[i], estado[novo_i] = estado[novo_i], estado[i]
            caminho_movimentos.append(acao)

            resultado = busca(estado, g + 1, limite_f, acao, caminho_movimentos)

            if resultado == -1:
                return -1
            if resultado == -2:
                estado[i], estado[novo_i] = estado[novo_i], estado[i]
                caminho_movimentos.pop()
                return -2

            if resultado < minimo:
                minimo = resultado

            estado[i], estado[novo_i] = estado[novo_i], estado[i]
            caminho_movimentos.pop()

        return minimo

    estado = estado_inicial.copy()
    caminho = []

    while True:
        resultado = busca(estado, 0, limite, None, caminho)

        if resultado == -1:
            fim = time.time()
            print(f"Solução encontrada (IDA*)!")
            print(f"  Movimentos: {len(caminho)}")
            print(f"  Nós explorados: {nos_expandidos[0]}")
            print(f"  Tempo: {fim - inicio:.4f}s")
            return {
                "algoritmo": "IDA*",
                "solucao_encontrada": True,
                "nos_expandidos": nos_expandidos[0],
                "movimentos": len(caminho),
                "tempo": fim - inicio,
                "caminho": caminho.copy(),
            }

        if resultado == -2:
            fim = time.time()
            print(f"IDA*: Limite de {limite_nos} nós atingido. Abortando.")
            return {
                "algoritmo": "IDA*",
                "solucao_encontrada": False,
                "nos_expandidos": nos_expandidos[0],
                "movimentos": -1,
                "tempo": fim - inicio,
            }

        if resultado == float('inf'):
            fim = time.time()
            print("IDA*: Solução não encontrada.")
            return {
                "algoritmo": "IDA*",
                "solucao_encontrada": False,
                "nos_expandidos": nos_expandidos[0],
                "movimentos": -1,
                "tempo": fim - inicio,
            }

        limite = resultado

from collections import deque
from structure import Node, BuscaMatrizSolucionavel
from algorithms import BuscaEmLargura, BuscaEmProfundidade

def main():
    TAMANHO_TABULEIRO = 3
    
    matriz = BuscaMatrizSolucionavel(TAMANHO_TABULEIRO)
    tamanho_total = len(matriz.vector)
    target = list(range(1, tamanho_total)) + [0]

    print(f"Vetor original: {matriz.vector}")
    print(f"Objetivo dinâmico gerado: {target}")

    no_raiz = Node(matriz.vector)

    print("\n--- INICIANDO A BFS PARA A MESMA MATRIZ ---")
    fila_de_busca = deque([no_raiz])
    visitados_bfs = set([tuple(no_raiz.estado)])
    BuscaEmLargura(fila_de_busca, target, visitados_bfs)

    print("\n--- INICIANDO A DFS PARA A MESMA MATRIZ ---")
    pilha_de_busca = [no_raiz] 
    visitados_dfs = set([tuple(no_raiz.estado)]) 
    BuscaEmProfundidade(pilha_de_busca, target, visitados_dfs)

# O trecho abaixo garante que o script só rode quando chamado diretamente
if __name__ == "__main__":
    main()
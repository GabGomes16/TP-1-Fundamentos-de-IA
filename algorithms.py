from collections import deque
from structure import Node

def GeraSucessores(estado_atual, tamanho_linha):
    sucessores = []
    i = estado_atual.index(0)
    
    movimentos = [
        ("CIMA",     i - tamanho_linha, i >= tamanho_linha),
        ("BAIXO",    i + tamanho_linha, i < (tamanho_linha ** 2) - tamanho_linha),
        ("ESQUERDA", i - 1,             i % tamanho_linha != 0),
        ("DIREITA",  i + 1,             (i + 1) % tamanho_linha != 0)
    ]
    
    for acao, novo_i, eh_valido in movimentos:
        if eh_valido:
            novo_estado = estado_atual.copy()
            novo_estado[i], novo_estado[novo_i] = novo_estado[novo_i], novo_estado[i]
            sucessores.append((novo_estado, acao))
            
    return sucessores

def BuscaEmLargura(fila, target, visitados):
    while fila:
        no_atual = fila.popleft()
        
        if no_atual.estado == target:
            print("Solução encontrada (BFS)!")
            caminho_movimentos = []
            no_rastreio = no_atual
            
            while no_rastreio.pai is not None:
                caminho_movimentos.append(no_rastreio.movimento)
                no_rastreio = no_rastreio.pai
                
            caminho_movimentos.reverse()
            print(f"Quantidade de movimentos: {len(caminho_movimentos)}")
            print(f"Total de nós explorados: {len(visitados)}")
            break
            
        sucessores = GeraSucessores(no_atual.estado, int(len(no_atual.estado) ** 0.5))
        
        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            if estado_congelado not in visitados:
                visitados.add(estado_congelado)
                novo_no = Node(estado_filho, pai=no_atual, movimento=movimento_feito)
                fila.append(novo_no)

def BuscaEmProfundidade(pilha, target, visitados):
    while pilha:
        no_atual = pilha.pop()

        if no_atual.estado == target:
            print("Solução encontrada (DFS)!")
            caminho_movimentos = []
            no_rastreio = no_atual
            
            while no_rastreio.pai is not None:
                caminho_movimentos.append(no_rastreio.movimento)
                no_rastreio = no_rastreio.pai
                
            caminho_movimentos.reverse()
            print(f"Quantidade de movimentos: {len(caminho_movimentos)}")
            print(f"Total de nós explorados: {len(visitados)}")
            break

        sucessores = GeraSucessores(no_atual.estado, int(len(no_atual.estado) ** 0.5))

        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            if estado_congelado not in visitados:
                visitados.add(estado_congelado)
                novo_no = Node(estado_filho, pai=no_atual, movimento=movimento_feito)
                pilha.append(novo_no)
import random
from collections import deque
# 1. Escolha o tamanho do tabuleiro aqui (3 para Jogo do 8, 4 para Jogo do 15)
TAMANHO_TABULEIRO = 3

class Matriz:
    # Inicializa Objeto
    def __init__(self, size):
        self.size = size
        self.vector = self.fill_matriz()
        self.puzzle = self.transform()
    
    # Preenche matriz com ordem aleatória
    def fill_matriz(self):
        aux_vector = []
        aux_vector = list(range(self.size ** 2))

        random.shuffle(aux_vector)
        self.vector = aux_vector
        return self.vector
    
    # Converte vetor(1D) para veotr de vetores(2D)
    def transform(self):
        self.puzzle = [self.vector[i : i + self.size] for i in range(0, len(self.vector), self.size)]
        return self.puzzle

    # Contabiliza número de inversões
    def inversion_count(self):
        num_inversions = 0
        for i in range(len(self.vector) - 1):
            for j in range(i + 1, len(self.vector)):

                if self.vector[i] == 0 or self.vector[j] == 0:
                    continue 
                if self.vector[i] > self.vector[j]:
                    num_inversions += 1

        return num_inversions

    ## TAREFA 1
    def HaveSolution(self):
        rest = self.size % 2
        num_inversions = self.inversion_count()
        rest_inversion = num_inversions % 2
        if(rest):
            # print(f"Tamanho impar: {self.size}")
            if not(rest_inversion):
                # print(f"Inversoes pares ({num_inversions}). (Solucionável)")
                return True
            else:
                # print(f"Numero de inversoes impar ({num_inversions}). (Insolúvel)")
                return False
        elif not(rest):
            # print(f"Tamanho par: {rest}")
            index_line = 0
            for i, line in enumerate(self.puzzle):
                if 0 in line:
                    index_line = self.size - i
                    break 

            if(index_line % 2 == 0 and rest_inversion):
                # print(f"Linha par ({index_line}) e Inversoes impares ({num_inversions}). (Solucionável)")
                return True
                
            elif(index_line % 2 == 1 and not rest_inversion):
                # print(f"Linha impar ({index_line}) e Inversoes pares ({num_inversions}). (Solucionável)")
                return True
                
            else:
                # print(f"Combinação de linha ({index_line}) e inversoes ({num_inversions}) inválida. (Insolúvel)")
                return False
        else:
            # print("Caso 4")
            return False


class Node:
    def __init__(self, estado, pai = None, movimento = None, profundidade = 0):
        self.estado = estado
        self.pai = pai
        self.movimento = movimento
        self.profundidade = profundidade



## TAREFA 2
def BuscaMatrizSolucionavel(size):
    initial_table = Matriz(size)

    while not initial_table.HaveSolution():

        # print("Gerou um estado insolúvel. Tentando novamente...")
        # Embaralha novamente
        initial_table.fill_matriz()
        #Transforma a dimensão de 1D pra 2D
        initial_table.transform()

    # print("\nSucesso! Matriz solucionável gerada:")
    # print(initial_table.vector)
    return initial_table

## TAREFA 3
def GeraSucessores(estado_atual, tamanho_linha):
    sucessores = []
    
    # 1. Encontra onde está o buraco negro (o zero)
    i = estado_atual.index(0)
    
    # 2. Define os possíveis movimentos (Cima, Baixo, Esquerda, Direita)
    # Formato: ("NOME_DO_MOVIMENTO", novo_indice, regra_de_validacao)
    movimentos = [
        ("CIMA",     i - tamanho_linha, i >= tamanho_linha),
        ("BAIXO",    i + tamanho_linha, i < (tamanho_linha ** 2) - tamanho_linha),
        ("ESQUERDA", i - 1,             i % tamanho_linha != 0),
        ("DIREITA",  i + 1,             (i + 1) % tamanho_linha != 0)
    ]
    
    # 3. Executa os movimentos válidos
    for acao, novo_i, eh_valido in movimentos:
        if eh_valido:
            # IMPORTANTE: Cria uma CÓPIA do vetor atual para não sujar o original
            novo_estado = estado_atual.copy()
            
            # Troca o 0 com a peça vizinha
            novo_estado[i], novo_estado[novo_i] = novo_estado[novo_i], novo_estado[i]
            
            # Adiciona a tupla (novo_estado, acao_feita) à lista de filhos
            sucessores.append((novo_estado, acao))
            
    return sucessores


def BuscaEmLargura(fila, target, visitados):

    # O Laço Principal da BFS
    while fila:
        
        # 1. REMOVE: Tira o primeiro Nó da fila para ser processado
        no_atual = fila.popleft()
        
        # 2. TESTE DE OBJETIVO: Coloque o trecho de código EXATAMENTE AQUI
        if no_atual.estado == target:
            print("Solução encontrada!")
            
            # --- ROTINA PARA EXTRAIR O CAMINHO ---
            caminho_movimentos = []
            no_rastreio = no_atual
            
            # Sobe a árvore até chegar na raiz (que não tem pai)
            while no_rastreio.pai is not None:
                caminho_movimentos.append(no_rastreio.movimento)
                no_rastreio = no_rastreio.pai
                
            # Como subimos do fim para o começo, precisamos inverter a lista
            caminho_movimentos.reverse()
            
            print(f"Quantidade de movimentos: {len(caminho_movimentos)}")
            # print(f"Sequência de movimentos: {caminho_movimentos}")
            print(f"Total de nós explorados: {len(visitados)}")
            
            # Interrompe a busca, pois já achamos o melhor caminho
            break
            
        # 3. EXPANSÃO: Se não for o objetivo, gera os próximos movimentos
        sucessores = GeraSucessores(no_atual.estado, int(len(no_atual.estado) ** 0.5))
        
        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            
            # Só processa se for um estado inédito
            if estado_congelado not in visitados:
                # Anota no histórico (para não visitar de novo)
                visitados.add(estado_congelado)
                
                # Cria a nova caixinha (Nó)
                novo_no = Node(estado_filho, pai=no_atual, movimento=movimento_feito)
                
                # INSERE: coloca o novo Nó no final da fila
                fila.append(novo_no)


def BuscaEmProfundidade(pilha, target, visitados):

    while pilha:
        # A Mágica da DFS: pop() tira do final da lista (comportamento de Pilha)
        no_atual = pilha.pop()

        # CORREÇÃO: Comparando o estado do nó, não o objeto
        if no_atual.estado == target:
            print("Solução encontrada (DFS)!")
            
            # --- ROTINA PARA EXTRAIR O CAMINHO ---
            caminho_movimentos = []
            no_rastreio = no_atual
            
            while no_rastreio.pai is not None:
                caminho_movimentos.append(no_rastreio.movimento)
                no_rastreio = no_rastreio.pai
                
            caminho_movimentos.reverse()
            
            print(f"Quantidade de movimentos: {len(caminho_movimentos)}")
            # print(f"Sequência de movimentos: {caminho_movimentos}")
            print(f"Total de nós explorados: {len(visitados)}")
            break

        sucessores = GeraSucessores(no_atual.estado, int(len(no_atual.estado) ** 0.5))

        for estado_filho, movimento_feito in sucessores:
            estado_congelado = tuple(estado_filho)
            
            # Nota do TP1: Necessário evitar ciclos 
            if estado_congelado not in visitados:
                visitados.add(estado_congelado)
                
                novo_no = Node(estado_filho, pai=no_atual, movimento=movimento_feito)
                
                # INSERE: coloca no topo da pilha
                pilha.append(novo_no)

# 2. Gera o estado inicial garantidamente solucionável
matriz = BuscaMatrizSolucionavel(TAMANHO_TABULEIRO)

# 3. Define o alvo dinamicamente baseado no tamanho gerado
tamanho_total = len(matriz.vector)
target = list(range(1, tamanho_total)) + [0]

# Opcional: Imprime para você conferir se gerou certinho antes de rodar a BFS
print(f"Vetor original: {matriz.vector}")
print(f"Objetivo dinâmico gerado: {target}")

# 4. Inicializando as Estruturas da BFS
no_raiz = Node(matriz.vector)

print("\n--- INICIANDO A BFS PARA A MESMA MATRIZ ---")
# --- SETUP E EXECUÇÃO DA BFS ---
fila_de_busca = deque([no_raiz])
visitados_bfs = set([tuple(no_raiz.estado)])
BuscaEmLargura(fila_de_busca, target, visitados_bfs)

print("\n--- INICIANDO A DFS PARA A MESMA MATRIZ ---")

# --- SETUP E EXECUÇÃO DA DFS (ZERA TUDO) ---
pilha_de_busca = [no_raiz] # Uma nova pilha
visitados_dfs = set([tuple(no_raiz.estado)]) # UM NOVO SET LIMPO
BuscaEmProfundidade(pilha_de_busca, target, visitados_dfs)
import random


class Matriz:
    """
    Representa o tabuleiro do puzzle NxN.
    Responsável por gerar configurações aleatórias e verificar solubilidade.
    """

    def __init__(self, size):
        self.size = size
        self.vector = []
        self.puzzle = []
        self.fill_matriz()
        self.transform()

    def fill_matriz(self):
        """Gera uma permutação aleatória das peças [0, 1, ..., size²-1]."""
        self.vector = list(range(self.size ** 2))
        random.shuffle(self.vector)
        return self.vector

    def transform(self):
        """Converte o vetor linear em matriz 2D (usado apenas para exibição/verificação)."""
        self.puzzle = [
            self.vector[i : i + self.size]
            for i in range(0, len(self.vector), self.size)
        ]
        return self.puzzle

    def inversion_count(self):
        """
        Conta o número de inversões no vetor.
        Uma inversão é um par (a, b) onde a aparece antes de b mas a > b,
        ignorando o espaço vazio (0).
        """
        num_inversions = 0
        for i in range(len(self.vector) - 1):
            for j in range(i + 1, len(self.vector)):
                if self.vector[i] == 0 or self.vector[j] == 0:
                    continue
                if self.vector[i] > self.vector[j]:
                    num_inversions += 1
        return num_inversions

    def HaveSolution(self):
        """
        Verifica se a configuração atual é solucionável.

        Regras (para grid de largura N):
        - Se N é ímpar: solucionável se número de inversões é par.
        - Se N é par: solucionável se:
            * O espaço vazio está em uma linha par contando de baixo
              E o número de inversões é ímpar, OU
            * O espaço vazio está em uma linha ímpar contando de baixo
              E o número de inversões é par.
        """
        num_inversions = self.inversion_count()

        if self.size % 2 == 1:
            # Grid ímpar: solucionável se inversões pares
            return num_inversions % 2 == 0
        else:
            # Grid par: depende da posição do espaço vazio
            # Encontrar a linha do espaço vazio contando de baixo (1-indexed)
            blank_row_from_bottom = 0
            for i, line in enumerate(self.puzzle):
                if 0 in line:
                    blank_row_from_bottom = self.size - i
                    break

            if blank_row_from_bottom % 2 == 0:
                # Linha par de baixo -> inversões ímpares
                return num_inversions % 2 == 1
            else:
                # Linha ímpar de baixo -> inversões pares
                return num_inversions % 2 == 0

    def print_puzzle(self):
        """Exibe o tabuleiro formatado."""
        for row in self.puzzle:
            print([f"{x:2d}" if x != 0 else "  " for x in row])
        print()


class Node:
    """
    Representa um nó na árvore de busca.

    Atributos:
        estado: lista linear representando o tabuleiro
        pai: nó pai (para reconstrução do caminho)
        movimento: ação que levou a este estado ("CIMA", "BAIXO", etc.)
        profundidade: g(n) - custo do caminho desde a raiz (= número de movimentos)
        heuristica: h(n) - estimativa de custo até o objetivo
        custo_total: f(n) = g(n) + h(n) - usado pelo A*
    """

    def __init__(self, estado, pai=None, movimento=None, profundidade=0, heuristica=0):
        self.estado = estado
        self.pai = pai
        self.movimento = movimento
        self.profundidade = profundidade      # g(n)
        self.heuristica = heuristica          # h(n)
        self.custo_total = profundidade + heuristica  # f(n) = g(n) + h(n)

    def __lt__(self, other):
        """Comparação para a fila de prioridade do A*."""
        return self.custo_total < other.custo_total


def BuscaMatrizSolucionavel(size):
    """
    Gera configurações aleatórias até encontrar uma solucionável.
    Tarefa 1 + Tarefa 2 combinadas.
    """
    initial_table = Matriz(size)
    while not initial_table.HaveSolution():
        initial_table.fill_matriz()
        initial_table.transform()
    return initial_table

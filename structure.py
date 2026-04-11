import random

class Matriz:
    def __init__(self, size):
        self.size = size
        self.vector = self.fill_matriz()
        self.puzzle = self.transform()
    
    def fill_matriz(self):
        aux_vector = list(range(self.size ** 2))
        random.shuffle(aux_vector)
        self.vector = aux_vector
        return self.vector
    
    def transform(self):
        self.puzzle = [self.vector[i : i + self.size] for i in range(0, len(self.vector), self.size)]
        return self.puzzle

    def inversion_count(self):
        num_inversions = 0
        for i in range(len(self.vector) - 1):
            for j in range(i + 1, len(self.vector)):
                if self.vector[i] == 0 or self.vector[j] == 0:
                    continue 
                if self.vector[i] > self.vector[j]:
                    num_inversions += 1
        return num_inversions

    def HaveSolution(self):
        rest = self.size % 2
        num_inversions = self.inversion_count()
        rest_inversion = num_inversions % 2
        
        if rest:
            if not rest_inversion:
                return True
            else:
                return False
        elif not rest:
            index_line = 0
            for i, line in enumerate(self.puzzle):
                if 0 in line:
                    index_line = self.size - i
                    break 

            if index_line % 2 == 0 and rest_inversion:
                return True
            elif index_line % 2 == 1 and not rest_inversion:
                return True
            else:
                return False
        else:
            return False

class Node:
    def __init__(self, estado, pai = None, movimento = None, profundidade = 0):
        self.estado = estado
        self.pai = pai
        self.movimento = movimento
        self.profundidade = profundidade

def BuscaMatrizSolucionavel(size):
    initial_table = Matriz(size)
    while not initial_table.HaveSolution():
        initial_table.fill_matriz()
        initial_table.transform()
    return initial_table
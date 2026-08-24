"""
questao1.py
Questão 1
Kataryne Ferreira Cunha de Almeida - 201920612911

"""


class ListaSequencial:
    def __init__(self, max_size=100):
        """Cria uma lista vazia"""
        self.max_size = max_size
        self.v = [None] * max_size  # vetor fixo
        self.n = 0  # quantidade de elementos

    def vazia(self):
        """Verificar se a lista está vazia"""
        return self.n == 0

    def cheia(self):
        """Verificar se a lista está cheia"""
        return self.n == self.max_size

    def tamanho(self):
        """Obter o tamanho da lista"""
        return self.n

    def get(self, i):
        """Retorna o i-ésimo elemento da lista"""
        if i>=0 and i<self.n:
            return self.v[i]
        else:
            raise IndexError("Posição não válida")
    
    def insere(self, pos, valor):
        """ Inserir elemento na posição pos"""
        if self.cheia():
            raise IndexError("Lista cheia")
        if pos<0 or pos>self.n:
            raise IndexError("Posição não válida")

        # deslocar elementos à direita para inserção
        for i in range(self.n, pos, -1):
            self.v[i] = self.v[i-1]

        # inserir
        self.v[pos] = valor
        self.n+=1
        
    def remove(self, pos):
        """Remover elemento da posição pos"""
        if self.vazia():
            raise Exception("Lista vazia")
        if pos < 0 or pos > self.n:
            raise IndexError("Posição inválida")

        valor = self.v[pos]
        # deslocar elementos à esquerda
        for i in range(pos, self.n-1):
            self.v[i] = self.v[i+1]

        self.v[self.n-1] = None
        self.n-=1
        return valor

    def pesquisa(self, x):
        """Pesquisar um dado elemento x, retornando a sua posição"""
        for i in range(self.n):
            if self.v[i] == x:
                return i # retorna posição i
        return -1 # não encontrado

#Teste
lista = ListaSequencial(10)
lista.insere(0,8)
lista.insere(1,3)
lista.insere(2,5)
lista.insere(3,4)
lista.insere(4,2)
lista.insere(2,9)
lista.remove(2)
print("Posição 5?",lista.pesquisa(5))
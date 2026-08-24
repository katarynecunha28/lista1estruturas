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

    def pesquisa(self, x):
        """Pesquisar um dado elemento x, retornando a sua posição"""
        for i in range(self.n):
            if self.v[i] == x:
                return i # retorna posição i
        return -1 # não encontrado

    def redimensionar(self):
        """ duplica o valor de max_size quando n for muito próximo e reduz pela metade quando n for muito menor que max_size/2."""
        if self.n >= self.max_size:
            self.max_size = self.max_size * 2
            #cria um novo vetor com o dobro do tamanho
            novo_vetor = [None] * self.max_size
            #copia os elementos do vetor antigo para o novo
            for i in range(self.n):
                novo_vetor[i] = self.v[i]
            self.v = novo_vetor
            
        elif self.n <= self.max_size // 4 and self.max_size > 1: 
            self.max_size = self.max_size // 2
            # cria um novo vetor com metade do tamanho
            novo_vetor = [None] * self.max_size
            # copia os elementos do vetor antigo para o novo
            for i in range(self.n):
                novo_vetor[i] = self.v[i]
            self.v = novo_vetor
            
    def insere(self, pos, valor):
        """ Inserir elemento na posição pos"""
                    
        if pos<0 or pos>=self.n+1:
            raise IndexError("Posição inválida")
            
        if self.n >= self.max_size:
            self.redimensionar() # redimensiona a lista caso precise aumentar o tamanho
            
        # deslocar elementos à direita
        for i in range(self.n, pos, -1):
            self.v[i] = self.v[i-1]
            
        # inserir elemento
        self.v[pos] = valor
        self.n +=1
            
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
        self.n -= 1
            
        self.redimensionar() # redimensiona a lista se necessário diminuir o tamanho
            
        return valor
                
    def insere_inicio(self, valor):
        """Inserir elemento no início da lista"""
        self.insere(0, valor)
            
    def insere_fim(self, valor):
        """Inserir elemento no final da lista"""
        self.insere(self.n, valor)
            
    def remove_inicio(self):
        """Remover elemento do início da lista"""
        return self.remove(0)
                
    def remove_fim(self):
        """Remover elemento do final da lista"""
        return self.remove(self.n-1)   

def teste():
    """Função de teste"""

     # Criar lista
    lista = ListaSequencial(10)
    print("Tamanho da lista:", lista.tamanho())
    print("Complexidade: vazia() = O(1), cheia() = O(1), tamanho() = O(1)\n")

    # Testar inserções no final 
    print("Inserindo no final = O(1) ")
    for i in range(1, 14):  # insere mais que a capacidade inicial para testar redimensionar
        lista.insere_fim(i)
        print(f"Depois de inserir {i}: {lista.v[:lista.n]}, max_size={lista.max_size}")
    print()

    # Testar inserção no início 
    print("insere_inicio) = O(n)")
    lista.insere_inicio(0)
    print(lista.v[:lista.n], "max_size=", lista.max_size, "\n")

    # Testar inserção no meio
    print("insere = O(n)")
    lista.insere(3, 28)
    print(lista.v[:lista.n], "\n")

    # Testar get
    print("Pegar elemento na posição 3 = O(1):", lista.get(3))

    # Testar pesquisa
    print("Posição 5? O(n):", lista.pesquisa(5))
    print("Pesquisa elemento 100 que não existe = O(n):", lista.pesquisa(100), "\n")

    # Testar remoção do início 
    print("Remove início = O(n):", lista.remove_inicio())
    print(lista.v[:lista.n], "\n")

    # Testar remoção do final 
    print("Remove fim = O(1):", lista.remove_fim())
    print(lista.v[:lista.n], "\n")

    # Testar remoção no meio
    print("Removendo posição 2 =  O(n):", lista.remove(2))
    print(lista.v[:lista.n], "max_size=", lista.max_size, "\n")

    # Remover vários elementos para testar redução de tamanho 
    print("Removendo elementos do fim para testar função resized = O(n)")
    while not lista.vazia():
        lista.remove_fim()
        print("Lista:", lista.v[:lista.n], "max_size=", lista.max_size)
    print("\nTeste concluído.")


if __name__ == "__main__":
    teste() 

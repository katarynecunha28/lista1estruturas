"""
questao3.py
Questão 3
Kataryne Ferreira Cunha de Almeida - 201920612911

"""
class No:
    def __init__(self, dado, antecessor, successor):
        self.dado = dado
        self.ant = antecessor
        self.prox = successor
        
class ListaDuplaEncadeada:
    def __init__(self):
        """Criar lista vazia"""
        self.head = No(None, None, None)
        self.tail = No(None, None, None)
        # tail é no final
        self.head.prox = self.tail
        # head é no início
        self.tail.ant = self.head
        self.n = 0

    def __insere(self, dado, antecessor, sucessor):
        """Método privado que insere um novo nó entre 2 já existentes"""
        novo = No(dado,antecessor, sucessor)
        antecessor.prox = novo
        sucessor.ant = novo
        self.n +=1
    
    def insere_inicio(self, dado):
        """"Insere um nó no inicio da lista"""
        self.__insere(dado, self.head, self.head.prox)

    def insere_fim(self, dado):
        """"Insere um nó no fim da lista"""
        self.__insere(dado, self.tail.ant, self.tail)

    def __remove(self, no):
        """Método privado que remove um nó intermediario"""
        antecessor = no.ant
        sucessor = no.prox
        antecessor.prox = sucessor
        sucessor.ant = antecessor
        self.n -=1
        # retorna o elemento removido
        no.ant = None
        no.prox = None
        valor = no.dado
        no.dado = None
        return valor
        
    def remove_inicio(self):
        """"remove um nó do inicio da lista"""
        self.__remove(self.head.prox)

    def remove_fim(self):
        """"remove um nó do fim da lista"""
        self.__remove(self.tail.ant)

    def exibir(self):
        """Exibe a lista duplamente encadeada"""
        p = self.head
        elementos = []
        while p is not None:
            elementos.append(p.dado)
            p = p.prox
        return elementos

    def insere(self, pos, valor):
        """Insere um elemento na posição especificada"""
        if pos < 0 or pos > self.n:
            raise IndexError("Posição inválida")
            
        if pos == 0:
            self.insere_inicio(valor)
        elif pos == self.n:
            self.insere_fim(valor)
        else:
            # Encontrar o nó na posição pos
            atual = self.head.prox
            for _ in range(pos):
                atual = atual.prox
            # Inserir antes do nó atual
            self.__insere(valor, atual.ant, atual)
        
    def remove(self, pos):
        """Remove elemento da posição especificada"""
        if pos < 0 or pos >= self.n:
            raise IndexError("Posição inválida")
            
        if pos == 0:
            return self.remove_inicio()
        elif pos == self.n - 1:
            return self.remove_fim()
        else:
            # Encontrar o nó na posição pos
            atual = self.head.prox
            for _ in range(pos):
                atual = atual.prox
            return self.__remove(atual)
            
    def get(self, i):
        """Retorna o i-ésimo elemento da lista (indexado a partir de 0)"""
        if i < 0 or i >= self.n:
            raise IndexError("Índice fora dos limites da lista")
            
        # Percorre a lista até a posição i
        atual = self.head.prox
    
        for _ in range(i):
            atual = atual.prox
            
        return atual.dado
        
    def pesquisa(self, valor):
        """Retorna True se o valor existir na lista, False caso contrário"""
        atual = self.head.prox
        while atual is not None:
            if atual.dado == valor:
                return True
            atual = atual.prox
        return False

def teste():
    """Função de teste """

    # Criar lista
    lista = ListaDuplaEncadeada()
    print("Lista criada. Está vazia?", lista.vazia())
    print("Complexidade: vazia() = O(1), cheia() = O(1), tamanho() = O(1)\n")

    # Testar inserções no início 
    print("Inserindo no início = O(1)")
    for i in range(1, 6):
        lista.insere_inicio(i)
        print(f"Depois de inserir {i} no início: {lista.exibir()}")

    # Testar inserções no final 
    print("Inserindo no final = O(1)")
    for i in range(6, 11):
        lista.insere_fim(i)
        print(f"Depois de inserir {i} no final: {lista.exibir()}")
    print()

    # Testar inserções em posições específicas 
    print("Inserindo na posição 5 = O(n)")
    lista.insere(5, 99)
    print(f"Depois de inserir 99 na posição 5: {lista.exibir()}")
    print()

    # Testar pesquisa
    print("Posição 20? O(n)", lista.pesquisa(20))
    print("Pesquisa elemento 99 (não existe) = O(n):", lista.pesquisa(99), "\n")

    # Testar get
    print("Pegar elemento na posição 2 = O(n):", lista.get(2))
    print("Pegae elemento na posição 0 = O(1):", lista.get(0))
    print()

    # Testar remoções em posições específicas 
    print("Removendo da posição 5 = O(n)")
    removido = lista.remove(5)
    print(f"Depois de remover o índice 5 (valor {removido}): {lista.exibir()}")
    print()

    # Testar remoção no início 
    print("Removendo do início = O(1)")
    removido_inicio = lista.remove_inicio()
    print(f"Elemento removido do início: {removido_inicio}")
    print(f"Lista atual: {lista.exibir()}\n")

    # Testar remoção no fim 
    print("Removendo do final = O(1)")
    removido_fim = lista.remove_fim()
    print(f"Elemento removido do fim: {removido_fim}")
    print(f"Lista atual: {lista.exibir()}\n")

    # Testar esvaziar a lista
    print("Esvaziando a lista:")
    while not lista.vazia():
        lista.remove_inicio()
    print("Lista final vazia:", lista.exibir(), " Vazia?", lista.vazia())
    print("\nTeste concluído.")


if __name__ == "__main__":
    teste()

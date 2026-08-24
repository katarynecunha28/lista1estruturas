"""
questao2.py
Questão 2
Kataryne Ferreira Cunha de Almeida - 201920612911

"""

class No:
    def __init__(self, dado):
        self.dado = dado
        self.prox = None
        
class ListaEncadeada:
    def __init__(self):
        """Criar lista vazia"""
        self.head = None
        
    def vazia(self):
        """Verifica se a lista está vazia"""
        return self.head is None

    def cheia(self):
        """Limitado pela capacidade da memóiria"""
        try:
            _ = No(0)
            return False
        except MemoryError:
            return True
        
    def insere_inicio(self, valor):
        """Insere na cabeça da lista"""
        # Criamos um novo Nó
        novo = No(valor)
        # O novo nó aponta para a cabeça da lista
        novo.prox = self.head
        # atualizar a cabeça da lista
        self.head = novo
        
    def insere_fim(self, valor):
        """Insere na calda da lista"""
        #percorrer a lista até o final
        temp = self.head
        while temp.prox != None:
            temp = temp.prox

        # Criamos um novo no
        novo = No(valor)
        # Aponta temp para novo
        temp.prox = novo

    def tamanho(self):
        """Retorna o número de elementos da lista"""
        p = self.head
        n = 0
        while p is not None:
            n += 1
            p = p.prox
        return n

    def pesquisa(self, valor):
        """Retorna a True se o elemento existe e False caso contrário"""
        # Inicia na cabeça da lista
        temp = self.head
        achou = False
        # Percorre a lista até achar elemento u chegar no final
        while temp != None and not achou:
            # Se achar atual nó contém elemento, found == True
            if temp.dado == valor:
                achou = True
            else:
            # Se não, aponta para o sucessor
                temp = temp.prox
        return achou

    
    def remover(self, valor):
        """Remove um elemento da lista"""
        # Criamos variáveis temporais para percorrer a lista
        atual = self.head
        anterior = None

        # criamos uma variável de controle
        achou = False
        # procura o elemento a remover
        while not achou:
            if atual.dado == valor:
                achou = True
            else:
                anterior = atual
                atual = atual.prox
        # Se o elemento a ser removido for o primeiro
        if anterior == None:
            self.head = atual.prox
        else: #caso não seja o primeiro
            anterior.prox = atual.prox
        #remove o no atual
        atual.prox = None
        
    def exibir(self):
        """"Exibe os elementos da lista encadeada"""
        atual = self.head
        elementos = []
        while atual is not None:
            elementos.append(atual.dado)
            atual = atual.prox
        return elementos
    
    def insere(self, pos, valor):
            """Insere um elemento na posição desejada"""
            if pos < 0 or pos > self.n:
                raise IndexError("Posição inválida")
            
            # Criamos um novo Nó            
            novo = No(valor)
            
            # Insere no inicio
            if pos == 0:  
                novo.prox = self.head
                self.head = novo
            else:
                # percorre a lista até a posição pos-1
                atual = self.head
                for _ in range(pos-1):
                    atual = atual.prox
                # Insere o novo nó na posição desejada
                novo.prox = atual.prox
                atual.prox = novo
    
            self.n += 1

    def remove(self, pos):
        """Remove remover um elemento de uma determinada posição, desde que seja válida (0 <= pos < n)"""
        if pos < 0 or pos >= self.n:
            raise IndexError("Posição inválida")

        if pos == 0:
            removido = self.head
            self.head = self.head.prox
        else:
            anterior = self.head
            for _ in range(pos - 1):
                anterior = anterior.prox
            removido = anterior.prox
            anterior.prox = removido.prox

        self.n -= 1
        return removido.dado

def teste():
    """Função de teste"""

    # Criar lista
    lista = ListaEncadeada()
    print("Lista criada. Está vazia?", lista.vazia())
    print("Complexidade: vazia() = O(1), tamanho (n) = O(1)\n")

    # Testar inserções no final 
    print("Inserindo no final = O(n)")
    for i in [10, 20, 30]:
        lista.insere_fim(i)
        print(f"Depois de inserir {i}: {lista.exibir()}")
    print()

    # Testar inserção no início 
    print("Inserindo no início = O(1)")
    lista.insere(0, 5)
    print(lista.exibir(), "\n")

    # Testar inserção no meio
    print("Inserindo 15 na posição 2 = O(n)")
    lista.insere(2, 15)
    print(lista.exibir(), "\n")

    # Testar get
    print("Pegar elemento na posição 2 = O(n):", lista.get(2))
    print("Pegae elemento na posição 0 = O(1):", lista.get(0))
    print()

    # Testar pesquisa
    print("Posição 20? O(n):", lista.pesquisa(20))
    print("Pesquisa elemento 99 (não existe) = O(n):", lista.pesquisa(99), "\n")

    # Testar remoção de posição no meio
    print("Removendo posição 2  = O(n):", lista.remove_pos(2))
    print(lista.exibir(), "\n")

    # Testar remoção do início 
    print("Removendo início = O(1):", lista.remove_pos(0))
    print(lista.exibir(), "\n")

    # Testar remoção do final 
    print("Removendo último = O(n):", lista.remove_pos(lista.n - 1))
    print(lista.exibir(), "\n")

    # Testar remoção por valor
    print("Inserindo novamente 40 no fim e 50 no fim")
    lista.insere_fim(40)
    lista.insere_fim(50)
    print(lista.exibir())

    print("Removendo valor 40 = O(n)")
    lista.remover(40)
    print(lista.exibir(), "\n")

    # Testar esvaziar a lista
    print("Removendo todos elementos para esvaziar a lista = O(n)")
    while not lista.vazia():
        removido = lista.remove_pos(0)
        print("Removeu:", removido, "→ Lista agora:", lista.exibir())

    print("\nTeste concluído.")

if __name__ == "__main__":
    teste()   

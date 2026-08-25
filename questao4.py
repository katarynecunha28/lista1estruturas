"""
questao4.py
Questão 4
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
    
    def insere_todos(self, lista,pos):
            """Insere todos os elementos de uma lista em outra na posição pos"""
            if pos < 0 or pos > self.n:
                raise IndexError("Posição inválida")
            
            if lista.vazia():
                return  # nada a inserir
    
            p = lista.head  # <- percorrer a lista correta
            while p:
                self.insere(pos, p.dado)  # usa o método insere já implementado
                pos += 1
                p = p.prox

    def intersecao(self, outra_lista):
        """Retorna uma nova lista contendo os elementos comuns sem duplicatas na saída"""
        resultado = ListaEncadeada()
        p1 = self.head

        while p1 is not None:
            # Se o elemento está na outra lista e ainda não foi adicionado no resultado
            if outra_lista.pesquisa(p1.dado) and not resultado.pesquisa(p1.dado):
                resultado.insere_fim(p1.dado)
            p1 = p1.prox

        return resultado

    def ordena(self):
        """Ordena os elementos da lista encadeada usando Bubble Sort"""
        if self.n <= 1:
            return

        trocou = True
        while trocou:
            trocou = False
            atual = self.head
            while atual.prox is not None:
                if atual.dado > atual.prox.dado:
                    # Troca os dados entre os nós
                    atual.dado, atual.prox.dado = atual.prox.dado, atual.dado
                    trocou = True
                atual = atual.prox


def teste():

    """Função de teste """

    # Criar lista e operações básicas 
    lista = ListaEncadeada()
    print("Lista criada. vazia() = O(1):", lista.vazia())
    print("cheia() = O(1):", lista.cheia())
    print("tamanho() = O(n):", lista.tamanho(), "\n")

    # Inserção no início e no fim
    print("insere_inicio() = O(1)")
    lista.insere_inicio(10)
    lista.insere_inicio(5)
    print("Lista após insercao no inicio:", lista.exibir())

    print("\ninsere_fim() = O(n)")
    lista.insere_fim(30)
    lista.insere_fim(40)
    print("Lista após insercao no fim:", lista.exibir())

    # Inserção e remoção por posição
    print("\ninsere(pos, valor) = O(n)")
    lista.insere(2, 20)  # insere 20 na posição 2
    print("Lista após insere:", lista.exibir())

    print("Elemento na posição 2: O(n)", lista.get(2))

    print("Posição  20? O(n)", lista.pesquisa(20))
    print("Pesquisa elemento 99 (não existe) = O(n)", lista.pesquisa(99))

    #Testar pesquisa O(n)
    print("Elemento removido da pos 2:", lista.remove(2))
    print("Lista após remove:", lista.exibir())

    # Ordenação = O(n^2)
    l1 = ListaEncadeada()
    l1.insere_fim(8)
    l1.insere_fim(3)
    l1.insere_fim(5)
    l1.insere_fim(1)
    l1.insere_fim(4)
    print("\nLista desordenada:", l1.exibir())
    l1.ordena()
    print("Lista ordenada:", l1.exibir())

    # Inserir todos = O(n^2)
    l2 = ListaEncadeada()
    l2.insere_fim(100)
    l2.insere_fim(200)
    print("\nInserindo [100, 200] na pos 1 de:", l1.exibir())
    l1.insere_todos(l2, 1)
    print("Resultado:", l1.exibir())

    # Teste 3: Interseção entre duas listas (intersecao) -> O(n^2)
    a = ListaEncadeada()
    a.insere_fim(1)
    a.insere_fim(2)
    a.insere_fim(3)
    a.insere_fim(4)

    b = ListaEncadeada()
    b.insere_fim(3)
    b.insere_fim(4)
    b.insere_fim(5)
    b.insere_fim(6)

    print("\nLista A:", a.exibir())
    print("Lista B:", b.exibir())
    comuns = a.intersecao(b)
    print("Elementos em ambas:", comuns.exibir())
    print("\nTeste concluído.")


if __name__ == "__main__":
    teste()

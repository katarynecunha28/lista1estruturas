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
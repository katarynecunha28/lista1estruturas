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



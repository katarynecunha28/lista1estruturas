"""
questao5.py
Questão 5
Kataryne Ferreira Cunha de Almeida - 201920612911

"""

class No:
    def __init__(self, coef, exp):
        self.coef = coef # coeficiente
        self.exp = exp # expoente
        self.prox = None

class Polinomio_lista_encadeada:
    def __init__(self):
        """Criar lista de polinômio vazio"""
        self.head = None
        self.n = 0
    
    def vazia(self):
        """Verifica se a lista de polinômio está vazia"""
        return self.head is None
    
    def cheia(self):
        """Limitado pela capacidade da memóiria"""
        try:
            _ = No(0,0)
            return False
        except MemoryError:
            return True
        
    def insere_termo(self, coef, exp):
        """Insere um termo no polinômio na ordem decrescente dos expoentes"""
        # cria um novo nó
        novo = No(coef, exp)

        if self.head is None or self.head.exp < exp:
            # Inserir no início
            novo.prox = self.head
            self.head = novo
        else:
            # Inserir em posição correta
            atual = self.head
            while atual.prox is not None and atual.prox.exp >= exp:
                atual = atual.prox
            if atual.exp == exp:
                # Se o expoente já existe, soma os coeficientes
                atual.coef += coef
                if atual.coef == 0:
                    # Remover o termo se o coeficiente for zero
                    self.remove_termo(exp)

            else:
                # Inserir novo termo
                novo.prox = atual.prox
                atual.prox = novo
        self.n += 1

    def __str__(self):
        """Representação em string do polinômio"""
        termos = []
        atual = self.head
        while atual:
            coef = atual.coef
            exp = atual.exp

            if coef == 0:
                atual = atual.prox
                continue

            # Formata o termo
            if exp == 0:
                termo = f"{coef}"  # x^0 só mostra coef
            elif exp == 1:
                termo = f"{'' if coef == 1 else coef}x"  # x^1 mostra x ou coefx
            else:
                termo = f"{'' if coef == 1 else coef}x^{exp}"  # coef==1 -> só mostra x^exp

            termos.append(termo)
            atual = atual.prox

        return " + ".join(termos) if termos else "0"
    
    def soma (self, outro):
        """Soma dois polinômios e retorna um novo polinômio"""
        resultado = Polinomio_lista_encadeada()
        atual1 = self.head
        atual2 = outro.head

        while atual1 is not None and atual2 is not None:
            if atual1.exp > atual2.exp:
                resultado.insere_termo(atual1.coef, atual1.exp)
                atual1 = atual1.prox
            elif atual1.exp < atual2.exp:
                resultado.insere_termo(atual2.coef, atual2.exp)
                atual2 = atual2.prox
            else:
                soma_coef = atual1.coef + atual2.coef
                if soma_coef != 0:
                    resultado.insere_termo(soma_coef, atual1.exp)
                atual1 = atual1.prox
                atual2 = atual2.prox

        while atual1 is not None:
            resultado.insere_termo(atual1.coef, atual1.exp)
            atual1 = atual1.prox

        while atual2 is not None:
            resultado.insere_termo(atual2.coef, atual2.exp)
            atual2 = atual2.prox

        return resultado
    
    
def teste():
    """Função de teste da classe Polinomio_lista_encadeada"""

    print("*Teste da classe Polinomio_lista_encadeada*")

    # Cria polinômio 1: 9x^3 - 5x^2 + 4x + 10
    poly1 = Polinomio_lista_encadeada()
    poly1.insere_termo(9, 3)
    poly1.insere_termo(-5, 2)
    poly1.insere_termo(4, 1)
    poly1.insere_termo(10, 0)
    print("Polinômio 1:", poly1)

    # Cria polinômio 2: 6x^3 + 3x^2 -4x -3 
    poly2 = Polinomio_lista_encadeada()
    poly2.insere_termo(6, 3)
    poly2.insere_termo(3, 2)
    poly2.insere_termo(-4, 1)
    poly2.insere_termo(-3, 0)
    print("Polinômio 2:", poly2)

    # Testar soma
    poly3 = poly1.soma(poly2)
    print("Soma dos polinômios:", poly3)


if __name__ == "__main__":
    teste() 

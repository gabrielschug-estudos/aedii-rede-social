# padrão aedlib 2.6

class MonteSocial:
    """[SOCIAL-26] Implementação de Max-Heap binária sobre array para o ranking Top-K."""
    def __init__(self):
        """[SOCIAL-26] Inicializa o heap vazio."""
        self.heap = []

    def social_vazio(self):
        """[SOCIAL-26] Verifica se o heap está vazio."""
        return len(self.heap) == 0

    def social_tamanho(self):
        """[SOCIAL-26] Retorna o tamanho do heap."""
        return len(self.heap)

    def social_inserir(self, elemento):
        """[SOCIAL-26] Insere um elemento (conexoes,username) e executa o sift-up."""
        self.heap.append(elemento)
        self._social_sift_up(len(self.heap) - 1)

    def social_extrair(self):
        """[SOCIAL-26] Remove e retorna a raiz e executa o sift-down."""
        if self.social_vazio():
            return None
        raiz = self.heap[0]
        ultimo = self.heap.pop()
        if not self.social_vazio():
            self.heap[0] = ultimo
            self._social_sift_down(0)
        return raiz


    # Funções auxiliares para manter a propriedade de heap
    def _social_sift_up(self, indice):
        """[SOCIAL-26] Auxiliar: Sobe o elemento no indice até a posição correta."""
        while indice > 0:
            pai = (indice - 1) // 2
            if self.heap[indice][0] > self.heap[pai][0]:  # Compara conexoes
                self.heap[indice], self.heap[pai] = self.heap[pai], self.heap[indice]
                indice = pai
            else:
                break

    def _social_sift_down(self, indice):
        """[SOCIAL-26] Auxiliar: Desce o elemento no índice até a posição correta."""
        tamanho = len(self.heap)
        maior = indice
        
        while True:
            esquerda = 2 * indice + 1
            direita = 2 * indice + 2

            if esquerda < tamanho and self.heap[esquerda][0] > self.heap[maior][0]:
                maior = esquerda
            if direita < tamanho and self.heap[direita][0] > self.heap[maior][0]:
                maior = direita

            if maior != indice:
                self.heap[indice], self.heap[maior] = self.heap[maior], self.heap[indice]
                indice = maior
            else:
                break

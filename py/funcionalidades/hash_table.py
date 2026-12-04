# padrão aedlib 2.6

class No:
  """[SOCIAL-26] Nó da lista encadeada para tratamento de colisões."""
  def __init__(self, chave, valor):
    self.chave = chave # @...
    self.valor = valor # dados
    self.proximo = None # aponta pro proximo nó na lista encadeada

def djb2_hash(string):
    """[SOCIAL-26] Função de hash djb2 para strings."""
    hash_val = 5381
    for char in string:
        hash_val = ((hash_val << 5) + hash_val) + ord(char)
    return hash_val

class TabelaDispersaSocial:
  """[SOCIAL-26] Tabela hash com encadeamento por lista encadeada"""

  def __init__(self, tamanho=2003):
    self.tamanho = tamanho
    self.tabela = [None] * tamanho

  def social_funcao_hash(self, chave):
    """[SOCIAL-26] Função de hash para strings usando djb2."""
    return djb2_hash(chave) % self.tamanho

  def social_inserir(self, chave, valor):
    """[SOCIAL-26] Insere ou atualiza o par chave-valor na tabela hash"""
    indice = self.social_funcao_hash(chave)
    atual = self.tabela[indice]

    # SE: usuário já existe ENTÃO: atualiza o valor
    while atual is not None:
      if atual.chave == chave:
        atual.valor = valor
        return
      atual = atual.proximo

    # SENÃO: usuário não existe ENTÃO: cria um novo nó e adiciona na lista encadeada
    novo_no = No(chave, valor)
    novo_no.proximo = self.tabela[indice]
    self.tabela[indice] = novo_no
  
  def social_buscar(self, chave):
    """[SOCIAL-26] Busca um valor na tabela hash pelo índice."""
    indice = self.social_funcao_hash(chave)      # Calcula o indice da tabela hash pra chave
    atual = self.tabela[indice]           
    while atual is not None:              
      if atual.chave == chave:            
        return atual.valor
      atual = atual.proximo
    return None
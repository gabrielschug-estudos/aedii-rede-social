# padrão aedlib 2.6

from funcionalidades.tabela_dispersa import TabelaDispersaSocial

class GrafoSocial:
  """[SOCIAL-26] Grafo direcionado de conexões, reutilizando a Tabela Dispersa Social."""

  def __init__(self, tamanho=2003):
    self.adjacencia = TabelaDispersaSocial(tamanho)
    
    
  def social_adicional_aresta(self, origem, destino):
    """[SOCIAL-26] Adiciona uma aresta direcionada do vértice 'origem' para o vértice 'destino'."""
    # SE: origem não existe na tabela ENTÃO: cria uma lista com o destino
    if self.adjacencia.social_buscar(origem) is None:
      self.adjacencia.social_inserir(origem, [destino])
    
    # SE: existe ENTÃO: adiciona o destino à lista existente
    else:
      destinos = self.adjacencia.social_buscar(origem)
      destinos.append(destino)
      self.adjacencia.social_inserir(origem, destinos)

  def social_buscar_destinos(self, usuario):
    """[SOCIAL-26] Retorna a lista de destinos para o vértice 'origem' (usuários que o usuário segue)."""
    self.adjacencia.social_buscar(usuario)
    if self.adjacencia.social_buscar(usuario) is None:
      return []
    else:
      return self.adjacencia.social_buscar(usuario) 

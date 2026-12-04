# padrão aedlib 2.6

from funcionalidades.tabela_dispersa import TabelaDispersaSocial

class GrafoSocial:
  """[SOCIAL-26] Grafo direcionado de conexões, reutilizando a Tabela Dispersa Social."""

  def __init__(self, tamanho=2003):
    """[SOCIAL-26] Inicializa a lista de adjacência do grafo."""
    self.adjacencia = TabelaDispersaSocial(tamanho)

    
    
  def social_adicionar_aresta(self, origem, destino):
    """[SOCIAL-26] Adiciona aresta direcionada 'origem' -> 'destino'."""
    # 1. Busca a lista atual de vizinhos de 'origem' na TabelaDispersaSocial
    vizinhos = self.adjacencia.social_buscar(origem)

    # 2. SE 'origem' não tem lista na tabela ENTÃO cria uma nova
    if vizinhos is None:
      vizinhos = []
      self.adjacencia.social_inserir(origem, vizinhos)

    # 3. Adiciona 'destino' à lista de vizinhos de 'origem'
    vizinhos.append(destino)


  def social_obter_vizinhos(self, usuario):
    """[SOCIAL-26] Retorna a lista de usuarios seguidos pelo usuario informado."""
    vizinhos = self.adjacencia.social_buscar(usuario)
    if vizinhos is None:
      return []
    return vizinhos
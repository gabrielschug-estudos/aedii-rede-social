# padrão aedlib 2.6

from estruturas.heap import MonteSocial


def social_top_seguidos(usuarios, tabela_usuarios, k):
  """[SOCIAL-26] Retorna os k usuários com mais seguidores."""
  if k <= 0:
    return []

  # 1. Inserção da Heap
  heap = MonteSocial()

  """
  Para cada usuario, obtemos o usernam e os dados do usuário na tabela. Se tiver dados, obtemos o total de seguidores e o nome do usuário. Inserimos uma tupla(total_seguidores, username, nome) na heap para que ela seja ordenada pelo total de seguidores.
  """
  for usuario in usuarios:
    username = usuario[1]
    dados_usuario = tabela_usuarios.social_buscar(username)
    if dados_usuario:
      total_seguidores = dados_usuario["total_seguidores"]
      nome = dados_usuario["nome"]
      # Tupla (total_seguidores, username, nome) para o heap ordenado por total_seguidores
      heap.social_inserir((total_seguidores, username, nome))

  # 2. Extração dos k maiores
  # 3. Caso de Borda (k maior que o total)
  """
  Criamos uma lista de elementos vazia e um contador inicializado em 0.
  Enquanto o contador for menor que k e a heap não estiver vazia: extraimos o elemento que é a tupla (total_seguidores, username, nome) da heap e adicionamos um dicionário com as chaves "total_seguidores", "username" e "nome" na lista de elementos. Incrementamos o contador em 1
  """
  elementos = []
  contador = 0
  while contador < k and not heap.social_vazio():
      total_seguidores, username, nome = heap.social_extrair()
      elementos.append({
          "total_seguidores": total_seguidores,
          "username": username,
          "nome": nome
      })
      contador += 1
  return elementos

def social_top_curtidos(posts, id_para_usuario, k):
  """[SOCIAL-28] Retorna os k posts com mais curtidas."""

  """
  Iniciamos retornando uma lista vazia se k for menor ou igual a 0. 
  Criamos uma instância de MonteSocial.
  Para cada post, obtemos os dados necessários. Usamos o dicionário id_para_usuario para obter o username do autor a partir do id. 
  Inserimos uma tupla (curtidas, data, post_id, username_autor, texto) na heap para que ela seja ordenada por curtidas. 
  Em seguida, extraímos até k elementos da heap e adicionamos um dicionário com as chaves "curtidas", "username_autor", "data", "texto" e "post_id" na lista de elementos. Retornamos a lista de elementos.

  """
  if k <= 0:
    return []

  heap = MonteSocial()

  for post in posts:
    post_id = post[0]
    autor_id = post[1]
    data = post[2]
    curtidas = int(post[3])
    texto = post[4]
    username_autor = id_para_usuario.get(autor_id)
    heap.social_inserir((curtidas, data, post_id, username_autor, texto))

  elementos = []
  contador = 0
  while contador < k and not heap.social_vazio():
      curtidas, data, post_id, username_autor, texto = heap.social_extrair()
      elementos.append({
          "curtidas": curtidas,
          "username_autor": username_autor,
          "data": data,
          "texto": texto,
          "post_id": post_id
      })
      contador += 1
  return elementos

  
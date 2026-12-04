# padrão aedlib 2.6

from estruturas.hash_table import TabelaDispersaSocial
from estruturas.grafo import GrafoSocial
from estruturas.heap import MonteSocial

def social_sugerir(grafo, usuario, k):
    """[SOCIAL-26] Sugere até k usuários para o usuário seguir, com base em amigos de amigos."""

    # 1. Obter amigos diretos
    amigos_diretos = grafo.social_obter_amigos(usuario)

    # Se o usuário não segue ninguém, não há sugestões possíveis
    if not amigos_diretos:
        return []

    # 2. Criar TabelaHash temporária para contar conexões de amigos de amigos
    tabela_contagem = TabelaDispersaSocial(tamanho=2 * len(grafo.social_obter_vertices()))

    # 3. Contar amigos de amigos
    for amigo in amigos_diretos:
        amigos_do_amigo = grafo.social_obter_vizinhos(amigo)
        for amigo_do_amigo in amigos_do_amigo:
            # Filtro: Dispensa o proprio usuário e amigos diretos
            if amigo_do_amigo != usuario and amigo_do_amigo not in amigos_diretos:
                # Incrementa a contagem da TabelaHash temporária
                contagem_atual = tabela_contagem.social_buscar(amigo_do_amigo)
                if contagem_atual is None:
                    tabela_contagem.social_inserir(amigo_do_amigo, 1)
                else:
                    tabela_contagem.social_inserir(amigo_do_amigo, contagem_atual + 1)

    # 4 . Ranquear usuando Heap(MonteSocial)
    heap = MonteSocial()
    for balde in tabela_contagem.tabela:
        atual = balde
        while atual is not None:
            usuario_sugerido = atual.chave
            contagem = atual.valor
            # Tupla (conexao, usuario) para ordenar primeiro por conexões e depois por nome
            heap.social_inserir(contagem, usuario_sugerido)
            atual = atual.proximo

    # 5. Extrair até o k elementos da Heap
    sugestoes = []
    count = 0
    while count < k and not heap.social_esta_vazio():
        conexao, usuario_sugerido = heap.social_remover()
        sugestoes.append((usuario_sugerido, conexao))
        count += 1
    return sugestoes

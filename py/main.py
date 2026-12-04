"""
Atividade Final - AED II - Rede Social
Ponto de partida em Python. Leia o README.md na raiz do repositório.

Este arquivo apenas carrega os dados. Todo o resto é com você:
crie suas próprias estruturas (hash, AVL, heap, grafo, ordenação)
em quantos arquivos quiser dentro desta pasta.
"""
#=====< 0. IMPORTAÇÕES >==================================================================
import aedlib  # biblioteca base do projeto (obrigatória - não remova)
import json
import sys
from funcionalidades.hash_table import TabelaDispersaSocial
from funcionalidades.ajuda import social_exibir_ajuda


#=====< 1. FUNÇÃO PRINCIPAL >=============================================================
def main():
    #=====< 1.1 Carega os dados >=========================================================
    usuarios, seguidores, posts = aedlib.social_carregar_dados()

    print(f"Usuários carregados:  {len(usuarios)}")
    print(f"Conexões carregadas:  {len(seguidores)}")
    print(f"Posts carregados:     {len(posts)}\n")

    #=====< 1.2 Cria a tabela hash e preenche com os dados >==============================
    
    # Instancia a tabela hash
    tabela_usuarios = TabelaDispersaSocial()
    id_para_usuario = {}
    
    # Preenche a tabela com os dados dos usuários
    for usuario in usuarios:
        user_id, username, nome, data_cadastro = usuario

        # Registra o mapeamento de ID para username
        id_para_usuario[user_id] = username

        # Monta formato de dados para armazenar na tabela
        dados_usuario = {
            "id": user_id,
            "username": username,
            "nome": nome,
            "data_cadastro": data_cadastro,
            "total_seguindo": 0,
            "total_seguidores": 0,
            "total_posts": 0,
        }
        
        # Insere o usuário na tabela hash
        tabela_usuarios.social_inserir(username, dados_usuario)
    
    # Processa seguidores e seguindo
    for conexao in seguidores:
        seguidor_id, seguido_id = conexao


        # Troca ID pelo username correspondente
        username_seguidor = id_para_usuario[seguidor_id]
        username_seguido = id_para_usuario[seguido_id]

        # Incrementa total_seguindo
        if username_seguidor:
            dados_seguidor = tabela_usuarios.social_buscar(username_seguidor)
            if dados_seguidor:
                dados_seguidor["total_seguindo"] += 1
                
        # Incrementa total_seguidores
        if username_seguido:
            dados_seguido = tabela_usuarios.social_buscar(username_seguido)
            if dados_seguido:
                dados_seguido["total_seguidores"] += 1

    # Processa posts
    for post in posts:
        # autor_id é o segundo elemento da lista do post
        autor_id = post[1]
        # Troca ID pelo username correspondente
        username_autor = id_para_usuario[autor_id]
        # Incrementa total_posts
        if username_autor:
            dados_autor = tabela_usuarios.social_buscar(username_autor)
            if dados_autor:
                dados_autor["total_posts"] += 1


    #=====< 1.3 Exemplo de busca na tabela hash >=========================================
    
    # Identifica o comando e se deve ter saida em JSON
    comando = sys.argv[1]
    saida_json = "--json" in sys.argv
    
    
    if comando == "ajuda":
        social_exibir_ajuda()
        sys.exit(0)

    elif comando == "buscar":
        if len(sys.argv) < 3: # Verifica se há @usuário
            print("Erro: Informe o nome do usuário. Uso: python py/main.py buscar"
            " @usuario [--json]", file=sys.stderr)
            sys.exit(1)
        
        chave_busca = sys.argv[2]
        resultado_busca = tabela_usuarios.social_buscar(chave_busca)
        if resultado_busca:
            if saida_json:
                print(json.dumps(resultado_busca, indent=4))
            else:
                print(f"\n✅ Usuário encontrado: {chave_busca}")
                print(f"  • Nome: {resultado_busca['nome']}")
                print(f"  • Data de Cadastro: {resultado_busca['data_cadastro']}")
                print(f"  • Seguindo: {resultado_busca['total_seguindo']}")
                print(f"  • Seguidores: {resultado_busca['total_seguidores']}")
                print(f"  • Posts: {resultado_busca['total_posts']}")
                sys.exit(0)
        else:
            # Erro SE não existe este @usuario na tabela hash
            if saida_json:
                print(json.dumps({"erro": f"Usuário '{chave_busca}' não encontrado."}, indent=4), file=sys.stderr)
            else:
                print(f"\n❌ Usuario '{chave_busca}' nao encontrado.", file=sys.stderr)
            sys.exit(1)

if __name__ == "__main__":
    main()
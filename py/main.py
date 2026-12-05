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

from estruturas.hash_table import TabelaDispersaSocial
from estruturas.grafo import GrafoSocial

from comandos.ajuda import social_exibir_ajuda
from comandos.sugerir import MonteSocial, social_sugerir
from comandos.top import social_top_seguidos, social_top_curtidos

#=====< 1. FUNÇÃO PRINCIPAL >=============================================================
def main():

    #=====> Validação de argumentos antes de carregar os dados
    if len(sys.argv) < 2:
        social_exibir_ajuda()
        return

    comando = sys.argv[1]
    saida_json = "--json" in sys.argv


    #=====> 1.1 Carega os dados 
    usuarios, seguidores, posts = aedlib.social_carregar_dados()

    print(f"Usuários carregados:  {len(usuarios)}")
    print(f"Conexões carregadas:  {len(seguidores)}")
    print(f"Posts carregados:     {len(posts)}\n")

    # Cria as estruturas de dados
    
    # Instancias
    tabela_usuarios = TabelaDispersaSocial()        # tabela hash
    grafo = GrafoSocial()                           # grafo direcionado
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

        # Adiciona a aresta no GRAFO
        if username_seguidor and username_seguido:
            grafo.social_adicionar_aresta(username_seguidor, username_seguido)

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


    #=====> Executa o comando solicitado
    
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
                print(json.dumps(resultado_busca, indent=4), file=sys.stdout)
                sys.exit(0)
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

    
    elif comando == "sugerir":
        if len(sys.argv) < 4: # Verifica se há @usuário e k
            print("Erro. Informe o nome do usuário e o número de sugestões. Uso: python py/main.py sugerir @usuario <k> [--json]", file=sys.stderr)
            sys.exit(1)

        usuario = sys.argv[2]
        str_k = sys.argv[3]

        # Trata se inverter a ordem dos argumentos
        if usuario == "--json" or str_k == "--json":
            print("Erro. Informe o @usuario e o número de sugestões. Uso: python py/main.py sugerir @usuario <k> [--json]", file=sys.stderr)
            sys.exit(1)

        # Validação do parametro k, que deve ser inteiro
        try:
            k = int(str_k)
            if k <= 0:
                raise ValueError
        except ValueError:
            print(
                "Erro: o parâmetro <k> deve ser um número inteiro positivo. Uso: python py/main.py sugerir @usuario <k> [--json]",
                file=sys.stderr
            )
            sys.exit(1)

        # Validação usuário inexistente
        if tabela_usuarios.social_buscar(usuario) is None:
            if saida_json:
                print(json.dumps({"erro": f"Usuário '{usuario}' não encontrado."}, indent=4), file=sys.stderr)
            else:
                print(f"Erro: ❌ Usuário '{usuario}' não encontrado.", file=sys.stderr)
            sys.exit(1)

        # Execução do algoritmo de sugestão (grafo + heap)
        sugestoes = social_sugerir(grafo, usuario, k)

        # Formatação da saída
        if saida_json:
            print(json.dumps(sugestoes, indent=4, ensure_ascii=False), file=sys.stdout)
            sys.exit(0)
        else:
            print(f"\nSugestões de amigos para {usuario} (Top-{k}):")
            if not sugestoes:
                print("  Nenhuma sugestão encontrada.")
            else:
                for s in sugestoes:
                    print(f"  • {s['usuario_sugerido']:<0} | Conexões em comum: {s['conexao']}")
                sys.exit(0)
        
    elif comando == "top-seguidos":
        if len(sys.argv) < 3:
            print("Erro. Informe o número de usuários a serem listados. Uso: python py/main.py top-seguidos <k> [--json]", file=sys.stderr)
            sys.exit(1)
        
        str_k = sys.argv[2]

        if str_k == "--json":
            print("Erro. Informe o número de usuários a serem listados. Uso: python py/main.py top-seguidos <k> [--json]", file=sys.stderr)
            sys.exit(1)
        
        try:
            k = int(str_k)
            if k <= 0:
                raise ValueError
        except ValueError:
            print(
                "Erro: o parâmetro <k> deve ser um número inteiro positivo. Uso: python py/main.py top-seguidos <k> [--json]",
                file=sys.stderr
            )
            sys.exit(1)
        
        resultado = social_top_seguidos(usuarios, tabela_usuarios, k)
        if saida_json:
            print(json.dumps(resultado, indent=4, ensure_ascii=False), file=sys.stdout)
            sys.exit(0)
        else:
            print(f"\nTop-{k} usuários com mais seguidores:")
            if not resultado:
                print("  Nenhum usuário encontrado.")
            else:
                for r in resultado:
                    print(f"  • {r['username']:<20} | Seguidores: {r['total_seguidores']:>3} | Nome: {r['nome']}")
            sys.exit(0)

    elif comando == "top-curtidos":
        if len(sys.argv) < 3:
            print("Erro. Informe o número de posts a serem listados. Uso: python py/main.py top-curtidos <k> [--json]", file=sys.stderr)
            sys.exit(1)
        
        str_k = sys.argv[2]

        if str_k == "--json":
            print("Erro. Informe o número de posts a serem listados. Uso: python py/main.py top-curtidos <k> [--json]", file=sys.stderr)
            sys.exit(1)
        
        try:
            k = int(str_k)
            if k <= 0:
                raise ValueError
        except ValueError:
            print(
                "Erro: o parâmetro <k> deve ser um número inteiro positivo. Uso: python py/main.py top-curtidos <k> [--json]",
                file=sys.stderr
            )
            sys.exit(1)
        
        resultado = social_top_curtidos(posts, id_para_usuario, k)
        if saida_json:
            print(json.dumps(resultado, indent=4, ensure_ascii=False), file=sys.stdout)
            sys.exit(0)
        else:
            print(f"\nTop-{k} posts com mais curtidas:")
            if not resultado:
                print("  Nenhum post encontrado.")
            else:
                for i, r in enumerate(resultado):
                    print(f"  • {i+1:>2}. {r['curtidas']:<4} | Autor: {r['username_autor']:<20} | Data: {r['data']:<10} | ID:{r['post_id']:<5}: {r['texto']} ")
            sys.exit(0)


if __name__ == "__main__":
    main()
































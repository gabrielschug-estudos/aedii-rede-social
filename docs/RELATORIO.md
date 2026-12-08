python py/main.py top-seguidos 0# Relatório

## O que foi feito

#### 3.1 BUSCAR (Hash Table)

- Implementei o comando `buscar <@usuario>` com opção para saída em `--json` ou em texto e comando `ajuda`
  - **Tabela Hash** (`TabelaDispersaSocial`) utilizando **lista encadeada** (`No`) e **função hash** atraves do algoritmo `djb2`.
  - Para contagens criei um novo dicionário `id_para_usuario` para contabilizar `seguidores`, `seguindo`e`posts`.

#### 3.2 SUGERIR (Grafo + Heap)

- Implementei o comando `sugerir <@usuario> <k> [--json]` para recomendar até k usuários amigos de amigos (grafo distância 2).
  - Classe `GrafoSocial` que é um grafo direcionado com lista de adjacência sobre a `TabelaDispersaSocial`.
  - Classe `MonteSocial` (Max-Heap) binária em array com `sift-up`e `sift-down`
  - Módulo `social_sugerir` para fazer todo o processo de sugestão (travessia em 2 camadas, filtro e Top-K)

#### 3.3

#### 3.4

#### 3.5

- Implementei os comandos `top-seguidos <k> [--json]` e `top-curtidos <k> [--json]` para ranquear os `k` usuários com mais seguidores e posts com mais curtidas.
  - Reutilizei a `TabelaDispersaSocial` e a `MonteSocial`.

## Como foi feito

#### py/main.py

- [ ] Entrada do programa.
- [ ] Carrega os dados (`aedlib.social\_carregar\_dados()`).
- [ ] Cria dicionário `id_para_usuario`
- [ ] Alimenta a tabela hash com contagens
- [ ] Faz parse de argumentos da `sys.argv`
- [ ] Emite mensagens de erro em `sys.stderr` com `sys.exit(1)`
- [ ] Popula o `GrafoSocial` com 15k arestas de `seguidores.csv`
- [ ] Valida parâmetros de entrada da CLI

#### py/estruturas/hash_table.py

- Contém classes `No`, `TabelaDispersaSocial`e algoritmo `djb2

#### py/estruturas/grafo.py

- Contém a classe `GrafoSocial`. Ela utiliza a `TabelaDispersaSocial` pra mapear cada @usuário à uma lista simples de pessoas seguidas.

#### py/estruturas/heap.py

- Contém a classe `MonteSocial`. Ela implementa uma Max-Heap sobre um array simples com cálculos de índices pai/filho

#### py/comandos/sugerir.py

- Contém a função `social_sugerir`. Ela realiza a busca em 2 camadas, filtra candidatos inválidos, contabiliza frequencias em uma tabela hash temporária e extrai os K primeiros elementos do Heap.

#### py/comandos/top.py

- Este módulo contém as funções `social_top_seguidos` e `social_top_curtidos`. Ambos instanciam a `MonteSocial()` para inserir tuplas ordenadas por chave de prioridade e critérios dedesempate. e realizam até `k` extrações da raíz.

#### py/funcionalidades/ajuda.py

- Criei este módulo contendo `social_exibir_ajuda()` para melhor organizar a `main.py`.
- Contém documentação de usos dos comandos.

## Escolhas tomadas e Motivo

#### 3.1 BUSCAR (hash)

- **Função hash**: Escolhi o algoritmo `djb2` por ser apresentar uma boa distribuição. É uma função que minimiza ocorrências de colisões entre anagramas, é simples e entrega performance para o este caso.
- **Tratamento de Colisões**: Utilizei listas encadeadas utilizando a classe `No`. Inserções são incluidas no início da lista.
- **Tamanho da Tabela**: 2003. Como há 2000 usuários cadastrado escolhi por ser o nº primo mais proximo do tamanho da tabela (evita numeros pares com padrões que tendem à gerar colisões), reduzinho colisões com o módulo(%).
- **Chave da tabela**: foi utilizada strings `@usuario`. Para buscar contagens crie dicionário auxiliar `id_para_usuario` para fazer comparação O(1) entre as tabelas.

#### 3.2 SUGERIR

- **Grafo**: reutilizei a `TabelaDispersaSocial` para associar cada @usuário com a lista de conexões em o(1).
- **Top-K com Max-Heap**: para inserir dados na Max-Heap, utilizou tuplas `(conexoes, @usuario)`. Ao inves de ordenação tradicional, a Max-Heap permite que o maior elemento fique na raiz e exige apenas K extrações de tempo O(logN).
- **Contagem Temporária de Distância 2**: utilizei istância temporária de `TabelaDispersaSocial` para acumular as frequencias de conexões dos usuários, garantindo verificação de duplicatas sem utilizar conjuntos nativo.

#### 3.5 TOP SEGUIDOS / TOP CURTIDOS

- Optei pela Heap de Máximo (`MonteSocial`), porque o maior elemento permanece sempre na raíz (indice 0). Por ambos os comandos pedirem a extração dos k maiores em ordem descrecente a Max-Heap entrega o proximo maior elemento diretamente a cada remoção. A lista já vem na ordem correta, descresente. O custo é O(k log N).
- Utilizei tupla na inserção de posts na Heap ordenando também por `post_id` que é único e garante que não haverá empate entre 2 posts com mesmo número de curtidas.

## Complexidade de cada comando e sua justificativa

#### Principal (main.py):

- Carga de dados: `O( Usuários(2k) + Seguidores(15k) + Posts(20k) )`. Cada inserção e contabilização ocorre em tempo constante O(1)

#### 3.1 BUSCAR <@usuario>:

- Tempo: `O(1)` em casos médios para calcular hash e encontrar o nó na lista encadeada, com a boa distruibuição do algoritmo `djb2`. No pior caso percorreria o total de usuários com O(n).

#### 3.2 SUGERIR <@usuario> <k>>:

- Tempo `O(distancia1 * distancia2 + TotalUsuarios log TotalUsuariosUsuario + K log TotalUsuariosUsuario)`: O trecho `Contar amigos de amigos` obtemos os amigos diretos (distancia 1) e para cada um destes percorremos seus amigos (distancia 2). Essa estrutura de repetição aninhada se limita à "vizinhança local" de raio 2 no grafo, similar a uma BFS de 2 níveis. Ela não percorre todo grafo (não é O(N^2)).
- A inserção e a remoção dos `amigos de amigos` na Heap leva tempo logarítmico para selecionar os K primeiros.
- Espaço Auxiliar: `O(TotalUsuarios)`: armazenou a tabela temporária e a Heap.

#### 3.5 TOP SEGUIDOS / TOP CURTIDOS

##### `top-seguidos <k>`:

- Tempo `O( Usuarios log Usuarios + k log Usuarios)`: onde Usuários = 2000 (total de usuários) e k é a quantidade solicitada.
- Espaço auxiliar: `O(U)`: armazenou tuplas na heap.

##### `top-curtidos <k>`:

- Tempo`O(Posts log Posts + k log Posts)`, onde Posts = 20.000 é o total e k é a quantidade solicitada.

* Espaço Auxiliar: `O(Posts)`: para armazenar as tuplas dos posts na Heap.

## Testes

| Funcionalidade                                    | Teste                                                              | Entrada                                                    | Saída                                                                                      |
| ------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Main                                              | Comando de Ajuda                                                   | `python py/main.py ajuda`                                  | Manual explicativo na CLI +`sys.exit(0)`                                                   |
| 3.1 Buscar                                        | Usuario existente, formato texto                                   | `python py/main.py buscar @andre_cardoso`                  | Com informações em`print(...)`                                                             |
| 3.1 Buscar                                        | Usuário existente, formato .json                                   | `python py/main.py buscar @andre_cardoso --json`           | Objeto`json.dumps(...)`                                                                    |
| 3.1 Buscar                                        | Usuário Inexistente                                                | `python py/main.py buscar @fanstama`                       | Mensagem: Usuário não encontrado com`sys.stderr` e `sys.exit(1)`                           |
| 3.1 Buscar                                        | Falta de Parâmetro Obrigatório                                     | `python py/main.py buscar`                                 | Mensagem de erro, exemplo e`sys.stderr`+ `sys.exit(1)`                                     |
| 3.2 Sugerir                                       | Padrão Saída Texto                                                 | `python py/main.py sugerir @andre\_cardoso 5`              | 5 candidatos distancia 2 ordenados pelo nº de conexões decrescente                         |
| 3.2 Sugerir                                       | Formatado em JSON                                                  | `python py/main.py sugerir @andre\_cardoso 5 --json`       | Lista JSON contendo`usuario` e `conexoes em comum`                                         |
| 3.2 Sugerir                                       | Caso de Borda: K > Candidatos                                      | `python py/main.py sugerir @andre\_cardoso 5000`           | Heap extraiu tudo e encerrou sem lançar erro                                               |
| 3.2 Sugerir                                       | Caso de Borda — Usuário Inexistente                                | `python py/main.py sugerir @usuario\_inexistente 5`        | Mensagem de erro + envio para`sys.stderr`+ saída com código 1                              |
| 3.2 Sugerir                                       | Caso de Borda — Usuário sem conexão                                | `python py/main.py sugerir @usuario\_sem\_amigos 5 --json` | Lista vazia [] em JSON e saída com código 0                                                |
| 3.5 TOP_SEGUIDOS / TOP_CURTIDOS (heap)3.5 Sugerir | Top-5 Usuários Mais Seguidos (Texto)Usuários Mais Seguidos (Texto) | `python py/main.py top-seguidos 5`                         | Lista dos 5 mais seguidos, em ordem decrescente                                            |
| 3.5 TOP_SEGUIDOS / TOP_CURTIDOS (heap)            | Top-5 Posts Mais Curtidos (Texto)                                  | `python py/main.py top-curtidos 5`                         | Lista dos 5 posts mais curtidos, em ordem decrescente                                      |
| 3.5 TOP_SEGUIDOS / TOP_CURTIDOS (heap)            | Saída Formatada em JSON                                            | `python py/main.py top-seguidos 5 --json`                  | Lista Json com`total_seguidores`, `username` e `nome`                                      |
| 3.5 TOP_SEGUIDOS / TOP_CURTIDOS (heap)            | Caso de Borda — k maior que o total (k = 5000)                     | `python py/main.py top-seguidos 5000`                      | Lista com 2.000 usuários (total)                                                           |
| 3.5 TOP_SEGUIDOS / TOP_CURTIDOS (heap             | Caso de Borda — Parâmetro inválido (k = 0)                         | `python py/main.py top-seguidos 0`                         | Erro em informando que o parâmetro k deve ser número inteiro positivo + código de saída 1. |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |
|                                                   |                                                                    |                                                            |                                                                                            |

## Funcionalidade AJUDA

### O que foi feito:

# Relatório

## O que foi feito

#### 3.1 BUSCAR (hash)

- Implementei o comando `buscar <@usuario>` com oção para saída em `--json` ou em texto e comando `ajuda`
- Criei a estrutura de **Tabela Hash** (`TabelaDispersaSocial`) utilizando **lista encadeada** (`No`) e **função hash** atraves do algoritmo `djb2`.
- Para contagens criei um novo dicionário `id_para_usuario` para contabilizar `seguidores`, `seguindo`e`posts`.

#### 3.2

#### 3.3

#### 3.4

## Como foi feito

#### py/main.py

- Entrada do programa.
- Carrega os dados (`aedlib.social\_carregar\_dados()`).
- Cria dicionário `id_para_usuario`
- Alimenta a tabela hash com contagens
- Faz parse de argumentos da `sys.argv`

#### py/funcionalidades/hash_table.py

- Contém classes `No`, `TabelaDispersaSocial`e algoritmo `djb2`

#### py/funcionalidades/ajuda.py

- Criei este módulo contendo `social_exibir_ajuda()` para diminuir a entrada do programa.

`

## Escolhas tomadas e Motivo

#### 3.1 BUSCAR (hash)

- Função hash: Escolhi o algoritmo `djb2` por ser apresentar uma boa distribuição. É uma função que minimiza ocorrências de colisões entre anagramas, é simples e entrega performance para o este caso.
- Tratamento de Colisões: Utilizei listas encadeadas utilizando a classe `No`. Inserções são incluidas no início da lista.
- Tamanho da Tabela: 2003. Como há 2000 usuários cadastrado escolhi por ser o nº primo mais proximo do tamanho da tabela (evita numeros pares com padrões que tendem à gerar colisões), reduzinho colisões com o módulo(%).
- Chave da tabela: foi utilizada strings `@usuario`. Para buscar contagens crie dicionário auxiliar `id_para_usuario` para fazer comparação O(1) entre as tabelas.

## Complexidade de cada comando e sua justificativa

#### Principal (main.py):

- Carga de dados: `O( Usuários(2k) + Seguidores(15k) + Posts(20k) )`. Cada inserção e contabilização ocorre em tempo constante O(1)

#### 3.1 BUSCAR <@usuario>:

- Tempo: O(1) em casos médios para calcular hash e encontrar o nó na lista encadeada, com a boa distruibuição do algoritmo `djb2`. No pior caso percorreria o total de usuários com O(n).

#### 3.2 SUGERIR <@usuario> <k>>:
- Tempo: O trecho `Contar amigos de amigos` obtemos os amigos diretos (distancia 1) e para cada um destes percorremos seus amigos (distancia 2). Essa estrutura de repetição aninhada se limita à "vizinhança local" de raio 2 no grafo, similar a uma BFS de 2 níveis. Ela não percorre todo grafo (não é O(N^2)). 
- A inserção e a remoção dos `amigos de amigos` na Heap leva tempo logarítmico para selecionar os K primeiros.

## Testes

| Funcionalidade | Teste                            | Entrada                                          | Saída                                                            |
| -------------- | -------------------------------- | ------------------------------------------------ | ---------------------------------------------------------------- |
| 3.1 Buscar     | Usuario existente, formato texto | `python py/main.py buscar @andre_cardoso`        | Com informações em`print(...)`                                   |
| 3.1 Buscar     | Usuário existente, formato .json | `python py/main.py buscar @andre_cardoso --json` | Objeto`json.dumps(...)`                                          |
| 3.1 Buscar     | Usuário Inexistente              | `python py/main.py buscar @fanstama`             | Mensagem: Usuário não encontrado com`sys.stderr` e `sys.exit(1)` |
| 3.1 Buscar     | Falta de Parâmetro Obrigatório   | `python py/main.py buscar`                       | Mensagem de erro, exemplo e`sys.stderr`+ `sys.exit(1)`           |
| Main           | Comando de Ajuda                 | `python py/main.py ajuda`                        | Manual explicativo na CLI +`sys.exit(0)`                         |
|                |                                  |                                                  |                                                                  |

- Realizados 5 testes:
  - Usuario existente, formato texto: python py/main.py buscar @andre_cardoso`. Saída: Com informações em `print(...)`
  - : .
  - : .
    - python py/main.py buscar @fantasma
    - python py/main.py buscar
    - python py/main.py ajuda

## Funcionalidade AJUDA

### O que foi feito:

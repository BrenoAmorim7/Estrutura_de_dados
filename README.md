Projeto De Estrutura de Dados

Oficina Mecanica: desmontagem e remontagem usando Pilha (LIFO)

Um Trabalho pratico de Estruturas de Dados - um pequeno sistema em python, executado no terminal, que simula o controle de peças retiradas de um carro durante um serviço de desmontagem e remontagem.

Um resumo do cenario :
``` text
Em uma oficina automotiva  para chegar a uma peça do fundo do motor ou chegar à uma peça que demanda tirar varias outras peças antes, e na hora de montar o mecanico tem que fazer o inverso.
Oque pode trazer problemas como por exemplo: um mecanico so pra muitos serviços,enquanto ele espera a peça de um determinado carro chegar ele trabalha em outros carros, e o tempo que a peça pode chegar é relativo então se demorar muito a chegar as vezes por conta de ter muitos outros serviços o mecanico pode se confundir ou esqueçer onde determinada peça era na hora de montar. 
Outro caso plausivel seria no caso do mecanico contrarar um ajudante, por ele ter pouca experiência é comum que se esqueça de como remontar , então desenvolvemos um algoritmo justamente pra ajudar com casos como esses apresentados, um algoritmo onde a última peça removida é a primeira a ser recolocada, Isso é exatamente o comportamento LIFO (Last In, First Out) de uma pilha

Por que uma pilha?
- A ordem de remontagem é sempre o inverso da ordem de desmontagem
- Inserir e remover só acontecem na cabeça
- A lista encadeada cresce conforme a necessidade, sem tamanho fixo
Algumas das operações criadas:
```

| Opção | Operação | Descrição |
|-------|----------|-----------|
| 1 | Remover peça | Registra a peça que você removeu do carro e coloca na cabeça da pilha |
| 2 | Recolocar peça | Tira da pilha e mostra a próxima peça pra colocar, que está na cabeça da pilha |
| 3 | Ver próxima | Consulta o topo da pilha sem removê-lo |
| 4 | Buscar peça | Informa se a peça foi removida e quantas precisam ser recolocadas antes dela |
| 5 | Listar remontagem | Mostra todas as peças na ordem em que elas têm que ser colocadas |
| 6 | Trocar danificada | Marca na lista que a peça foi trocada, não altera a posição na lista |

Fizemos alguns tratamentos para: pilha sem nada, peça que não existe, duplicatas, placa de carro inválida e se escolher a opção de sair e tiver peças na bancada.


Como executa?
Voce so precisa do  Python 3.8+  instalado.
Só usar:
```bash
git clone https://github.com/BrenoAmorim7/Estruturas_de_dados.git
cd Estruturas_de_dados
python codes/Projeto_Mecanica.py
```
``` text
uma demonstração de como fica o codigo rodando:
placa do carro em serviço (ex.: ABC1D23): ABC1D23
--- Carro ABC1D23 ---
1-Remover peça
2-Recolocar peça
3-Ver próxima
4-Buscar peça
5-Listar remontagem
6-Trocar danificada
0-Sair
Opção: 1
Peça: Roda
Posição: dianteira esquerda
remoçao registrada
```
Estrutura de como ficou o codigo:

```
codes/
└── Projeto_Mecanica.py
 ├── Peca          # dados da peça (nome, posição, se é nova)
    ├── Node          # nó da lista encadeada
    ├── PilhaPecas    # a pilha e suas operações
    └── menu()        # interface de terminal
```

Trabalho feito pra apresentação na disciplina Estrutura de dados, UEPB CAMPUS VII , curso Ciencia de dados pelos integrantes:
- Breno nunes amorim – Github -> [BrenoAmorim7] (https://github.com/BrenoAmorim7)
- Gustavo Gomes Martins – Github -> [dechillon] (https://github.com/dechillon)
- Willian Gomes Andrade – Github -> [willian-datascientist] (https://github.com/willian-datascientist)

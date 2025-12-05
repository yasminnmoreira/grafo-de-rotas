# Trabalho de Grafos - Estrutura de Dados

## Descrição:
Este projeto implementa uma estrutura de dados de grafo com operações básicas e o algoritmo de Dijkstra para encontrar caminhos mínimos em grafos ponderados.
## Problema:
Representar relações complexas entre elementos (cidades, tarefas, pessoas, etc.)

Permitir operações eficientes de adição, remoção e consulta

Encontrar o caminho mais curto entre dois pontos considerando pesos

## Solução:
Implementação de grafo usando lista de adjacência (dicionário de listas)

Suporte a grafos direcionados e não-direcionados

Algoritmo de Dijkstra com fila de prioridade para eficiência

Interface clara e tratamento de erros básico
## Linguagem e Versão Usada
Linguagem: Python

Versão: Python 3.8+ (compatível com 3.8, 3.9, 3.10, 3.11, 3.12)

## Funcionalidades Implementadas

### Grafo Genérico
- Representação por lista de adjacência
- Operações básicas:
  - Adicionar/remover vértices
  - Adicionar/remover arestas (suporte a grafos direcionados e não-direcionados)
  - Exibição do grafo em formato textual
- Tratamento de erros básico

### Algoritmo de Dijkstra
- Encontra os caminhos mínimos a partir de um vértice origem
- Suporta grafos com pesos não-negativos
- Reconstrói os caminhos completos
- Exibição formatada dos resultados

## Como Executar
Clone o repositório e depois navegue até a pasta do projeto cd grafo_project . depois, execute o programa principal
python src/main.py

### Executar Testes Manuais
```bash
#Para testar apenas o grafo
python -c "
from src.grafo import Grafo
g = Grafo()
g.adicionar_vertice('A')
g.adicionar_vertice('B')
g.adicionar_aresta('A', 'B', 5)
g.exibir_grafo()
"
#Para testar o Dijkstra
python -c "
from src.grafo import Grafo
from src.dijkstra import dijkstra
g = Grafo()
g.adicionar_vertice('X')
g.adicionar_vertice('Y')
g.adicionar_aresta('X', 'Y', 10)
distancias, pred = dijkstra(g, 'X')
print(f'Distância: {distancias[\"Y\"]}')
"
```
## Exemplos de Entrada/Saída
### Exemplo 1: Grafo de Cidades (Não-direcionado):
```bash
g = Grafo(direcionado=False)
cidades = ["SP", "RJ", "BH", "BSB"]
for cidade in cidades:
    g.adicionar_vertice(cidade)

conexoes = [
    ("SP", "RJ", 430),
    ("SP", "BH", 586),
    ("BH", "BSB", 716),
    ("RJ", "BSB", 1148)
]

for origem, destino, peso in conexoes:
    g.adicionar_aresta(origem, destino, peso)
```
### Saída esperada:
```bash
Grafo (Não-direcionado):
----------------------------------------
Vértices: SP, RJ, BH, BSB

Arestas:
  SP -> RJ(430), BH(586)
  RJ -> SP(430), BSB(1148)
  BH -> SP(586), BSB(716)
  BSB -> BH(716), RJ(1148)
```
### Exemplo 2: Dijkstra - Caminhos Mínimos
### Entrada:
```bash
distancias, predecessores = dijkstra(g, "SP")
```
### Saída:
```bash
Resultados do Dijkstra (Origem: SP):
--------------------------------------------------
SP → SP: Distância = 0, Caminho = SP
SP → RJ: Distância = 430, Caminho = SP → RJ
SP → BH: Distância = 586, Caminho = SP → BH
SP → BSB: Distância = 1302, Caminho = SP → BH → BSB
```
## Requisitos Implementados
### ✅ Requisitos Mínimos 
Representação do grafo: Lista de adjacência (dicionário de listas)

### Operações básicas:

adicionar_vertice() - Adiciona novo vértice

adicionar_aresta() - Adiciona aresta (suporte a direcionado/não-direcionado)

remover_vertice() - Remove vértice e arestas conectadas

remover_aresta() - Remove aresta específica

exibir_grafo() - Mostra grafo em formato textual

### Caso de uso demonstrativo:

Grafo de cidades brasileiras com distâncias

Grafo de dependências entre tarefas

Código organizado e comentado:

Módulos separados (grafo.py, dijkstra.py, main.py)

Comentários explicativos

Tratamento básico de erros

### ✅ Requisitos Avançados
Algoritmo de Dijkstra:

Implementação correta com fila de prioridade (heapq)

Calcula caminhos mínimos com pesos não-negativos

Reconstrói caminhos completos

Exibição formatada dos resultados

Funcionalidades extras:

Suporte a grafos direcionados e não-direcionados

Métodos auxiliares (get_vertices(), get_arestas(), get_vizinhos())

Representação textual clara

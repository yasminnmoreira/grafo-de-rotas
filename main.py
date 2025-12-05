from grafo import Grafo
from dijkstra import dijkstra, exibir_resultados_dijkstra

def demonstracao_basica():
    """Demonstra as operações básicas do grafo."""
    print("=== DEMONSTRAÇÃO DAS OPERAÇÕES BÁSICAS DO GRAFO ===\n")
    
    # Cria um grafo não-direcionado
    g = Grafo(direcionado=False)
    
    # Adiciona vértices
    cidades = ["SP", "RJ", "BH", "BSB", "POA"]
    for cidade in cidades:
        g.adicionar_vertice(cidade)
    
    print("1. Vértices adicionados:", g.get_vertices())
    
    # Adiciona arestas (conexões entre cidades com distâncias em km)
    conexoes = [
        ("SP", "RJ", 430),
        ("SP", "BH", 586),
        ("BH", "BSB", 716),
        ("RJ", "BSB", 1148),
        ("BH", "POA", 1694),
        ("POA", "SP", 1109),
        ("RJ", "POA", 1553),
    ]
    
    for origem, destino, peso in conexoes:
        g.adicionar_aresta(origem, destino, peso)
    
    print("\n2. Arestas adicionadas:")
    for origem, destino, peso in g.get_arestas():
        print(f"   {origem} -- {destino} ({peso} km)")
    
    # Exibe o grafo completo
    print("\n3. Representação completa do grafo:")
    g.exibir_grafo()
    
    # Demonstra remoção
    print("\n4. Removendo aresta SP-RJ...")
    g.remover_aresta("SP", "RJ")
    g.exibir_grafo()
    
    # Restaura a aresta para a demonstração do Dijkstra
    print("\n5. Restaurando aresta SP-RJ...")
    g.adicionar_aresta("SP", "RJ", 430)
    
    return g

def demonstracao_dijkstra(grafo):
    """Demonstra o algoritmo de Dijkstra."""
    print("\n\n=== DEMONSTRAÇÃO DO ALGORITMO DE DIJKSTRA ===\n")
    
    # Executa Dijkstra a partir de São Paulo
    origem = "SP"
    distancias, predecessores = dijkstra(grafo, origem)
    
    # Exibe resultados
    exibir_resultados_dijkstra(grafo, origem, distancias, predecessores)
    
    # Exemplo específico: caminho SP → BSB
    print("\n--- Exemplo específico ---")
    destino = "BSB"
    caminho = []
    atual = destino
    
    while atual is not None:
        caminho.insert(0, atual)
        atual = predecessores[atual]
    
    if caminho and caminho[0] == origem:
        distancia_total = distancias[destino]
        print(f"Caminho mínimo de {origem} para {destino}:")
        print(f"  Caminho: {' → '.join(caminho)}")
        print(f"  Distância total: {distancia_total} km")
    else:
        print(f"{destino} não é alcançável a partir de {origem}")

def caso_uso_grafo_direcionado():
    """Demonstra um grafo direcionado (dependências de tarefas)."""
    print("\n\n=== CASO DE USO: GRAFO DIRECIONADO (DEPENDÊNCIAS) ===\n")
    
    # Grafo direcionado representando dependências entre tarefas
    g_dir = Grafo(direcionado=True)
    
    tarefas = ["A", "B", "C", "D", "E", "F"]
    for tarefa in tarefas:
        g_dir.adicionar_vertice(tarefa)
    
    # Dependências: tarefa A depende de B, etc.
    dependencias = [
        ("A", "B", 1),  # A depende de B
        ("A", "C", 1),  # A depende de C
        ("B", "D", 1),
        ("C", "D", 1),
        ("C", "E", 1),
        ("F", "C", 1),
    ]
    
    for origem, destino, peso in dependencias:
        g_dir.adicionar_aresta(origem, destino, peso)
    
    g_dir.exibir_grafo()
    
    # Dijkstra em grafo direcionado (menor caminho de dependências)
    print("\nDijkstra no grafo direcionado (de F para A):")
    distancias, predecessores = dijkstra(g_dir, "F")
    exibir_resultados_dijkstra(g_dir, "F", distancias, predecessores)

def main():
    """Função principal que executa todas as demonstrações."""
    print("=" * 60)
    print("TRABALHO DE ESTRUTURA DE DADOS - IMPLEMENTAÇÃO DE GRAFOS")
    print("=" * 60)
    
    # Demonstração das operações básicas
    grafo = demonstracao_basica()
    
    # Demonstração do Dijkstra
    demonstracao_dijkstra(grafo)
    
    # Caso de uso adicional: grafo direcionado
    caso_uso_grafo_direcionado()
    
    print("\n" + "=" * 60)
    print("FIM DA DEMONSTRAÇÃO")
    print("=" * 60)

if __name__ == "__main__":
    main()
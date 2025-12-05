import heapq

def dijkstra(grafo, origem):
    """
    Implementa o algoritmo de Dijkstra para encontrar os caminhos mínimos.
    
    Args:
        grafo: Instância da classe Grafo.
        origem: Vértice de origem.
    
    Returns:
        tuple: (distancias, predecessores)
            - distancias: dicionário vértice -> menor distância da origem
            - predecessores: dicionário vértice -> vértice anterior no caminho mínimo
    
    Raises:
        ValueError: Se a origem não existir no grafo.
    """
    if origem not in grafo.get_vertices():
        raise ValueError(f"Vértice de origem '{origem}' não existe no grafo!")
    
    # Inicialização
    distancias = {v: float('inf') for v in grafo.get_vertices()}
    predecessores = {v: None for v in grafo.get_vertices()}
    distancias[origem] = 0
    
    # Fila de prioridade: (distância, vértice)
    fila = [(0, origem)]
    
    while fila:
        dist_atual, vertice_atual = heapq.heappop(fila)
        
        # Se encontramos uma distância melhor, ignoramos este item
        if dist_atual > distancias[vertice_atual]:
            continue
        
        # Explora vizinhos
        for vizinho, peso in grafo.get_vizinhos(vertice_atual):
            distancia = dist_atual + peso
            
            # Se encontramos um caminho mais curto
            if distancia < distancias[vizinho]:
                distancias[vizinho] = distancia
                predecessores[vizinho] = vertice_atual
                heapq.heappush(fila, (distancia, vizinho))
    
    return distancias, predecessores

def caminho_minimo(predecessores, destino):
    """
    Reconstrói o caminho mínimo da origem até o destino.
    
    Args:
        predecessores: Dicionário de predecessores retornado por dijkstra().
        destino: Vértice de destino.
    
    Returns:
        list: Caminho da origem até o destino (lista de vértices) ou lista vazia se inalcançável.
    """
    caminho = []
    atual = destino
    
    # Reconstrói o caminho do destino até a origem
    while atual is not None:
        caminho.insert(0, atual)
        atual = predecessores[atual]
    
    # Se o primeiro elemento não é a origem, então o destino é inalcançável
    if len(caminho) > 1 and predecessores[caminho[0]] is None and caminho[0] != list(predecessores.keys())[0]:
        return []
    
    return caminho

def exibir_resultados_dijkstra(grafo, origem, distancias, predecessores):
    """
    Exibe os resultados do Dijkstra de forma organizada.
    
    Args:
        grafo: Instância da classe Grafo.
        origem: Vértice de origem.
        distancias: Dicionário de distâncias retornado por dijkstra().
        predecessores: Dicionário de predecessores retornado por dijkstra().
    """
    print(f"\nResultados do Dijkstra (Origem: {origem}):")
    print("-" * 50)
    
    for vertice in sorted(distancias.keys()):
        distancia = distancias[vertice]
        if distancia == float('inf'):
            print(f"{origem} → {vertice}: Inalcançável")
        else:
            caminho = caminho_minimo(predecessores, vertice)
            caminho_str = " → ".join(caminho)
            print(f"{origem} → {vertice}: Distância = {distancia}, Caminho = {caminho_str}")
            
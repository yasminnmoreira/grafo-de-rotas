class Grafo:
    """Classe que implementa um grafo não-direcionado por padrão, usando lista de adjacência."""
    
    def __init__(self, direcionado=False):
        """
        Inicializa um grafo vazio.
        
        Args:
            direcionado (bool): Se True, o grafo é direcionado. Padrão: False.
        """
        self.lista_adj = {}  # Dicionário: vértice -> lista de (vizinho, peso)
        self.direcionado = direcionado
    
    def adicionar_vertice(self, vertice):
        """
        Adiciona um vértice ao grafo.
        
        Args:
            vertice: Nome/identificador do vértice.
            
        Returns:
            bool: True se o vértice foi adicionado, False se já existia.
        """
        if vertice not in self.lista_adj:
            self.lista_adj[vertice] = []
            return True
        return False
    
    def adicionar_aresta(self, origem, destino, peso=1):
        """
        Adiciona uma aresta entre dois vértices.
        
        Args:
            origem: Vértice de origem.
            destino: Vértice de destino.
            peso (int/float): Peso da aresta (padrão: 1).
            
        Raises:
            ValueError: Se algum vértice não existir.
        """
        # Verifica se os vértices existem
        if origem not in self.lista_adj:
            raise ValueError(f"Vértice '{origem}' não existe!")
        if destino not in self.lista_adj:
            raise ValueError(f"Vértice '{destino}' não existe!")
        
        # Adiciona aresta de origem para destino
        self.lista_adj[origem].append((destino, peso))
        
        # Se não for direcionado, adiciona a aresta inversa
        if not self.direcionado and origem != destino:
            self.lista_adj[destino].append((origem, peso))
    
    def remover_aresta(self, origem, destino):
        """
        Remove uma aresta entre dois vértices.
        
        Args:
            origem: Vértice de origem.
            destino: Vértice de destino.
            
        Returns:
            bool: True se a aresta foi removida, False se não existia.
        """
        if origem not in self.lista_adj or destino not in self.lista_adj:
            return False
        
        # Remove aresta de origem para destino
        removida = False
        for i, (vizinho, peso) in enumerate(self.lista_adj[origem]):
            if vizinho == destino:
                self.lista_adj[origem].pop(i)
                removida = True
                break
        
        # Se não for direcionado, remove a aresta inversa
        if not self.direcionado and origem != destino:
            for i, (vizinho, peso) in enumerate(self.lista_adj[destino]):
                if vizinho == origem:
                    self.lista_adj[destino].pop(i)
                    break
        
        return removida
    
    def remover_vertice(self, vertice):
        """
        Remove um vértice e todas as arestas conectadas a ele.
        
        Args:
            vertice: Vértice a ser removido.
            
        Returns:
            bool: True se o vértice foi removido, False se não existia.
        """
        if vertice not in self.lista_adj:
            return False
        
        # Remove todas as arestas que chegam no vértice
        for v in self.lista_adj:
            if v != vertice:
                self.lista_adj[v] = [(vizinho, peso) for vizinho, peso in self.lista_adj[v] 
                                   if vizinho != vertice]
        
        # Remove o vértice
        del self.lista_adj[vertice]
        return True
    
    def get_vizinhos(self, vertice):
        """
        Retorna os vizinhos de um vértice.
        
        Args:
            vertice: Vértice para obter vizinhos.
            
        Returns:
            list: Lista de (vizinho, peso).
        """
        return self.lista_adj.get(vertice, [])
    
    def get_vertices(self):
        """
        Retorna todos os vértices do grafo.
        
        Returns:
            list: Lista de vértices.
        """
        return list(self.lista_adj.keys())
    
    def get_arestas(self):
        """
        Retorna todas as arestas do grafo.
        
        Returns:
            list: Lista de (origem, destino, peso).
        """
        arestas = []
        for origem in self.lista_adj:
            for destino, peso in self.lista_adj[origem]:
                # Para grafos não-direcionados, evita duplicatas
                if self.direcionado or (origem < destino):
                    arestas.append((origem, destino, peso))
        return arestas
    
    def exibir_grafo(self):
        """
        Exibe o grafo em formato textual.
        """
        print(f"Grafo ({'Direcionado' if self.direcionado else 'Não-direcionado'}):")
        print("-" * 40)
        
        if not self.lista_adj:
            print("Grafo vazio!")
            return
        
        print(f"Vértices: {', '.join(self.get_vertices())}")
        print("\nArestas:")
        
        for origem in self.lista_adj:
            if self.lista_adj[origem]:
                vizinhos_str = ", ".join([f"{destino}({peso})" for destino, peso in self.lista_adj[origem]])
                print(f"  {origem} -> {vizinhos_str}")
            else:
                print(f"  {origem} -> sem conexões")
    
    def __str__(self):
        """
        Representação em string do grafo.
        """
        vertices = len(self.get_vertices())
        arestas = len(self.get_arestas())
        return f"Grafo com {vertices} vértices e {arestas} arestas"
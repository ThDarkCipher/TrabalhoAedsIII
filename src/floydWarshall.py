# Algoritmo de Floyd-Warshall para encontrar os caminhos mais curtos entre todos os pares de vértices em um grafo ponderado.
import math

def floyd_warshall(grafo, origem, destino, resultados=None):
    
    # Pega o número de vértices do grafo.
    num_vertices = grafo.ordem()

    # Cria as matrizes 'dist' e 'prev' com valores padrão.
    dist = [[math.inf] * num_vertices for _ in range(num_vertices)]
    prev = [[None] * num_vertices for _ in range(num_vertices)]

    # Preenche as matrizes com os valores iniciais do grafo.
    for i in range(num_vertices):
        for j in range(num_vertices):
            if i == j:
                dist[i][j] = 0
                prev[i][j] = i
            elif grafo.possuiAresta(i, j):
                # Procura o peso da aresta (i, j) na lista de vizinhos
                for (vizinho, peso) in grafo.vizinhos(i):
                    if vizinho == j:
                        dist[i][j] = peso
                        prev[i][j] = i
                        break
    
    # Laços aninhados para encontrar o caminho mais curto.
    for k in range(num_vertices):
        for i in range(num_vertices):
            for j in range(num_vertices):
                # Se o caminho passando por 'k' for mais curto, atualiza.
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    prev[i][j] = prev[k][j]
    caminho = reconstruir_caminho(prev, origem, destino)
    ret={"Caminho mínimo": caminho, "Custo": dist[origem][destino]}
    resultados.put(ret)

def reconstruir_caminho(prev, origem, destino):
    """Reconstrói o caminho mais curto entre origem e destino usando a matriz prev"""
    if prev[origem][destino] is None:
        return []  # Não há caminho
    
    caminho = []
    atual = destino
    while atual != origem:
        caminho.append(atual)
        atual = prev[origem][atual]
    caminho.append(origem)
    caminho.reverse()
    return caminho
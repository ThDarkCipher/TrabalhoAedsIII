from listaAdjacencias import ListaAdjacencias
from listaAdjacencias import ler_grafo
from dijkstra import dijkstra
import sys
from bellmanford import bellmanford
from floydWarshall import floyd_warshall, reconstruir_caminho
import time
import tracemalloc
import random
import multiprocessing as mp

TIMEOUT = 600  # Tempo limite em segundos para cada algoritmo
valores_dijkstra = {"custo": [], "tempo": [], "memoria": []}
valores_bellmanford = {"custo": [], "tempo": [], "memoria": []}
valores_floyd = {"custo": [], "tempo": [], "memoria": []}


def processo (origem, destino, grafo):
    print("Processando...")
    print("-------------------------------------------------------------")
    q = mp.Queue() # Cria uma fila para passar resultados entre processos
    p = mp.Process(target=dijkstra, args=(grafo, origem, destino, q)) # Cria um processo para o algoritmo de Dijkstra
    tempo_inicial = time.time() # Inicia o cronômetro, contagem do timestamp antes de chamar o algoritmo
    tracemalloc.start() # Inicia o rastreamento de alocação de memória
    # caminho_dij, custo_dij = dijkstra(grafo, origem, destino)
    p.start()
    p.join(TIMEOUT) # Aguarda o processo terminar
    tempo_final = time.time() - tempo_inicial # Calcula o tempo de execução, finalizando o timestamp apos a execução do algoritmo
    current, peak = tracemalloc.get_traced_memory() # Obtém a memória atual e o pico de alocação
    tracemalloc.stop() # Para o rastreamento de alocação de memória
    if p.is_alive():
        print("O processo de Dijkstra demorou muito tempo para ser concluído. Interrompendo...")
        p.terminate()
        p.join() # Aguarda o processo terminar após a interrupção
    else:
        if q.empty():
            print("Nenhum resultado retornado do processo Dijkstra.")
            return
        resultados = q.get()
        print("Algoritmo de Dijkstra:")
        print(f"Caminho minimo:{resultados['Caminho mínimo']}")
        print(f"Custo:{resultados['Custo']}")
        print(f"Tempo de execução: {tempo_final:.5f}s")
        print(f"Memória utilizada: {peak / 10**6:.2f}MB")
        valores_dijkstra["custo"].append(resultados['Custo'])
        valores_dijkstra["tempo"].append(tempo_final)
        valores_dijkstra["memoria"].append(peak / 10**6) # Con
        #add print tempo e memoria aqui!
    print("-------------------------------------------------------------")
    
    p = mp.Process(target=bellmanford, args=(grafo, origem, destino, q)) # Cria um processo para o algoritmo de Bellman-Ford
    tempo_inicial = time.time() # Inicia o cronômetro, contagem do timestamp antes de chamar o algoritmo
    tracemalloc.start() # Inicia o rastreamento de alocação de memória
    #caminho_bell, custo_bell = bellmanford(grafo, origem, destino)
    p.start()
    p.join(TIMEOUT)
    tempo_final = time.time() - tempo_inicial # Calcula o tempo de execução, finalizando o timestamp apos a execução do algoritmo
    current, peak = tracemalloc.get_traced_memory() # Obtém a memória atual e o pico de alocação
    tracemalloc.stop() # Para o rastreamento de alocação de memória
    if p.is_alive():
        print("O processo de Bellman-Ford demorou muito tempo para ser concluído. Interrompendo...")
        p.terminate()
        p.join() # Aguarda o processo terminar após a interrupção
    else:
        resultados = q.get()
        print("Algoritmo Bellman-Ford:")
        print(f"Caminho mínimo: {resultados['Caminho mínimo']}")
        print(f"Custo: {resultados['Custo']}")
        print(f"Tempo de execução: {tempo_final:.5f}s")
        print(f"Memória utilizada: {peak / 10**6:.2f}MB")
        valores_bellmanford["custo"].append(resultados['Custo'])
        valores_bellmanford["tempo"].append(tempo_final)
        valores_bellmanford["memoria"].append(peak / 10**6)
        #add print tempo e memoria aqui!
    print("-------------------------------------------------------------")
    p = mp.Process(target=floyd_warshall, args=(grafo, origem, destino, q)) # Cria um processo para o algoritmo de Floyd-Warshall
    tempo_inicial = time.time() # Inicia o cronômetro, contagem do timestamp antes de chamar o algoritmo
    tracemalloc.start() # Inicia o rastreamento de alocação de memória
    #dist, prev = floyd_warshall(grafo, origem, destino)
    p.start()
    p.join(TIMEOUT)
    #dist, prev = floyd_warshall(grafo,origem,destino)
    #custo_floyd = dist[origem][destino] if dist[origem][destino] != float('inf') else -1
    tempo_final = time.time() - tempo_inicial # Calcula o tempo de execução, finalizando o timestamp apos a execução do algoritmo
    current, peak = tracemalloc.get_traced_memory() # Obtém a memória atual e o pico de alocação
    tracemalloc.stop() # Para o rastreamento de alocação de memória
    if p.is_alive():
        print("O processo de Floyd-Warshall demorou muito tempo para ser concluído. Interrompendo...")
        p.terminate()
        p.join()
    else:
        resultados = q.get()
        print("Algoritmo Floyd-Warshall:")
        print(f"Caminho mínimo: {resultados['Caminho mínimo']}")
        print(f"Custo: {resultados['Custo']}")
        print(f"Tempo de execução: {tempo_final:.5f}s")
        print(f"Memória utilizada: {peak / 10**6:.2f}MB")
        valores_floyd["custo"].append(resultados['Custo'])
        valores_floyd["tempo"].append(tempo_final)
        valores_floyd["memoria"].append(peak / 10**6)

        #add print tempo e memoria aqui!
    print("-------------------------------------------------------------")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Por favor, insira os argumentos no modo: grafo origem destino")
        sys.exit(1)
    arquivo = sys.argv[1]
    
    random.seed(time.time())

    grafo = ler_grafo(arquivo)
    for _ in range(10):
        origem = random.randint(0, grafo.ordem() - 1)
        destino = random.randint(0, grafo.ordem() - 1)
        while origem == destino:
            destino = random.randint(0, grafo.ordem() - 1)
        print(f"Origem: {origem}, Destino: {destino}")
        try:
            processo(origem, destino, grafo)
        except Exception as e:
            pass
    #ATENÇÃO. COMENTAR ESTA LINHA AO EXECUTAR OS GRAFOS MAIORES
    #grafo.printGrafo() #COMENTE ESTA LINHA !!!!!!!!!!!!!!!
    print(f"media custo dijkstra: {sum(valores_dijkstra['custo'])/len(valores_dijkstra['custo']) if valores_dijkstra['custo'] else 0}")
    print(f"media tempo dijkstra: {sum(valores_dijkstra['tempo'])/len(valores_dijkstra['tempo']) if valores_dijkstra['tempo'] else 0}s")
    print(f"media memoria dijkstra: {sum(valores_dijkstra['memoria'])/len(valores_dijkstra['memoria']) if valores_dijkstra['memoria'] else 0}MB")
    print(f"media custo bellmanford: {sum(valores_bellmanford['custo'])/len(valores_bellmanford['custo']) if valores_bellmanford['custo'] else 0}")
    print(f"media tempo bellmanford: {sum(valores_bellmanford['tempo'])/len(valores_bellmanford['tempo']) if valores_bellmanford['tempo'] else 0}s")
    print(f"media memoria bellmanford: {sum(valores_bellmanford['memoria'])/len(valores_bellmanford['memoria']) if valores_bellmanford['memoria'] else 0}MB")
    print(f"media custo floyd: {sum(valores_floyd['custo'])/len(valores_floyd['custo']) if valores_floyd['custo'] else 0}")
    print(f"media tempo floyd: {sum(valores_floyd['tempo'])/len(valores_floyd['tempo']) if valores_floyd['tempo'] else 0}s")
    print(f"media memoria floyd: {sum(valores_floyd['memoria'])/len(valores_floyd['memoria']) if valores_floyd['memoria'] else 0}MB")
    print("Processamento concluído.")
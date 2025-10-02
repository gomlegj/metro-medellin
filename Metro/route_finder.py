import networkx as nx

class RouteFinder:
    def __init__(self, graph: nx.Graph):
        self.graph = graph

    def find_route(self, origen, destino):
        try:
            ruta = nx.dijkstra_path(self.graph, origen, destino, weight="weight")
            tiempo = nx.dijkstra_path_length(self.graph, origen, destino, weight="weight")
            return ruta, tiempo
        except nx.NetworkXNoPath:
            return None, None

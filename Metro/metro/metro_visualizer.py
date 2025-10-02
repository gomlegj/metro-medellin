import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from metro.metro_layout import MetroLayout
from metro.metro_style import MetroStyle
from metro.metro_graph_data import MetroGraphData


class MetroVisualizer:
    def __init__(self, graph, frame_plot):
        self.graph = graph
        self.frame_plot = frame_plot
        self.last_fig = None
        self.last_route_fig = None 

        # 🔹 Instanciar helpers
        self.layout = MetroLayout()
        self.style = MetroStyle()
        self.data = MetroGraphData()

    def save_route(self, filepath, route_only=False):
        """Guarda el mapa o la ruta como PNG"""
        fig = self.last_route_fig if route_only else self.last_fig
        if fig:
            fig.savefig(filepath, dpi=300, bbox_inches="tight")
            return True
        return False

    def draw_full_map(self, ruta=None, origen=None, destino=None):
        plt.close("all")
        fig, ax = plt.subplots(figsize=(14, 10))
        self.last_fig = fig

        if ruta:
            # --- mostrar solo la ruta ---
            path_edges = list(zip(ruta, ruta[1:]))
            subgraph = self.graph.subgraph(ruta)

            # dibujar aristas de la ruta
            nx.draw_networkx_edges(
                subgraph, self.layout.get_positions(),
                edgelist=path_edges, width=3, edge_color="yellow", ax=ax
            )

            # nodos intermedios
            intermedios = [n for n in ruta if n not in (origen, destino)]
            if intermedios:
                nx.draw_networkx_nodes(
                    subgraph, self.layout.get_positions(),
                    nodelist=intermedios, node_size=300,
                    node_color="yellow", edgecolors="black", ax=ax
                )

            # origen (verde)
            if origen:
                nx.draw_networkx_nodes(
                    subgraph, self.layout.get_positions(),
                    nodelist=[origen], node_size=350,
                    node_color="lime", edgecolors="black", ax=ax
                )

            # destino (rojo)
            if destino:
                nx.draw_networkx_nodes(
                    subgraph, self.layout.get_positions(),
                    nodelist=[destino], node_size=350,
                    node_color="red", edgecolors="black", ax=ax
                )

            # etiquetas solo de la ruta
            nx.draw_networkx_labels(
                subgraph, self.layout.get_positions(),
                font_size=8, font_weight="bold", ax=ax
            )

        else:
            # --- mostrar todo el sistema ---
            for linea, edges in self.data.get_edges().items():
                nx.draw_networkx_edges(
                    self.graph, self.layout.get_positions(), edgelist=edges,
                    width=2.5, edge_color=self.style.get_color(linea), ax=ax
                )

            nx.draw_networkx_nodes(
                self.graph, self.layout.get_positions(),
                node_size=250, node_color="white", edgecolors="black", ax=ax
            )

            nx.draw_networkx_labels(
                self.graph, self.layout.get_positions(),
                font_size=7, font_weight="bold", ax=ax
            )

            # leyenda solo en vista completa
            ax.legend(handles=self.style.get_legend_handles(), loc="upper right", fontsize=8)

        # título y limpieza
        ax.set_title("Mapa Metro de Medellín", fontsize=14, fontweight="bold")
        ax.axis("off")

        canvas = FigureCanvasTkAgg(fig, master=self.frame_plot)
        canvas.get_tk_widget().pack(fill="both", expand=True)
        canvas.draw()

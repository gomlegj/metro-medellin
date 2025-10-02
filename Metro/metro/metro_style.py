import matplotlib.pyplot as plt

class MetroStyle:
    def __init__(self):
        self.line_colors = {
            "A": "green", "B": "red", "J": "orange", "T-A": "purple",
            "K": "brown", "H": "blue", "M": "teal", "P": "darkred",
            "O": "darkgreen", "B1": "darkblue", "B2": "dodgerblue",
        }

    def get_color(self, line):
        return self.line_colors.get(line, "black")

    def get_legend_handles(self):
        """Devuelve los handlers de la leyenda con los colores de cada línea"""
        return [
            plt.Line2D([0], [0], color=color, lw=3, label=f"Línea {linea}")
            for linea, color in self.line_colors.items()
        ]

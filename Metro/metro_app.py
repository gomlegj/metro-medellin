import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText

from autocomplete_combobox import AutocompleteCombobox
from metro import MetroVisualizer
from metro_graph import MetroGraph
from route_finder import RouteFinder



class MetroApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚇 Planificador Metro Medellín")
        self.root.geometry("1250x720")
        self.root.configure(bg="#e9ecef")

        self.metro_graph = MetroGraph()
        self.finder = RouteFinder(self.metro_graph.get_graph())

        # --- Estilos globales ---
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 10, "bold"), padding=6)
        style.configure("TLabel", font=("Arial", 11, "bold"), background="#f8f9fa")
        style.configure("TCombobox",
                        font=("Arial", 12),  # tamaño de texto en la caja
                        padding=6)
        # 👇 esto fuerza que el menú desplegable use fuente grande
        self.root.option_add('*TCombobox*Listbox.font', ("Arial", 12))

        # --- Layout principal ---
        paned = tk.PanedWindow(self.root, orient=tk.HORIZONTAL, sashrelief="raised",
                               sashwidth=5, bg="#dee2e6")
        paned.pack(fill="both", expand=True)

        # IZQUIERDA: mapa
        self.frame_plot = tk.Frame(paned, bg="white", relief="sunken", bd=2)
        paned.add(self.frame_plot, stretch="always")

        # DERECHA: planificador
        right_panel = tk.Frame(paned, bg="#f0f2f5")
        paned.add(right_panel, minsize=380)

        # --- Sección título ---
        title_frame = tk.Frame(right_panel, bg="#007ACC", pady=12)
        title_frame.pack(fill="x")
        tk.Label(title_frame, text="Planificador de Rutas", font=("Arial", 14, "bold"),
                 bg="#007ACC", fg="white").pack()

        # --- Selección de estaciones ---
        select_frame = tk.LabelFrame(right_panel, text="Seleccionar Estaciones",
                                     bg="#f0f2f5", font=("Arial", 11, "bold"),
                                     padx=15, pady=15)
        select_frame.pack(fill="x", padx=15, pady=15)

        self.combo_origen = AutocompleteCombobox(select_frame, width=28)
        self.combo_origen.set_completion_list(self.metro_graph.get_stations())
        self.combo_origen.grid(row=0, column=1, pady=5, padx=5, ipady=6)

        self.combo_destino = AutocompleteCombobox(select_frame, width=28)
        self.combo_destino.set_completion_list(self.metro_graph.get_stations())
        self.combo_destino.grid(row=1, column=1, pady=5, padx=5, ipady=6)


        # --- Botones ---
        btn_frame = tk.Frame(right_panel, bg="#f0f2f5")
        btn_frame.pack(fill="x", padx=20, pady=5)

        calc_btn = tk.Button(btn_frame, text="Calcular Ruta", command=self._on_calculate,
                             bg="#28a745", fg="white", font=("Arial", 11, "bold"),
                             relief="raised", height=2)
        calc_btn.pack(side="left", expand=True, fill="x", padx=5)

        save_btn = tk.Button(btn_frame, text="Guardar Imagen", command=self._on_save,
                             bg="#17a2b8", fg="white", font=("Arial", 11, "bold"),
                             relief="raised", height=2)
        save_btn.pack(side="left", expand=True, fill="x", padx=5)

        # --- Resultados ---
        result_frame = tk.LabelFrame(right_panel, text="Resultado",
                                     bg="#f0f2f5", font=("Arial", 11, "bold"),
                                     padx=10, pady=10)
        result_frame.pack(fill="both", expand=True, padx=15, pady=15)

        self.result_text = ScrolledText(result_frame, height=10, font=("Consolas", 11),
                                        wrap="word", relief="sunken", bd=1)
        self.result_text.pack(fill="both", expand=True, pady=5)
        self.result_text.insert("end", "Selecciona origen y destino para calcular la ruta...\n")
        self.result_text.config(state="disabled")

        self.time_label = tk.Label(result_frame, text="Tiempo total: --",
                                   font=("Arial", 12, "bold"), fg="#007ACC", bg="#f0f2f5")
        self.time_label.pack(anchor="w", pady=5)

        # Visualizador inicial
        self.visualizer = MetroVisualizer(self.metro_graph.get_graph(), self.frame_plot)
        self.visualizer.draw_full_map()

    def _on_calculate(self):
        origen = self.combo_origen.get()
        destino = self.combo_destino.get()

        if not origen or not destino:
            messagebox.showwarning("Error", "Selecciona ambas estaciones")
            return

        ruta, tiempo = self.finder.find_route(origen, destino)
        if ruta:
            # Mostrar en cuadro de texto
            self.result_text.config(state="normal")
            self.result_text.delete("1.0", "end")
            self.result_text.insert("end", f"Ruta calculada ({origen} → {destino}):\n\n")
            self.result_text.insert("end", " ➡️ ".join(ruta))
            self.result_text.insert("end", f"\n\n⏱️ Tiempo total: {tiempo} minutos")
            self.result_text.config(state="disabled")

            # 🚀 Crear ventana emergente para la ruta
            win = tk.Toplevel(self.root)
            win.title(f"Ruta: {origen} → {destino}")
            win.geometry("900x300")

            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            import matplotlib.pyplot as plt
            import networkx as nx

            # Crear un grafo SOLO con la ruta
            G = nx.Graph()
            path_edges = list(zip(ruta, ruta[1:]))
            G.add_nodes_from(ruta)
            G.add_edges_from(path_edges)

            # Layout lineal horizontal
            pos = {station: (i, 0) for i, station in enumerate(ruta)}

            # Dibujar
            fig, ax = plt.subplots(figsize=(10, 3))
            nx.draw_networkx_nodes(G, pos, node_size=600, node_color="lightblue", edgecolors="black", ax=ax)
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3, edge_color="blue", ax=ax)
            nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold", ax=ax)

            ax.set_title(f"Ruta {origen} → {destino} (⏱ {tiempo} min)", fontsize=12, fontweight="bold")
            ax.axis("off")

            self.visualizer.last_route_fig = fig

            # Integrar con tkinter
            canvas = FigureCanvasTkAgg(fig, master=win)
            canvas.get_tk_widget().pack(fill="both", expand=True)
            canvas.draw()

        else:
            messagebox.showerror("Error", "No existe ruta entre esas estaciones")



    def _on_save(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".png",
                                                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                                                title="Guardar Imagen")
        if filepath:
            # Si ya hay una ruta generada, guarda esa
            if self.visualizer.last_route_fig:
                success = self.visualizer.save_route(filepath, route_only=True)
            else:
                success = self.visualizer.save_route(filepath, route_only=False)

            if success:
                messagebox.showinfo("Éxito", f"Imagen guardada en:\n{filepath}")
            else:
                messagebox.showwarning("Atención", "No hay gráfico para guardar")


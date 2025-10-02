import networkx as nx


class MetroGraph:
    def __init__(self):
        self.graph = nx.Graph()
        self._build_graph()

    def _build_graph(self):
        # =========================
        # Conexiones de estaciones
        # =========================
        conexiones = {
            # Línea A
            "Niquía": {"Bello": 2},
            "Bello": {"Niquía": 2, "Madera": 2},
            "Madera": {"Bello": 2, "Acevedo": 2},
            "Acevedo": {"Madera": 2, "Tricentenario": 2, "Andalucía": 3, "SENA": 2},
            "Tricentenario": {"Acevedo": 2, "Caribe": 2},
            "Caribe": {"Tricentenario": 2, "Universidad": 2, "Villa de Aburrá": 3},
            "Universidad": {"Caribe": 2, "Hospital": 2},
            "Hospital": {"Universidad": 2, "Prado": 2, "Ruta N U de A": 2},
            "Prado": {"Hospital": 2, "Parque Berrío": 2, "Catedral": 2},
            "Parque Berrío": {"Prado": 2, "San Antonio": 2},
            "San Antonio": {"Parque Berrío": 2, "Alpujarra": 2, "Cisneros": 3, "San José": 2},
            "Alpujarra": {"San Antonio": 2, "Exposiciones": 2},
            "Exposiciones": {"Alpujarra": 2, "Industriales": 2},
            "Industriales": {"Exposiciones": 2, "Poblado": 3, "Nutibara": 2, "Barrio Colombia": 2},
            "Poblado": {"Industriales": 3, "Aguacatala": 2},
            "Aguacatala": {"Poblado": 2, "Ayurá": 2},
            "Ayurá": {"Aguacatala": 2, "Envigado": 2},
            "Envigado": {"Ayurá": 2, "Itagüí": 3},
            "Itagüí": {"Envigado": 3, "Sabaneta": 2},
            "Sabaneta": {"Itagüí": 2, "La Estrella": 3},
            "La Estrella": {"Sabaneta": 3},

            # Línea B
            "Cisneros": {"San Antonio": 3, "Suramericana": 2},
            "Suramericana": {"Cisneros": 2, "Estadio": 2},
            "Estadio": {"Suramericana": 2, "Floresta": 2},
            "Floresta": {"Estadio": 2, "Santa Lucía": 2},
            "Santa Lucía": {"Floresta": 2, "San Javier": 3},
            "San Javier": {"Santa Lucía": 3, "Juan XXIII": 3},

            # Línea J
            "Juan XXIII": {"San Javier": 3, "Vallejuelos": 2},
            "Vallejuelos": {"Juan XXIII": 2, "La Aurora": 2},
            "La Aurora": {"Vallejuelos": 2},

            # Tranvía T-A
            "San José": {"San Antonio": 2, "Pabellón del Agua": 2, "Barrio Colón": 2},
            "Pabellón del Agua": {"San José": 2, "Bicentenario": 2},
            "Bicentenario": {"Pabellón del Agua": 2, "Buenos Aires": 2},
            "Buenos Aires": {"Bicentenario": 2, "Miraflores": 2},
            "Miraflores": {"Buenos Aires": 2, "Alejandro Echavarría": 2, "Miraflores M": 2},
            "Alejandro Echavarría": {"Miraflores": 2, "Villa Sierra": 2},
            "Villa Sierra": {"Alejandro Echavarría": 2, "San Mateo": 2, "Las Torres": 2},
            "San Mateo": {"Villa Sierra": 2},

            # Cable H
            "Las Torres": {"Villa Sierra": 2, "Enciso": 2},
            "Enciso": {"Las Torres": 2, "La Sierra": 2},
            "La Sierra": {"Enciso": 2},

            # Cable M
            "Miraflores M": {"Miraflores": 2, "Trece de Noviembre": 2},
            "Trece de Noviembre": {"Miraflores M": 2},

            # Cable K
            "Andalucía": {"Acevedo": 3, "Popular": 2},
            "Popular": {"Andalucía": 2, "Santo Domingo": 2},
            "Santo Domingo": {"Popular": 2, "Arví": 10},
            "Arví": {"Santo Domingo": 10},

            # Cable P
            "SENA": {"Acevedo": 2, "Doce de Octubre": 2},
            "Doce de Octubre": {"SENA": 2, "El Progreso": 2},
            "El Progreso": {"Doce de Octubre": 2},

            # Línea O
            "Villa de Aburrá": {"Caribe": 3, "Santa Gema": 2},
            "Santa Gema": {"Villa de Aburrá": 2, "Laureles": 2},
            "Laureles": {"Santa Gema": 2, "Los Pinos": 2},
            "Los Pinos": {"Laureles": 2, "Calasanz": 2},
            "Calasanz": {"Los Pinos": 2, "Los Colores": 2},
            "Los Colores": {"Calasanz": 2, "Facultad de Minas": 2},
            "Facultad de Minas": {"Los Colores": 2, "Ciudadela Universitaria": 2},
            "Ciudadela Universitaria": {"Facultad de Minas": 2, "Pilarica": 2},
            "Pilarica": {"Ciudadela Universitaria": 2, "Córdoba": 2},
            "Córdoba": {"Pilarica": 2, "Universal": 2},
            "Universal": {"Córdoba": 2, "La Palma": 2},
            "La Palma": {"Universal": 2},

            # Línea de buses 1
            "U de M": {"Los Alpes": 2},
            "Los Alpes": {"U de M": 2, "Parque Belén": 2},
            "Parque Belén": {"Los Alpes": 2, "Rosales": 2},
            "Rosales": {"Parque Belén": 2, "Fátima": 2},
            "Fátima": {"Rosales": 2, "Nutibara": 2},
            "Nutibara": {"Fátima": 2, "Plaza Mayor": 2, "Industriales": 2},
            "Plaza Mayor": {"Nutibara": 2, "Minorista": 2},
            "Minorista": {"Plaza Mayor": 2, "Chagualo": 2},
            "Chagualo": {"Minorista": 2, "Ruta N U de A": 2},
            "Ruta N U de A": {"Chagualo": 2, "Hospital": 2},
            "Palos Verdes": {"Ruta N U de A": 2, "Gardel": 2},
            "Gardel": {"Palos Verdes": 2, "Manrique": 2},
            "Manrique": {"Gardel": 2, "Las Esmeraldas": 2},
            "Las Esmeraldas": {"Manrique": 2, "Berlin": 2},
            "Berlin": {"Las Esmeraldas": 2, "Parque Aranjuez": 2},
            "Parque Aranjuez": {"Berlin": 2},

            # Línea de buses 2
            "Barrio Colombia": {"Industriales": 2, "Perpetuo Socorro": 2},
            "Perpetuo Socorro": {"Barrio Colombia": 2, "Barrio Colón": 2},
            "Barrio Colón": {"Perpetuo Socorro": 2, "San José": 2},
            "La Playa": {"Barrio Colón": 2, "Catedral": 2},
            "Catedral": {"La Playa": 2, "Prado": 2},
        }

        # construir grafo bidireccional
        for estacion, conexiones_est in conexiones.items():
            self.graph.add_node(estacion)
            for destino, tiempo in conexiones_est.items():
                self.graph.add_node(destino)
                self.graph.add_edge(estacion, destino, weight=tiempo)

    def get_graph(self):
        return self.graph

    def get_stations(self):
        return list(self.graph.nodes)

class MetroLayout:
    def __init__(self):
        self.pos = self._build_positions()

    def _build_positions(self):
        """Coordenadas organizadas del mapa Metro Medellín"""
        return {
            # Línea A (vertical)
            "Niquía": (0, 20), "Bello": (0, 19), "Madera": (0, 18),
            "Acevedo": (0, 17), "Tricentenario": (0, 16), "Caribe": (0, 15),
            "Universidad": (0, 14), "Hospital": (0, 13), "Prado": (0, 12),
            "Parque Berrío": (0, 11), "San Antonio": (0, 10),
            "Alpujarra": (0, 9), "Exposiciones": (0, 8), "Industriales": (0, 7),
            "Poblado": (0, 6), "Aguacatala": (0, 5), "Ayurá": (0, 4),
            "Envigado": (0, 3), "Itagüí": (0, 2), "Sabaneta": (0, 1),
            "La Estrella": (0, 0),

            # Línea B
            "Cisneros": (-1, 10), "Suramericana": (-2, 10),
            "Estadio": (-3, 10), "Floresta": (-4, 10),
            "Santa Lucía": (-5, 10), "San Javier": (-6, 10),

            # Línea J
            "Juan XXIII": (-7, 11), "Vallejuelos": (-8, 12), "La Aurora": (-9, 13),

            # Tranvía T-A
            "San José": (1, 8), "Pabellón del Agua": (2, 8),
            "Bicentenario": (3, 8), "Buenos Aires": (4, 8),
            "Miraflores": (5, 8), "Alejandro Echavarría": (6, 8),
            "Villa Sierra": (7, 8), "San Mateo": (8, 8),

            # Cable K
            "Andalucía": (1, 18), "Popular": (2, 19),
            "Santo Domingo": (3, 20), "Arví": (4, 21),

            # Cable H
            "Las Torres": (7, 9), "Enciso": (8, 10), "La Sierra": (9, 11),

            # Cable M
            "Miraflores M": (5, 9), "Trece de Noviembre": (6, 10),

            # Cable P
            "SENA": (-1, 17), "Doce de Octubre": (-2, 18), "El Progreso": (-3, 19),

            # Línea O
            "Villa de Aburrá": (-1, 14), "Santa Gema": (-2, 13),
            "Laureles": (-3, 12), "Los Pinos": (-4, 11),
            "Calasanz": (-5, 11), "Los Colores": (-6, 11),
            "Facultad de Minas": (-7, 11), "Ciudadela Universitaria": (-8, 11),
            "Pilarica": (-9, 11), "Córdoba": (-10, 11),
            "Universal": (-11, 11), "La Palma": (-12, 11),

            # Buses Línea 1
            "U de M": (-6, 5), "Los Alpes": (-5, 5), "Parque Belén": (-4, 5),
            "Rosales": (-3, 5), "Fátima": (-2, 5), "Nutibara": (-1, 5),
            "Plaza Mayor": (0, 5), "Minorista": (1, 5), "Chagualo": (2, 5),
            "Ruta N U de A": (3, 5), "Palos Verdes": (4, 5), "Gardel": (5, 5),
            "Manrique": (6, 5), "Las Esmeraldas": (7, 5),
            "Berlin": (8, 5), "Parque Aranjuez": (9, 5),

            # Buses Línea 2
            "Barrio Colombia": (0, 4), "Perpetuo Socorro": (1, 4),
            "Barrio Colón": (2, 4), "La Playa": (3, 4), "Catedral": (4, 4),
        }

    def get_positions(self):
        return self.pos

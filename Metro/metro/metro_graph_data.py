class MetroGraphData:
    def __init__(self):
        self.edges_by_line = self._build_edges()

    def _build_edges(self):
        return {
            "A": [("Niquía", "Bello"), ("Bello", "Madera"), ("Madera", "Acevedo"),
                  ("Acevedo", "Tricentenario"), ("Tricentenario", "Caribe"),
                  ("Caribe", "Universidad"), ("Universidad", "Hospital"),
                  ("Hospital", "Prado"), ("Prado", "Parque Berrío"),
                  ("Parque Berrío", "San Antonio"), ("San Antonio", "Alpujarra"),
                  ("Alpujarra", "Exposiciones"), ("Exposiciones", "Industriales"),
                  ("Industriales", "Poblado"), ("Poblado", "Aguacatala"),
                  ("Aguacatala", "Ayurá"), ("Ayurá", "Envigado"),
                  ("Envigado", "Itagüí"), ("Itagüí", "Sabaneta"),
                  ("Sabaneta", "La Estrella")],

            "B": [("San Antonio", "Cisneros"), ("Cisneros", "Suramericana"),
                  ("Suramericana", "Estadio"), ("Estadio", "Floresta"),
                  ("Floresta", "Santa Lucía"), ("Santa Lucía", "San Javier")],

            "J": [("San Javier", "Juan XXIII"), ("Juan XXIII", "Vallejuelos"),
                  ("Vallejuelos", "La Aurora")],

            "T-A": [("San Antonio", "San José"), ("San José", "Pabellón del Agua"),
                    ("Pabellón del Agua", "Bicentenario"), ("Bicentenario", "Buenos Aires"),
                    ("Buenos Aires", "Miraflores"), ("Miraflores", "Alejandro Echavarría"),
                    ("Alejandro Echavarría", "Villa Sierra"), ("Villa Sierra", "San Mateo")],

            "K": [("Acevedo", "Andalucía"), ("Andalucía", "Popular"),
                  ("Popular", "Santo Domingo"), ("Santo Domingo", "Arví")],

            "H": [("Villa Sierra", "Las Torres"), ("Las Torres", "Enciso"),
                  ("Enciso", "La Sierra")],

            "M": [("Miraflores", "Miraflores M"), ("Miraflores M", "Trece de Noviembre")],

            "P": [("Acevedo", "SENA"), ("SENA", "Doce de Octubre"),
                  ("Doce de Octubre", "El Progreso")],

            "O": [("Caribe", "Villa de Aburrá"), ("Villa de Aburrá", "Santa Gema"),
                  ("Santa Gema", "Laureles"), ("Laureles", "Los Pinos"),
                  ("Los Pinos", "Calasanz"), ("Calasanz", "Los Colores"),
                  ("Los Colores", "Facultad de Minas"),
                  ("Facultad de Minas", "Ciudadela Universitaria"),
                  ("Ciudadela Universitaria", "Pilarica"),
                  ("Pilarica", "Córdoba"), ("Córdoba", "Universal"),
                  ("Universal", "La Palma")],

            "B1": [("U de M", "Los Alpes"), ("Los Alpes", "Parque Belén"),
                   ("Parque Belén", "Rosales"), ("Rosales", "Fátima"),
                   ("Fátima", "Nutibara"), ("Nutibara", "Plaza Mayor"),
                   ("Plaza Mayor", "Minorista"), ("Minorista", "Chagualo"),
                   ("Chagualo", "Ruta N U de A"), ("Ruta N U de A", "Palos Verdes"),
                   ("Palos Verdes", "Gardel"), ("Gardel", "Manrique"),
                   ("Manrique", "Las Esmeraldas"), ("Las Esmeraldas", "Berlin"),
                   ("Berlin", "Parque Aranjuez")],

            "B2": [("Nutibara", "Barrio Colombia"), ("Barrio Colombia", "Perpetuo Socorro"),
                   ("Perpetuo Socorro", "Barrio Colón"), ("Barrio Colón", "La Playa"),
                   ("La Playa", "Catedral"), ("Catedral", "Prado"),
                   ("Prado", "Palos Verdes"), ("Palos Verdes", "Gardel"),
                   ("Gardel", "Manrique"), ("Manrique", "Las Esmeraldas"),
                   ("Las Esmeraldas", "Berlin"), ("Berlin", "Parque Aranjuez")],
        }

    def get_edges(self):
        return self.edges_by_line

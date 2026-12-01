from dataclasses import dataclass
from model.filiale import Filiale

@dataclass
class Collegamento:
    filiale_1: Filiale
    filiale_2: Filiale
    importo_medio: float

    def __str__(self):
        return f"[{self.filiale_1} -> {self.filiale_2}] -- Importo medio per bonifico: € {self.importo_medio:.2f}"
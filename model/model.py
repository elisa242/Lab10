from database.dao import DAO
import networkx as nx
from model.filiale import Filiale

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G = nx.Graph()
        self._filiali_by_id = {}

        filiali = DAO.get_all_filiali()
        self._nodes = filiali

        for f in filiali:
            if isinstance(f, dict):
                f_id = f["id"]
                nodo = Filiale(
                    id=f["id"],
                    codice=f.get("codice", ""),
                    nome=f.get("nome", ""),
                    citta=f.get("citta", ""),
                    provincia=f.get("provincia", ""),
                    latitudine=f.get("latitudine", 0.0),
                    longitudine=f.get("longitudine", 0.0),
                )
            else:
                f_id = f.id
                nodo = f

            self._filiali_by_id[f_id] = nodo
            self.G.add_node(nodo)

        collegamenti = DAO.get_collegamenti_aggregati()
        archi_validi = []

        for row in collegamenti:
            f1 = self._filiali_by_id.get(row["f1_id"])
            f2 = self._filiali_by_id.get(row["f2_id"])
            somma = row["somma_importi"]
            conteggio = row["num_bonifici"]

            if f1 is not None and f2 is not None and conteggio > 0:
                importo_medio = float(somma) / float(conteggio)
                if importo_medio >= threshold:
                    self.G.add_edge(f1, f2, weight=importo_medio)
                    archi_validi.append((f1, f2, {"weight": importo_medio}))

        self._edges = archi_validi




    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))

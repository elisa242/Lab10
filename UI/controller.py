import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """

        valore_testo = (
            self._view.importo_medio_minimo.value.strip()
            if self._view.importo_medio_minimo.value is not None
            else ""
        )

        if not valore_testo:
            self._view.show_alert("Inserire un valore numerico per l'importo medio minimo.")
            return

        try:
            soglia = float(valore_testo.replace(",", "."))
        except ValueError:
            self._view.show_alert("L'importo inserito non è valido: inserire un numero.")
            return

        if soglia < 0:
            self._view.show_alert("L'importo soglia deve essere maggiore o uguale a 0.")
            return

        self._model.costruisci_grafo(soglia)

        num_filiali = self._model.get_num_nodes()
        num_collegamenti = self._model.get_num_edges()
        edges = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {num_filiali}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {num_collegamenti}")
        )

        for idx, (u, v, attrs) in enumerate(edges, start=1):
            peso = attrs.get("weight", 0.0)
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{idx}) [{u} -> {v}] -- Importo medio per bonifico: € {peso:.2f}")
            )

        self._view.update()
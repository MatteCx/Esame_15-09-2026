import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        try:
            nmflights = int(self._view.txtNumVoliMinimo.value)
        except ValueError:
            self._view.show_alert("Inserire un numero intero")
            return
        if nmflights <= 0:
            self._view.show_alert("Inserire un numero maggiore di 0")
            return
        self._model.buildgraph(nmflights)
        self._view.txt_result.controls.clear()
        self._view.ddStatoPartenza.options = []
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {self._model.numb_of_nodes()} nodi, {self._model.numb_of_edges()} archi"))
        self.popoladd()
        self._view.ddStatoPartenza.disabled = False
        self._view.btnStatiRaggiungibili.disabled = False
        self._view.txt_result.update()
        self._view.ddStatoPartenza.update()
        self._view.update_page()

    def popoladd(self):
        for el in self._model.nodes:
            self._view.ddStatoPartenza.options.append(ft.DropdownOption(key= el, text= el))

    def handle_statiRaggiungibili(self, e):
        point = self._view.ddStatoPartenza.value
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Stati raggiungibili da {point}:"))
        for el in self._model.neighbors(point):
            self._view.txt_result.controls.append(ft.Text(f"{el[0]} - {el[1]}"))
        self._view.txtNumStati.disabled = False
        self._view.btnCercaItinerario.disabled = False

    def handle_cercaItinerario(self, e):
        max = int(self._model.numb_of_nodes())
        try:
            n = int(self._view.txtNumStati.value)
        except ValueError:
            self._view.show_alert("Inserire un numero intero")
            return
        if n < 3 or n > 6 or n > max:
            self._view.show_alert("Inserire un numero valido ")
            return
        self._view.txt_result.controls.clear()
        starting_point = self._view.ddStatoPartenza.value
        sol, tot = self._model.best_path(starting_point, n)
        for el in sol:
            self._view.txt_result.controls.append(ft.Text(f"{el[0]}: {el[1]}"))
        self._view.txt_result.controls.append(ft.Text(f"Punteggio complessivo: {tot}"))

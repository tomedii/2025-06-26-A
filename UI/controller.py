import flet as ft
from database.DAO import DAO

class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self.testi = []

    def getAllDates(self):
        date = DAO.getAllDates()
        for d in date:
            self._view._ddYear1.options.append(ft.dropdown.Option(d))
            self._view._ddYear2.options.append(ft.dropdown.Option(d))

    def handleBuildGraph(self, e):

        self._model.buildGraph()
        d1 = self._view._ddYear1.value
        d2 = self._view._ddYear2.value

        try:
            if d2 < d1:
                self.testi.append(ft.Text(f"rinserire le date, {d2} deve esseremaggiore di {d1}"))
                self.stamp(self.testi)
            else:
                pass
        except Exception:
            print("errore")

        nodi, archi = self._model.addAllEdges(d1, d2)
        self.testi.append(ft.Text(f"il grafo ha {nodi} nodi e {archi} archi"))
        self.stamp(self.testi)


    def handlePrintDetails(self, e):
        pass

    def handleCercaDreamChampionship(self, e):
        pass

    def stamp(self, testi):
        row = ft.Row([self.testi[0]], alignment=ft.MainAxisAlignment.START)
        self._view._page.controls.append(row)
        self._view._page.update()
        self.testi.clear()


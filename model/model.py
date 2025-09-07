from UI import controller
from database.DAO import DAO
import networkx as nx
graph = nx.Graph

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._idMapTrack = {}
        self.circuiti = DAO.getAllNodes()
        for c in self.circuiti:
            self._idMapTrack[c.circuitId] = c

    def buildGraph(self):
        nodes = DAO.getAllNodes()
        self._graph.add_nodes_from(nodes)

    def addAllEdges(self, d1, d2):
        alledges = DAO.getAllCircuits(d1, d2)

        corse = []
        for n in alledges:
            corse.append(n.races)

        piloti = DAO.getPilots(corse)

        #aggiunta dati piloti
        aggiunta = []
        for n in alledges:
            print(n["races"], " n;")
            for p in piloti:
                print(p, "p;")
                if n.raceId == p["races"]:
                    print(p, " cè")
                    aggiunta.append(p)
                else:
                    print(p, " cè")

            self._graph.nodes[n.circuitId]["piloti"].append(aggiunta)
            #self._graph.nodes[n.circuitId].setdefault("piloti", []).extend(aggiunta)
            aggiunta = []

        # for e1 in alledges:
        #     if e1.circuitId in self._graph:
        #         for e2 in alledges:
        #             if e2.year in self._graph:
        #                 if e2.circuitId == e1.circuitId:
        #                     if self._graph.has_edge(e1.circuitId, e2.circuitId):
        #                         pass
        #                     else:
        #                         p = 0
        #                         for i in
        #                         self._graph.add_edge(e1.circuitId, e2.circuitId, weight=1)

        return self._graph.number_of_nodes(), self._graph.number_of_edges()









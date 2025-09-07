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
        for c in alledges:
            #print(n["races"], " n;")
            for p in piloti:
                #print(p, "p;")
                if c.raceId == p["raceId"]: #############  p["races"]
                    #print(p, " cè")
                    aggiunta.append(p)
                #else:
                    #print(p, " cè")

            #self._graph.nodes[c.circuitId]["piloti"].append(aggiunta) per aggiungere con proprietà preesistente
            self._graph.nodes[c.circuitId].setdefault("piloti", []).extend(aggiunta)
            aggiunta = []


        #edges creazione
        p = 0
        for e1 in alledges:
            for e2 in alledges:
                for y in e1.raceIdYear:
                    if any(y[1] == c.raceIdYear[1] for c in e2):
                        for k1 in e1.raceIdYear:
                            p += 1
                        for k2 in e2.raceIdYear:
                            p += 1

                if self._graph.has_edge(e1.circuitId, e2.circuitId):
                    pass
                else:
                    self._graph.add_edge(e1.circuitId, e2.circuitId, weight=p)
                    p = 0

        return self._graph.number_of_nodes(), self._graph.number_of_edges()









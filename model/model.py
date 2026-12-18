import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self.nodes = None #lista semplice
        self.edges = None #lista di dizionari
        self._graph = nx.DiGraph()
        self.max_states = 0
        self.starting_point = None
        self.best_score = 0
        self.best_solution = []

    def buildgraph(self, nv):
        self._graph.clear()
        nodes = set(DAO.get_all_states(nv))
        self._graph.add_nodes_from(nodes)
        edges = DAO.get_all_connections()
        for edge in edges:
            if edge['start'] in nodes and edge['arrive'] in nodes:
                self._graph.add_edge(edge['start'], edge['arrive'], weight=edge['totflights'])
        #Ho preferito non delegare alla query sql l'onere di selezionare SOLO gli aeroporti nei paesi validi
        #avrebbe complciato troppo la query.
        #Grafo creato correttamente
        self.nodes = self._graph.nodes()
        self.edges = self._graph.edges()

    def numb_of_nodes(self):
        return self._graph.number_of_nodes()

    def numb_of_edges(self):
        return self._graph.number_of_edges()

    def neighbors(self, point):
        return [(el, self._graph[point][el]['weight']) for el in self._graph.neighbors(point)]

    def best_path(self, sp, n):
        self.max_states = n
        self.starting_point = sp
        self.best_solution = [sp]
        self.recursion(sp, [sp],  0)
        lista = []
        for i in range(n): #dimensione di best_solution: n+1
            lista.append((f"{self.best_solution[i]} -> {self.best_solution[i+1]}", self._graph[self.best_solution[i]][self.best_solution[i+1]]['weight']))
        return lista, self.best_score

    def recursion(self, point, ps, punteggio):
        if len(ps) == self.max_states:
            if self._graph.has_edge(point, self.starting_point):
                ps.append(self.starting_point)
                punteggio += int(self._graph[point][self.starting_point]['weight'])
                if punteggio > self.best_score:
                    self.best_score = punteggio
                    self.best_solution = ps.copy()
                ps.pop()
            return
        visitable = set(self._graph.neighbors(point)) - set(ps)
        for el in visitable:
            delta = int(self._graph[point][el]['weight'])
            ps.append(el)
            self.recursion(el, ps, punteggio + delta)
            ps.pop()

    #da correggere la ricorsione, taglia qualche ramo di troppo, da debuggare
import json
from utils import dijkstra

class NavigationAgent:
    def __init__(self, graph_file):
        with open(graph_file) as f:
            self.graph = json.load(f)

    def find_route(self, start, end):
        cost, path = dijkstra(self.graph, start, end)
        return cost, path
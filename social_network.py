import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class SocialNetwork:

    def __init__(self):
        self.graph = nx.Graph()

    # -------- Add User --------
    def add_user(self, user):
        self.graph.add_node(user)

    # -------- Add Friendship --------
    def add_friendship(self, u1, u2):
        self.graph.add_edge(u1, u2)

    # -------- Mutual Friends --------
    def mutual_friends(self, u1, u2):
        mutual = list(nx.common_neighbors(self.graph, u1, u2))
        print("Mutual Friends:", mutual)

    # -------- Shortest Path --------
    def shortest_path(self, u1, u2):
        try:
            path = nx.shortest_path(self.graph, u1, u2)
            print("Shortest Connection:", " → ".join(path))
        except:
            print("No connection")

    # -------- Smart Friend Recommendation --------
    def recommend_friends(self, user):
        scores = {}

        for friend in self.graph.neighbors(user):
            for fof in self.graph.neighbors(friend):
                if fof != user and not self.graph.has_edge(user, fof):
                    scores[fof] = scores.get(fof, 0) + 1

        recommendations = sorted(scores.items(),
                                 key=lambda x: x[1],
                                 reverse=True)

        print("Recommended Friends:")
        for person, score in recommendations:
            print(person, "(mutual friends:", score, ")")

    # -------- Visualization --------
    def visualize(self):
        plt.figure(figsize=(7, 7))
        nx.draw(
            self.graph,
            with_labels=True,
            node_color="orange",
            node_size=2000,
            font_size=10
        )
        plt.title("Social Network Graph")
        plt.show()


# -------- MAIN --------
sn = SocialNetwork()

users = ["aliya", "parveen", "sameena", "rubeena", "niha", "zoya"]

for u in users:
    sn.add_user(u)

sn.add_friendship("aliya", "parveen")
sn.add_friendship("aliya", "sameena")
sn.add_friendship("sameena", "rubeena")
sn.add_friendship("zoya", "niha")
sn.add_friendship("rubeena", "zoya")

sn.mutual_friends("aliya", "sameena")
sn.shortest_path("aliya", "parveen")
sn.recommend_friends("aliya")

sn.visualize()
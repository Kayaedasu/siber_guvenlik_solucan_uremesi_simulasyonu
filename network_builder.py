import networkx as nx
import random
#kaç bilgisayar var 15 seçildi
#bu bilgisayarlar nasıl bağlı
#hangisi güvenli hangisi açık
def create_network(num_nodes=15, connection_prob=0.2, vulnerable_ratio=0.6):
    G = nx.erdos_renyi_graph(num_nodes, connection_prob)
#infected=false bulaşmamış
#patched=yamalı mı güvenli mi
#isolated=ağdan koparılmamış
    for node in G.nodes():
        G.nodes[node]["infected"] = False
        G.nodes[node]["patched"] = random.random() > vulnerable_ratio
        G.nodes[node]["isolated"] = False

    return G
#Ağdaki bilgisayrlar hazırlandı
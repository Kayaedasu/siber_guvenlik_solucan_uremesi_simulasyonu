import random

#ağdaki rastgele bilgisayar seçlip bulaştı
def infect_initial_node(G):
    first_node = random.choice(list(G.nodes()))
    G.nodes[first_node]["infected"] = True
    return first_node


def simulate_step(G, infection_probability=0.4, detection_probability=0.3):
    new_infections = []
    isolated_nodes = []

    infected_nodes = [
        node for node in G.nodes()
        if G.nodes[node]["infected"] and not G.nodes[node]["isolated"]
    ]

    for node in infected_nodes:
        neighbors = G.neighbors(node)

        for neighbor in neighbors:
            if G.nodes[neighbor]["isolated"]:
                continue

            if G.nodes[neighbor]["infected"]:
                continue

            if G.nodes[neighbor]["patched"]:
                continue
#enfekte çevresine bakıyor
#komşu güvenliyse bulaşma yok
#enfekteyse tekrar bulaşmıyor
#komnşu açıksa bulaşma ihtimali var
            if random.random() < infection_probability:
                new_infections.append(neighbor)

        # 🔥 IDS tespiti (şüpheli yayılım)
        if random.random() < detection_probability:
            isolated_nodes.append(node)

            #güvenlik sistemi süpheli (enfekte olanı)tespit edip ağdan ayırıyor

    # enfekte et
    for node in new_infections:
        G.nodes[node]["infected"] = True

    # izolasyon uygula
    for node in isolated_nodes:
        G.nodes[node]["isolated"] = True

    return len(new_infections), len(isolated_nodes)
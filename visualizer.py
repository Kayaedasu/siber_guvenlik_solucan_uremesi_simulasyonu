import matplotlib.pyplot as plt
import networkx as nx


def draw_network(G, title="Ağ Durumu"):
    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(G, seed=42)

    node_colors = []
    for node in G.nodes():
        if G.nodes[node]["isolated"]:
            node_colors.append("gray")
        elif G.nodes[node]["infected"]:
            node_colors.append("red")
        elif G.nodes[node]["patched"]:
            node_colors.append("green")
        else:
            node_colors.append("yellow")

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=node_colors,
        node_size=700,
        font_size=10
    )

    plt.title(title)
    plt.show()


def plot_infection_history(infection_counts):
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, len(infection_counts) + 1), infection_counts, marker="o")
    plt.xlabel("Adım")
    plt.ylabel("Toplam Enfekte Düğüm")
    plt.title("Enfeksiyon Yayılım Grafiği")
    plt.grid(True)
    plt.show()
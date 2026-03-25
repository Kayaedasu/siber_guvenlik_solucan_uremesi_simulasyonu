def count_infected(G):
    return sum(1 for node in G.nodes() if G.nodes[node]["infected"])


def count_patched(G):
    return sum(1 for node in G.nodes() if G.nodes[node]["patched"])


def count_vulnerable(G):
    return sum(1 for node in G.nodes() if not G.nodes[node]["patched"])
from network_builder import create_network
from worm_simulator import infect_initial_node, simulate_step
from metrics import count_infected, count_patched, count_vulnerable
from visualizer import draw_network, plot_infection_history


def main():
    G = create_network(num_nodes=15, connection_prob=0.2, vulnerable_ratio=0.6)

    print("Ağ oluşturuldu.")
    print(f"Toplam düğüm sayısı: {len(G.nodes())}")
    print(f"Yamalı düğüm sayısı: {count_patched(G)}")
    print(f"Zafiyetli düğüm sayısı: {count_vulnerable(G)}")

    first = infect_initial_node(G)
    print(f"\nİlk enfekte düğüm: {first}")

    draw_network(G, title="Başlangıç Durumu")

    steps = 10
    infection_counts = []

    for step in range(steps):
        new_inf, isolated = simulate_step(
            G,
            infection_probability=0.4,
            detection_probability=0.3
        )

        total = count_infected(G)
        infection_counts.append(total)

        print(
            f"Adım {step + 1}: Yeni enfekte = {new_inf}, İzole edilen = {isolated}, Toplam enfekte = {total}"
        )

    print("\nSimülasyon bitti.")
    print("Enfeksiyon geçmişi:", infection_counts)

    draw_network(G, title="Simülasyon Sonu")
    plot_infection_history(infection_counts)


if __name__ == "__main__":
    main()
from network_builder import create_network
from worm_simulator import infect_initial_node, simulate_step
from metrics import count_infected
import matplotlib.pyplot as plt


def run_simulation(detection_probability):
    G = create_network(num_nodes=15, connection_prob=0.2, vulnerable_ratio=0.6)
    infect_initial_node(G)

    infection_counts = []

    for _ in range(10):
        simulate_step(
            G,
            infection_probability=0.4,
            detection_probability=detection_probability
        )
        infection_counts.append(count_infected(G))

    return infection_counts


def main():
    no_ids = run_simulation(0.0)
    low_ids = run_simulation(0.2)
    high_ids = run_simulation(0.6)

    plt.figure(figsize=(8, 5))
    plt.plot(range(1, len(no_ids) + 1), no_ids, marker="o", label="IDS Yok")
    plt.plot(range(1, len(low_ids) + 1), low_ids, marker="o", label="IDS Düşük")
    plt.plot(range(1, len(high_ids) + 1), high_ids, marker="o", label="IDS Güçlü")

    plt.xlabel("Adım")
    plt.ylabel("Enfekte Sayısı")
    plt.title("IDS Etkisi Karşılaştırması")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()
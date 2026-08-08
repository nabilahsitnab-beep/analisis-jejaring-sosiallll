import networkx as nx
import random
import os

# ==============================
# MEMBACA GRAPH
# ==============================

print("Membaca dataset...")

G = nx.read_gexf("data/network.gexf")
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

# ==============================
# CENTRALITY
# ==============================

print("\nMenghitung Betweenness Centrality...")

betweenness = nx.betweenness_centrality(
    G,
    normalized=True
)

print("Menghitung Eigenvector Centrality...")

eigenvector = nx.eigenvector_centrality(
    G,
    max_iter=1000
)

broker = max(
    betweenness,
    key=betweenness.get
)

influential = max(
    eigenvector,
    key=eigenvector.get
)

print("\nSeed Betweenness :", broker)
print("Seed Eigenvector :", influential)

# ==============================
# SIMULASI SIR
# ==============================

def sir_simulation(
    G,
    seed,
    beta=0.05,
    gamma=0.03,
    max_steps=100
):

    susceptible = set(G.nodes())
    infected = {seed}
    recovered = set()

    susceptible.remove(seed)

    history = []

    for step in range(max_steps):

        history.append({
            "step": step,
            "susceptible": len(susceptible),
            "infected": len(infected),
            "recovered": len(recovered),
            "total_informed": len(infected | recovered)
        })

        if len(infected) == 0:
            break

        new_infected = set()
        new_recovered = set()

        # Penyebaran informasi
        for node in infected:

            for neighbor in G.neighbors(node):

                if neighbor in susceptible:

                    if random.random() < beta:
                        new_infected.add(neighbor)

            # Node berhenti menyebarkan
            if random.random() < gamma:
                new_recovered.add(node)

        susceptible -= new_infected
        infected |= new_infected

        infected -= new_recovered
        recovered |= new_recovered

    return history


# ==============================
# MENJALANKAN 3 STRATEGI
# ==============================

random.seed(42)

print("\nMenjalankan simulasi Broker...")

broker_history = sir_simulation(
    G,
    broker
)

print("Menjalankan simulasi Eigenvector...")

eigen_history = sir_simulation(
    G,
    influential
)

random_seed = random.choice(
    list(G.nodes())
)

print("Menjalankan simulasi Random...")

random_history = sir_simulation(
    G,
    random_seed
)

# ==============================
# MENCARI LANGKAH 50%
# ==============================

target = G.number_of_nodes() * 0.50


def find_50_percent(history):

    for row in history:

        if row["total_informed"] >= target:
            return row["step"]

    return None


broker_50 = find_50_percent(broker_history)
eigen_50 = find_50_percent(eigen_history)
random_50 = find_50_percent(random_history)

# ==============================
# HASIL AKHIR
# ==============================

print("\n======================================")
print("HASIL SIMULASI SIR")
print("======================================")

print(
    "Broker seed       :",
    broker,
    "| 50% pada langkah:",
    broker_50
)

print(
    "Eigenvector seed  :",
    influential,
    "| 50% pada langkah:",
    eigen_50
)

print(
    "Random seed       :",
    random_seed,
    "| 50% pada langkah:",
    random_50
)

print("\nCakupan akhir:")

print(
    "Broker      :",
    broker_history[-1]["total_informed"],
    "node"
)

print(
    "Eigenvector :",
    eigen_history[-1]["total_informed"],
    "node"
)

print(
    "Random      :",
    random_history[-1]["total_informed"],
    "node"
)

# ==============================
# SIMPAN HASIL
# ==============================

os.makedirs(
    "hasil-analisis",
    exist_ok=True
)

with open(
    "hasil-analisis/sir-results.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("HASIL SIMULASI SIR\n")
    file.write("==================\n\n")

    file.write(
        f"Jumlah node: {G.number_of_nodes()}\n"
    )

    file.write(
        f"Jumlah edge: {G.number_of_edges()}\n\n"
    )

    file.write(
        f"Broker seed: {broker}\n"
    )

    file.write(
        f"Broker mencapai 50%: {broker_50}\n"
    )

    file.write(
        f"Broker cakupan akhir: "
        f"{broker_history[-1]['total_informed']}\n\n"
    )

    file.write(
        f"Eigenvector seed: {influential}\n"
    )

    file.write(
        f"Eigenvector mencapai 50%: {eigen_50}\n"
    )

    file.write(
        f"Eigenvector cakupan akhir: "
        f"{eigen_history[-1]['total_informed']}\n\n"
    )

    file.write(
        f"Random seed: {random_seed}\n"
    )

    file.write(
        f"Random mencapai 50%: {random_50}\n"
    )

    file.write(
        f"Random cakupan akhir: "
        f"{random_history[-1]['total_informed']}\n"
    )

print(
    "\nHasil disimpan di "
    "hasil-analisis/sir-results.txt"
)
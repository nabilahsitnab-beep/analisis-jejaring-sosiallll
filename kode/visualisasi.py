import networkx as nx
import matplotlib.pyplot as plt
import os

print("Membaca jaringan...")

G = nx.read_gexf("data/network_communities.gexf")
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

os.makedirs("gambar", exist_ok=True)

print("\nMembuat layout jaringan...")

# Layout
pos = nx.spring_layout(
    G,
    seed=42,
    k=0.15,
    iterations=50
)

# Degree centrality
degree = nx.degree_centrality(G)

# Ukuran node berdasarkan degree
node_sizes = [
    50 + degree[node] * 3000
    for node in G.nodes()
]

# Warna berdasarkan komunitas
communities = [
    G.nodes[node].get("community", 0)
    for node in G.nodes()
]

print("Membuat gambar...")

plt.figure(figsize=(16, 12))

nx.draw_networkx_edges(
    G,
    pos,
    alpha=0.15,
    width=0.5
)

nx.draw_networkx_nodes(
    G,
    pos,
    node_size=node_sizes,
    node_color=communities,
    cmap="tab20",
    alpha=0.8
)

plt.title(
    "Visualisasi Jejaring Komunikasi Organisasi Kemahasiswaan"
)

plt.axis("off")

plt.savefig(
    "gambar/graph-jaringan.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nGambar berhasil dibuat:")
print("gambar/graph-jaringan.png")
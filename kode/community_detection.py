import networkx as nx
import pandas as pd
import os

print("Membaca dataset...")

G = nx.read_gexf("data/network.gexf")
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

print("\nMenjalankan deteksi komunitas Louvain...")

communities = nx.community.louvain_communities(
    G,
    weight="weight",
    seed=42
)

print("Jumlah komunitas :", len(communities))

# Membuat mapping node ke komunitas
community_map = {}

for community_id, community in enumerate(communities):
    for node in community:
        community_map[node] = community_id

# Menghitung jumlah anggota setiap komunitas
community_sizes = []

for community_id, community in enumerate(communities):
    community_sizes.append({
        "Community": community_id,
        "Jumlah Anggota": len(community)
    })

df = pd.DataFrame(community_sizes)

print("\n======================================")
print("HASIL DETEKSI KOMUNITAS")
print("======================================")

print(df.to_string(index=False))

# Menghitung modularity
modularity = nx.community.modularity(
    G,
    communities,
    weight="weight"
)

print(f"\nModularity : {modularity:.6f}")

# Membuat folder hasil
os.makedirs("hasil-analisis", exist_ok=True)

# Menyimpan ukuran komunitas
df.to_csv(
    "hasil-analisis/community-sizes.csv",
    index=False
)

# Menyimpan laporan komunitas
with open(
    "hasil-analisis/community.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("HASIL DETEKSI KOMUNITAS LOUVAIN\n")
    file.write("================================\n")
    file.write(
        f"Jumlah komunitas: {len(communities)}\n"
    )
    file.write(
        f"Modularity: {modularity:.6f}\n\n"
    )

    for row in community_sizes:
        file.write(
            f"Komunitas {row['Community']}: "
            f"{row['Jumlah Anggota']} anggota\n"
        )

# Menambahkan komunitas ke node
nx.set_node_attributes(
    G,
    community_map,
    "community"
)

# Menyimpan graph dengan informasi komunitas
nx.write_gexf(
    G,
    "data/network_communities.gexf"
)

print("\nFile berhasil dibuat:")
print("hasil-analisis/community-sizes.csv")
print("hasil-analisis/community.txt")
print("data/network_communities.gexf")
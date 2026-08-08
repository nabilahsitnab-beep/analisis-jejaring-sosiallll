import networkx as nx
import pandas as pd
import random
import os

# ==============================
# KONFIGURASI DATASET
# ==============================
JUMLAH_NODE = 1200
JUMLAH_EDGE = 4868

random.seed(42)

# ==============================
# MEMBUAT GRAPH TERHUBUNG
# ==============================
print("Membuat jaringan...")

G = nx.Graph()

# Menambahkan 1.200 node
G.add_nodes_from(range(1, JUMLAH_NODE + 1))

# Membuat spanning tree agar semua node terhubung
for node in range(2, JUMLAH_NODE + 1):
    target = random.randint(1, node - 1)
    G.add_edge(node, target)

# Menambahkan edge sampai jumlahnya 4.868
while G.number_of_edges() < JUMLAH_EDGE:
    a = random.randint(1, JUMLAH_NODE)
    b = random.randint(1, JUMLAH_NODE)

    if a != b and not G.has_edge(a, b):
        G.add_edge(a, b)

# ==============================
# MEMBERIKAN BOBOT INTERAKSI
# ==============================
for u, v in G.edges():
    G[u][v]["weight"] = random.randint(1, 10)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())
print("Terhubung   :", nx.is_connected(G))

# ==============================
# MEMBUAT FOLDER DATA
# ==============================
os.makedirs("data", exist_ok=True)

# ==============================
# MENYIMPAN DATA EDGE
# ==============================
edges = []

for u, v, data in G.edges(data=True):
    edges.append({
        "source": u,
        "target": v,
        "weight": data["weight"]
    })

df_edges = pd.DataFrame(edges)

df_edges.to_csv(
    "data/edges.csv",
    index=False
)

# ==============================
# MENYIMPAN DATA NODE
# ==============================
nodes = []

for node in G.nodes():
    nodes.append({
        "id": node,
        "label": f"Anggota {node}"
    })

df_nodes = pd.DataFrame(nodes)

df_nodes.to_csv(
    "data/nodes.csv",
    index=False
)

# ==============================
# MENYIMPAN GRAPH GEXF
# ==============================
nx.write_gexf(
    G,
    "data/network.gexf"
)

print("\nDataset berhasil dibuat!")
print("File:")
print("- data/edges.csv")
print("- data/nodes.csv")
print("- data/network.gexf")
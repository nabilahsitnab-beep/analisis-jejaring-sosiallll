import networkx as nx
import pandas as pd
import os

# ==============================
# MEMBACA DATASET
# ==============================
print("Membaca dataset...")

G = nx.read_gexf("data/network.gexf")

# Pastikan node menjadi string/int sesuai kebutuhan
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

# ==============================
# PERHITUNGAN CENTRALITY
# ==============================

print("\nMenghitung Degree Centrality...")
degree = nx.degree_centrality(G)

print("Menghitung Betweenness Centrality...")
betweenness = nx.betweenness_centrality(
    G,
    normalized=True
)

print("Menghitung Closeness Centrality...")
closeness = nx.closeness_centrality(G)

print("Menghitung Eigenvector Centrality...")
eigenvector = nx.eigenvector_centrality(
    G,
    max_iter=1000
)

# ==============================
# MEMBUAT TABEL HASIL
# ==============================

hasil = pd.DataFrame({
    "Node": list(G.nodes()),
    "Degree Centrality": [
        degree[node] for node in G.nodes()
    ],
    "Betweenness Centrality": [
        betweenness[node] for node in G.nodes()
    ],
    "Closeness Centrality": [
        closeness[node] for node in G.nodes()
    ],
    "Eigenvector Centrality": [
        eigenvector[node] for node in G.nodes()
    ]
})

# ==============================
# MENGURUTKAN HASIL
# ==============================

hasil = hasil.sort_values(
    by="Degree Centrality",
    ascending=False
)

# ==============================
# MEMBUAT FOLDER HASIL
# ==============================

os.makedirs(
    "hasil-analisis",
    exist_ok=True
)

# ==============================
# SIMPAN HASIL
# ==============================

hasil.to_csv(
    "hasil-analisis/centrality.csv",
    index=False
)

# ==============================
# MENAMPILKAN 10 NODE TERATAS
# ==============================

print("\n======================================")
print("10 NODE DENGAN DEGREE TERTINGGI")
print("======================================")

print(
    hasil[
        [
            "Node",
            "Degree Centrality",
            "Betweenness Centrality",
            "Closeness Centrality",
            "Eigenvector Centrality"
        ]
    ].head(10).to_string(index=False)
)

# ==============================
# NODE TERBAIK SETIAP CENTRALITY
# ==============================

degree_max = max(degree, key=degree.get)
betweenness_max = max(
    betweenness,
    key=betweenness.get
)
closeness_max = max(
    closeness,
    key=closeness.get
)
eigenvector_max = max(
    eigenvector,
    key=eigenvector.get
)

print("\n======================================")
print("NODE DENGAN NILAI CENTRALITY TERTINGGI")
print("======================================")

print(
    "Degree Centrality      :",
    degree_max,
    degree[degree_max]
)

print(
    "Betweenness Centrality :",
    betweenness_max,
    betweenness[betweenness_max]
)

print(
    "Closeness Centrality   :",
    closeness_max,
    closeness[closeness_max]
)

print(
    "Eigenvector Centrality :",
    eigenvector_max,
    eigenvector[eigenvector_max]
)

print("\nHasil disimpan di:")
print("hasil-analisis/centrality.csv")
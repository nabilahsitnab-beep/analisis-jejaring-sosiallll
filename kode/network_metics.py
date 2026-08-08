import networkx as nx
import os

print("Membaca dataset...")

G = nx.read_gexf("data/network.gexf")
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

print("\nMenghitung Network Density...")

density = nx.density(G)

print("Density :", density)

print("\nMenghitung Diameter...")

if nx.is_connected(G):
    diameter = nx.diameter(G)
    average_path = nx.average_shortest_path_length(G)
else:
    largest_component = max(
        nx.connected_components(G),
        key=len
    )

    H = G.subgraph(largest_component).copy()

    diameter = nx.diameter(H)
    average_path = nx.average_shortest_path_length(H)

print("Diameter :", diameter)

print("\nMenghitung Average Path Length...")

print("Average Path Length :", average_path)

print("\nMenghitung Average Clustering Coefficient...")

clustering = nx.average_clustering(
    G,
    weight="weight"
)

print(
    "Average Clustering Coefficient :",
    clustering
)

# Membuat folder hasil
os.makedirs(
    "hasil-analisis",
    exist_ok=True
)

# Menyimpan hasil
with open(
    "hasil-analisis/network-metrics.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("HASIL ANALISIS KARAKTERISTIK JARINGAN\n")
    file.write("=====================================\n\n")

    file.write(
        f"Jumlah Node : {G.number_of_nodes()}\n"
    )

    file.write(
        f"Jumlah Edge : {G.number_of_edges()}\n"
    )

    file.write(
        f"Density : {density:.6f}\n"
    )

    file.write(
        f"Diameter : {diameter}\n"
    )

    file.write(
        f"Average Path Length : {average_path:.6f}\n"
    )

    file.write(
        f"Average Clustering Coefficient : "
        f"{clustering:.6f}\n"
    )

print("\n=====================================")
print("HASIL ANALISIS")
print("=====================================")

print(
    f"Density                       : {density:.6f}"
)

print(
    f"Diameter                      : {diameter}"
)

print(
    f"Average Path Length           : {average_path:.6f}"
)

print(
    f"Average Clustering Coefficient: {clustering:.6f}"
)

print("\nHasil disimpan di:")
print("hasil-analisis/network-metrics.txt")
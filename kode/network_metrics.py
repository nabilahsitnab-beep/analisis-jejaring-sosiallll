import networkx as nx
import os

print("Membaca dataset...")

G = nx.read_gexf("data/network.gexf")
G = nx.Graph(G)

print("Jumlah node :", G.number_of_nodes())
print("Jumlah edge :", G.number_of_edges())

print("\nMenghitung Density...")
density = nx.density(G)

print("Menghitung Diameter...")
diameter = nx.diameter(G)

print("Menghitung Average Path Length...")
average_path_length = nx.average_shortest_path_length(G)

print("Menghitung Average Clustering...")
average_clustering = nx.average_clustering(G)

print("\n======================================")
print("KARAKTERISTIK GLOBAL JARINGAN")
print("======================================")

print(f"Density                    : {density:.6f}")
print(f"Diameter                   : {diameter}")
print(f"Average Path Length        : {average_path_length:.6f}")
print(f"Average Clustering         : {average_clustering:.6f}")

os.makedirs("hasil-analisis", exist_ok=True)

with open(
    "hasil-analisis/network-metrics.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("KARAKTERISTIK GLOBAL JARINGAN\n")
    file.write("==============================\n")
    file.write(f"Jumlah Node: {G.number_of_nodes()}\n")
    file.write(f"Jumlah Edge: {G.number_of_edges()}\n")
    file.write(f"Density: {density:.6f}\n")
    file.write(f"Diameter: {diameter}\n")
    file.write(
        f"Average Path Length: {average_path_length:.6f}\n"
    )
    file.write(
        f"Average Clustering Coefficient: "
        f"{average_clustering:.6f}\n"
    )

print("\nHasil disimpan di:")
print("hasil-analisis/network-metrics.txt")
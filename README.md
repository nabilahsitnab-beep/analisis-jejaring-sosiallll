\# Analisis Jejaring Sosial



\## Analisis Jejaring Komunikasi Organisasi Kemahasiswaan



\*\*Disusun oleh:\*\*  

Siti Nabilah  

2211310080



\*\*Program Studi Teknologi Informasi\*\*  

\*\*Universitas Tangerang Raya\*\*  

\*\*2026\*\*



\---



\## Deskripsi



Repository ini berisi kode program, dataset simulasi, hasil analisis,

dan visualisasi untuk penerapan Social Network Analysis (SNA) pada

jejaring komunikasi organisasi kemahasiswaan.



Analisis dilakukan menggunakan Python dan NetworkX.



Dataset simulasi terdiri dari:



\- 1.200 node

\- 4.868 edge

\- Graf tidak berarah (undirected)

\- Graf berbobot (weighted)

\- Graf terhubung (connected)



\---



\## Struktur Repository



```text

Analisis-Jejaring-Sosial/

│

├── data/

│   ├── edges.csv

│   ├── nodes.csv

│   ├── network.gexf

│   └── network\_communities.gexf

│

├── kode/

│   ├── generate\_graph.py

│   ├── centrality.py

│   ├── network\_metrics.py

│   ├── community\_detection.py

│   ├── sir\_simulation.py

│   └── visualisasi.py

│

├── hasil-analisis/

│   ├── centrality.csv

│   ├── network-metrics.txt

│   ├── community-sizes.csv

│   ├── community.txt

│   └── sir-results.txt

│

├── gambar/

│   └── graph-jaringan.png

│

└── README.md


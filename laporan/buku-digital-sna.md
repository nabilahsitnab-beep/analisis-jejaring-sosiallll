\# BUKU DIGITAL



\# ANALISIS JEJARING SOSIAL

\## (SOCIAL NETWORK ANALYSIS)

\### PADA JEJARING KOMUNIKASI ORGANISASI KEMAHASISWAAN



\*\*Disusun oleh:\*\*



Siti Nabilah  

2211310080



PROGRAM STUDI TEKNOLOGI INFORMASI  

UNIVERSITAS TANGERANG RAYA  

2026



\---



\# KATA PENGANTAR



Buku digital ini disusun sebagai laporan penerapan Social Network

Analysis (SNA) terhadap jejaring komunikasi organisasi

kemahasiswaan.



Analisis dilakukan untuk memahami pola hubungan antaranggota,

mengidentifikasi aktor yang memiliki posisi strategis, menemukan

komunitas dalam jaringan, serta mengetahui pengaruh pemilihan aktor

awal terhadap penyebaran informasi.



Dataset yang digunakan merupakan dataset simulasi dengan 1.200

node dan 4.868 edge. Pengolahan data dilakukan menggunakan Python

dan NetworkX, sedangkan visualisasi jaringan dapat dilakukan

menggunakan NetworkX dan Gephi.



Seluruh kode program, dataset, hasil analisis, dan visualisasi

disediakan pada repository GitHub sebagai dokumentasi proyek.



Semoga buku digital ini dapat memberikan manfaat dan menjadi

referensi dalam memahami penerapan Social Network Analysis pada

jejaring komunikasi organisasi.



\---



\# DAFTAR ISI



1\. BAB I Pendahuluan

2\. BAB II Metodologi

3\. BAB III Hasil dan Pembahasan

4\. BAB IV Analisis dan Interpretasi

5\. BAB V Kesimpulan

6\. Daftar Pustaka

7\. Lampiran



\---



\# BAB I

\# PENDAHULUAN



\## 1.1 Latar Belakang



Komunikasi merupakan bagian penting dalam keberlangsungan sebuah

organisasi kemahasiswaan. Informasi mengenai kegiatan, rapat,

pembagian tugas, dan program kerja harus dapat disampaikan kepada

anggota secara efektif.



Dalam organisasi dengan jumlah anggota yang besar, hubungan

komunikasi dapat membentuk jaringan yang kompleks. Tidak semua

anggota memiliki tingkat koneksi yang sama. Beberapa anggota dapat

memiliki banyak hubungan langsung, sedangkan anggota lain memiliki

koneksi yang lebih sedikit.



Social Network Analysis (SNA) merupakan pendekatan yang dapat

digunakan untuk memetakan dan menganalisis hubungan tersebut secara

kuantitatif.



Melalui SNA dapat diketahui aktor yang memiliki koneksi tinggi,

aktor yang menjadi penghubung antar kelompok, aktor yang relatif

dekat dengan anggota lain, serta aktor yang memiliki hubungan dengan

node-node penting.



Pada penelitian ini dilakukan analisis terhadap dataset simulasi

jejaring komunikasi organisasi kemahasiswaan dengan 1.200 node dan

4.868 edge.



\## 1.2 Rumusan Masalah



1\. Bagaimana merepresentasikan jejaring komunikasi organisasi dalam

&#x20;  bentuk graf?

2\. Siapa aktor yang memiliki posisi penting dalam jaringan?

3\. Bagaimana karakteristik global jaringan?

4\. Apakah terdapat komunitas dalam jaringan?

5\. Bagaimana pengaruh pemilihan node awal terhadap penyebaran

&#x20;  informasi?



\## 1.3 Tujuan



Analisis bertujuan untuk:



1\. Merepresentasikan jaringan komunikasi dalam bentuk graf.

2\. Menghitung berbagai centrality.

3\. Menganalisis struktur global jaringan.

4\. Mendeteksi komunitas menggunakan Louvain.

5\. Melakukan simulasi penyebaran informasi menggunakan SIR.

6\. Membuat visualisasi jaringan.



\---



\# BAB II

\# METODOLOGI



\## 2.1 Dataset



Dataset yang digunakan merupakan dataset simulasi.



| Atribut | Nilai |

|---|---:|

| Node | 1.200 |

| Edge | 4.868 |

| Graf | Undirected |

| Bobot | Weighted |

| Status | Connected |



Node merepresentasikan anggota organisasi, sedangkan edge

merepresentasikan hubungan komunikasi antaranggota.



\## 2.2 Perangkat



Perangkat yang digunakan:



\- Python 3.11.9

\- NetworkX 3.6.1

\- Pandas 3.0.5

\- Matplotlib

\- Gephi

\- Git dan GitHub



\## 2.3 Degree Centrality



Degree Centrality digunakan untuk mengetahui node yang memiliki

jumlah koneksi langsung relatif tinggi.



\## 2.4 Betweenness Centrality



Betweenness Centrality digunakan untuk mengidentifikasi node yang

berada pada banyak jalur terpendek antara node lain.



\## 2.5 Closeness Centrality



Closeness Centrality menunjukkan seberapa dekat suatu node terhadap

node-node lain berdasarkan jarak terpendek.



\## 2.6 Eigenvector Centrality



Eigenvector Centrality mengukur pengaruh node berdasarkan hubungan

dengan node lain yang juga memiliki posisi penting.



\## 2.7 Community Detection



Komunitas dianalisis menggunakan algoritma Louvain.



\## 2.8 Simulasi SIR



Model SIR digunakan untuk mensimulasikan penyebaran informasi.



Status node terdiri dari:



\- Susceptible

\- Infected

\- Recovered



\---



\# BAB III

\# HASIL DAN PEMBAHASAN



\## 3.1 Representasi Jaringan



Jaringan komunikasi direpresentasikan sebagai graf tidak berarah

(undirected). Hubungan antaranggota dianggap memiliki hubungan dua

arah.



Dataset terdiri dari 1.200 node dan 4.868 edge.



\## 3.2 Centrality



Hasil analisis centrality menunjukkan:



| Metrik | Node Tertinggi | Nilai |

|---|---:|---:|

| Degree Centrality | 39 | 0.015013 |

| Betweenness Centrality | 39 | 0.009060 |

| Closeness Centrality | 39 | 0.315443 |

| Eigenvector Centrality | 39 | 0.078665 |



Berdasarkan hasil tersebut, node 39 memiliki posisi yang sangat

menonjol pada jaringan simulasi karena menjadi node dengan nilai

tertinggi pada keempat metrik yang dihitung.



Node dengan Degree Centrality tinggi memiliki banyak koneksi langsung.

Sementara itu, nilai Betweenness yang tinggi menunjukkan posisi node

yang penting dalam jalur komunikasi.



Closeness yang tinggi menunjukkan kedekatan relatif terhadap anggota

lain. Eigenvector yang tinggi menunjukkan hubungan dengan node-node

lain yang juga memiliki pengaruh.



\## 3.3 Karakteristik Global



Hasil pengukuran karakteristik global jaringan diperoleh dari file:



`hasil-analisis/network-metrics.txt`



\*\*Masukkan hasil aktual dari file tersebut pada tabel berikut.\*\*



| Metrik | Nilai |

|---|---:|

| Density | \[HASIL PROGRAM] |

| Diameter | \[HASIL PROGRAM] |

| Average Path Length | \[HASIL PROGRAM] |

| Average Clustering Coefficient | \[HASIL PROGRAM] |



Nilai density digunakan untuk mengetahui tingkat kepadatan jaringan.

Diameter menunjukkan jarak terjauh dalam jaringan, sedangkan average

path length menunjukkan rata-rata jarak antar-node.



\## 3.4 Deteksi Komunitas



Deteksi komunitas dilakukan menggunakan algoritma Louvain.



Hasil analisis diperoleh dari:



`hasil-analisis/community.txt`



| Informasi | Hasil |

|---|---:|

| Jumlah komunitas | \[HASIL PROGRAM] |

| Modularity | \[HASIL PROGRAM] |



Ukuran masing-masing komunitas dapat dilihat pada:



`hasil-analisis/community-sizes.csv`



Komunitas menunjukkan adanya kelompok node yang memiliki hubungan

lebih kuat dibandingkan hubungan dengan node di luar kelompok.



\## 3.5 Simulasi Penyebaran Informasi



Simulasi SIR dilakukan dengan tiga strategi:



1\. Seed Betweenness.

2\. Seed Eigenvector.

3\. Seed Random.



Hasil simulasi diperoleh dari:



`hasil-analisis/sir-results.txt`



| Strategi | Mencapai 50% | Cakupan Akhir |

|---|---:|---:|

| Betweenness | \[HASIL PROGRAM] | \[HASIL PROGRAM] |

| Eigenvector | \[HASIL PROGRAM] | \[HASIL PROGRAM] |

| Random | \[HASIL PROGRAM] | \[HASIL PROGRAM] |



Hasil ini digunakan untuk mengetahui strategi pemilihan aktor awal

yang paling efektif dalam menyebarkan informasi.



\## 3.6 Visualisasi Jaringan



Visualisasi jaringan dibuat menggunakan NetworkX dan Gephi.



Gambar visualisasi NetworkX:



!\[Visualisasi NetworkX](../gambar/graph-jaringan.png)



Visualisasi Gephi:



!\[Visualisasi Gephi](../gambar/gephi-network.png)



Pada visualisasi, ukuran node dapat digunakan untuk menunjukkan

tingkat konektivitas, sedangkan warna node menunjukkan komunitas.



\---



\# BAB IV

\# ANALISIS DAN INTERPRETASI



\## 4.1 Aktor Strategis



Hasil centrality menunjukkan bahwa node 39 memiliki nilai tertinggi

pada seluruh metrik centrality yang digunakan.



Dalam konteks organisasi, node dengan karakteristik tersebut dapat

dipertimbangkan sebagai aktor strategis dalam distribusi informasi.



Namun, organisasi tidak sebaiknya bergantung hanya pada satu aktor.

Jika node strategis tidak aktif, distribusi informasi dapat mengalami

hambatan.



\## 4.2 Struktur Komunitas



Deteksi komunitas memberikan gambaran mengenai kelompok-kelompok

yang terbentuk dalam jaringan.



Komunitas dengan hubungan internal yang kuat dapat menunjukkan

adanya kelompok komunikasi yang relatif aktif.



\## 4.3 Strategi Penyebaran Informasi



Hasil simulasi SIR dapat digunakan untuk membandingkan efektivitas

pemilihan node awal.



Apabila seed dengan centrality tinggi menghasilkan penyebaran yang

lebih cepat atau lebih luas dibandingkan seed random, maka aktor

tersebut dapat dipertimbangkan sebagai salah satu jalur awal

distribusi informasi.



\## 4.4 Strategi Organisasi



Berdasarkan hasil analisis, organisasi dapat:



1\. Mengidentifikasi anggota dengan centrality tinggi.

2\. Membentuk jalur komunikasi lintas komunitas.

3\. Mengurangi ketergantungan pada satu aktor.

4\. Meningkatkan keterlibatan anggota dengan koneksi rendah.

5\. Menggunakan aktor strategis untuk penyebaran informasi penting.



\---



\# BAB V

\# KESIMPULAN



Berdasarkan hasil analisis Social Network Analysis dapat disimpulkan

bahwa:



1\. Jejaring komunikasi organisasi dapat direpresentasikan dalam

&#x20;  bentuk graf dengan node sebagai anggota dan edge sebagai hubungan

&#x20;  komunikasi.



2\. Dataset simulasi terdiri dari 1.200 node dan 4.868 edge.



3\. Node 39 memperoleh nilai tertinggi pada Degree Centrality,

&#x20;  Betweenness Centrality, Closeness Centrality, dan Eigenvector

&#x20;  Centrality berdasarkan hasil analisis yang dilakukan.



4\. Analisis karakteristik global memberikan informasi mengenai

&#x20;  kepadatan, diameter, jarak rata-rata, dan clustering jaringan.



5\. Algoritma Louvain dapat digunakan untuk menemukan struktur

&#x20;  komunitas dalam jaringan.



6\. Simulasi SIR dapat digunakan untuk mengetahui pengaruh pemilihan

&#x20;  node awal terhadap penyebaran informasi.



7\. Hasil analisis dapat digunakan sebagai dasar untuk menyusun

&#x20;  strategi komunikasi organisasi yang lebih efektif.



\---



\# DAFTAR PUSTAKA



NetworkX. NetworkX Documentation.



Python Software Foundation. Python Documentation.



Gephi. Gephi Documentation.



\---



\# LAMPIRAN



\## Repository GitHub



https://github.com/nabilahsitnab-beep/analisis-jejaring-sosiallll.git



\## Struktur Repository



```text

Analisis-Jejaring-Sosial/

│

├── data/

├── kode/

├── hasil-analisis/

├── gambar/

├── laporan/

└── README.md


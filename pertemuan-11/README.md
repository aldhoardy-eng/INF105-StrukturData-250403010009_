# Modul Praktikum 11 — Pemodelan Graf (Adjacency Matrix & List) dan Traversal (BFS & DFS)

## Identitas Mahasiswa
* **Nama:** Reginaldo Haryanto Ardi
* **NIM:** 250403010009
* **Program Studi:** Teknik Informatika — Universitas PGRI Kanjuruhan Malang
* **Kelas:** *(Lengkapi sesuai pembagian kelas praktikum Anda)*

---

## Tangkapan Layar Hasil Eksekusi

### Output `python praktikum_11.py`
![Hasil Eksekusi praktikum_11.py](output_program.png.png)

### Output `python -m unittest test_praktikum_11.py`
![Hasil Pengujian unittest](output_unittest.png.png)

![Hasil Eksekusi Program dan Unittest](hasil_eksekusi.png.png)
---

## Jawaban Pertanyaan Analisis

### 1. Pola Simetri `GraphMatrix` (`directed=False` vs `directed=True`)
Pada graf tak berarah (`directed=False`), matriks ketetanggaan (`adjacency matrix`) bersifat **simetris terhadap diagonal utama**, yaitu memenuhi kondisi `matrix[u][v] == matrix[v][u]` untuk setiap pasangan simpul `u` dan `v`. Hal ini terjadi karena setiap sisi bersifat dua arah (*undirected*), sehingga hubungan ketetanggaan antara simpul `u` dan `v` berlaku sama dari kedua sisi.

Apabila parameter `directed=True` diaktifkan, sifat simetri tersebut **tidak lagi terjamin** karena sisi memiliki arah (`u -> v`). Keberadaan sisi dari `u` ke `v` (`matrix[u][v] != 0`) tidak otomatis berarti ada sisi balik dari `v` ke `u` (`matrix[v][u]`), sehingga nilai di atas dan di bawah diagonal utama dapat berbeda.

### 2. Mengapa `visited.add(neighbor)` Wajib Saat `enqueue()` pada `bfs()`
Pada algoritma BFS, `visited.add(neighbor)` harus dilakukan tepat saat simpul tetangga dimasukkan ke antrean (`enqueue`), bukan saat dikeluarkan (`dequeue`), agar **simpul yang sama tidak dimasukkan ke dalam antrean berkali-kali**.

Jika penandaan `visited` baru dilakukan saat `dequeue`, simpul tetangga yang terhubung ke beberapa simpul yang sudah berada di antrean dapat ikut di-`enqueue` berulang kali sebelum sempat di-`dequeue`. Akibatnya:
1. Terjadi duplikasi entri yang tidak perlu di dalam antrean (menambah pemakaian memori dan waktu pemrosesan).
2. Urutan atau jumlah kunjungan menjadi tidak efisien, terutama pada graf padat (*dense*) atau graf yang memiliki banyak siklus.

### 3. Mengapa BFS Menjamin Jalur Terpendek (*Unweighted Shortest Path*), Sedangkan DFS Tidak
**BFS** menjelajahi graf secara **lebar per tingkat jarak (*level-by-level* / *layer by layer*)** menggunakan antrean FIFO. Semua simpul yang berjarak 1 *hop* dari `start` dikunjungi terlebih dahulu sebelum simpul berjarak 2 *hop*, lalu 3 *hop*, dan seterusnya. Oleh karena itu, saat simpul `goal` pertama kali ditemukan, jalur yang tiba di `goal` pasti memiliki jumlah sisi (*hop*) paling sedikit.

Sebaliknya, **DFS** menjelajahi satu cabang sedalam mungkin hingga menemui jalan buntu sebelum melakukan *backtracking* ke cabang lain. Cabang pertama yang mencapai `goal` bisa saja melewati jalur yang jauh lebih panjang (berliku) dibandingkan cabang lain yang belum sempat ditelusuri pada kedalaman yang lebih kecil, sehingga DFS tidak menjamin jalur dengan jumlah *hop* paling sedikit.

## 🤖 Line Follower Sim

### Tinjauan Proyek (Project Overview)
Simulasi robot *line follower* berbasis *vision* (penglihatan) yang menggunakan pustaka **OpenCV** dan **NumPy** untuk mendemonstrasikan pemrosesan citra, pelacakan *centroid*, dan kontrol proporsional pada gambar jalur (`track.png`) yang dihasilkan.

### Pustaka yang Diperlukan (Required Libraries)
* `opencv-python`
* `numpy`

### Cara Menjalankan (How to Run)
1.  `python generate_track.py` – Perintah ini akan membuat file gambar jalur berbentuk 'S' (`track.png`).
2.  `python main.py` – Perintah ini akan meluncurkan jendela simulasi yang menampilkan robot dan *overlay* sensor.

### Penjelasan Sensor Virtual (Virtual Sensor Explanation)
Robot mengambil sampel Citra dari **Region of Interest (ROI)** berbentuk persegi panjang yang berada tepat di depannya. ROI tersebut kemudian dikenakan proses *thresholding* (penentuan ambang batas) sehingga jalur yang gelap menjadi area paling terang.

Menggunakan *image moments* (`cv2.moments`), **centroid** (Cx) dari wilayah terang ini dihitung. *Error* (kesalahan) kontrol didapatkan dari selisih antara posisi Centroid (Cx) dan pusat lebar gambar. Nilai *Error* inilah yang kemudian dimasukkan ke dalam pengendali proporsional sederhana yang akan menggeser robot ke kiri atau ke kanan saat robot terus bergerak maju.

### Contoh Potongan Kode (Code Snippet Example)
```python
moments = cv2.moments(thresh_roi)
if moments["m00"] != 0:
    cx = int(moments["m10"] / moments["m00"])
    centroid_x = roi_left + cx
    error = centroid_x - (width // 2)
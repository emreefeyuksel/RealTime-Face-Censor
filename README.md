### 📄 README.md (Türkçe & İngilizce - Görselsiz Versiyon)


# 🕵️‍♂️ Real-Time Face Censor (Privacy Protection)

<div align="center">
  <a href="#-english">🇺🇸 <strong>English</strong></a> | 
  <a href="#-türkçe">🇹🇷 <strong>Türkçe</strong></a>
</div>

---

<a name="-english"></a>
## 🇺🇸 English

**Real-Time Face Censor** is a computer vision application designed to protect identity in video streams. It detects faces in real-time using MediaPipe and applies a dynamic pixelation (mosaic) effect to the detected regions using OpenCV.

This project demonstrates efficient **Region of Interest (ROI)** manipulation, image resampling techniques, and real-time performance optimization.

### 🚀 Key Features
* **High Performance:** Utilizes Google's MediaPipe Face Detection model for robust and fast detection (CPU-friendly).
* **Dynamic Pixelation:** Applies the censoring effect only to the face region, keeping the background clear.
* **Real-Time Processing:** Works seamlessly with standard webcams with low latency.
* **Optimized Pipeline:** Uses efficient array slicing and resizing algorithms to minimize computational load.

### 🛠️ Tech Stack
* **Python 3.x:** Core programming language.
* **OpenCV (cv2):** Used for image processing, ROI extraction, and downsampling/upsampling operations.
* **MediaPipe:** Provides the face detection backend.
* **NumPy:** Used for high-performance matrix manipulations.

### ⚙️ How It Works
The privacy filter relies on a "Downsampling & Upsampling" technique:
1.  **Face Detection:** The system identifies face coordinates `(x, y, w, h)`.
2.  **ROI Extraction:** It slices the image to extract only the face region.
3.  **Pixelation Logic:** * The face region is resized to a very small resolution (e.g., 10x10 pixels) using Linear Interpolation.
    * It is then resized back to its original dimensions using Nearest Neighbor Interpolation.
    * This process discards high-frequency details, creating the mosaic effect.
4.  **Merge:** The processed region is placed back into the original frame.

### 💻 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/emreefeyuksel/RealTime-Face-Censor.git](https://github.com/emreefeyuksel/RealTime-Face-Censor.git)
    cd RealTime-Face-Censor
    ```

2.  **Install dependencies:**
    ```bash
    pip install opencv-python mediapipe numpy
    ```

### ▶️ Usage

Run the main script to start the application:

```bash
python main.py
```

  * The webcam feed will open automatically.
  * Any detected face will be censored instantly.
  * Press **ESC** to quit the application.

-----

## 🇹🇷 Türkçe

**Real-Time Face Censor**, video görüntülerindeki yüzleri gerçek zamanlı olarak tespit eden ve kimliği gizlemek amacıyla dinamik bir mozaikleme (pikselleştirme) efekti uygulayan bir bilgisayarlı görü projesidir.

Bu proje, görüntü işlemede **İlgi Alanı (ROI)** yönetimi, yeniden örnekleme (resampling) teknikleri ve performans optimizasyonu konularını pratik olarak göstermektedir.

### 🚀 Temel Özellikler

  * **Yüksek Performans:** Google MediaPipe Yüz Tespiti modeli sayesinde hızlı ve kararlı tespit (CPU dostu).
  * **Dinamik Sansürleme:** Sadece yüz bölgesine efekt uygular, arka planı net bırakır.
  * **Gerçek Zamanlı İşleme:** Standart web kameraları ile gecikmesiz çalışır.
  * **Optimize Edilmiş Algoritma:** Düşük işlem gücü gerektiren matris dilimleme yöntemlerini kullanır.

### 🛠️ Kullanılan Teknolojiler

  * **Python 3.x:** Ana programlama dili.
  * **OpenCV (cv2):** Görüntü işleme, ROI kesme ve boyutlandırma işlemleri için.
  * **MediaPipe:** Yüz tespiti altyapısı için.
  * **NumPy:** Matris işlemleri için.

### ⚙️ Nasıl Çalışır?

Gizlilik filtresi "Küçültme & Büyütme" (Downsampling & Upsampling) mantığına dayanır:

1.  **Tespit:** Sistem yüz koordinatlarını `(x, y, w, h)` belirler.
2.  **ROI Çıkarma:** Görüntüden sadece yüz bölgesi kesilip alınır.
3.  **Pikselleştirme Mantığı:** \* Yüz bölgesi çok küçük bir çözünürlüğe (örn. 10x10 piksel) küçültülür (Veri kaybı oluşturulur).
      * Daha sonra "En Yakın Komşu" (Nearest Neighbor) interpolasyonu ile tekrar eski boyutuna büyütülür.
      * Bu işlem detayları yok ederek mozaik görüntüsü oluşturur.
4.  **Birleştirme:** İşlenmiş parça ana görüntüdeki yerine geri yerleştirilir.

### 💻 Kurulum

1.  **Projeyi indirin:**

    ```bash
    git clone [https://github.com/emreefeyuksel/RealTime-Face-Censor.git](https://github.com/emreefeyuksel/RealTime-Face-Censor.git)
    cd RealTime-Face-Censor
    ```

2.  **Gerekli kütüphaneleri yükleyin:**

    ```bash
    pip install opencv-python mediapipe numpy
    ```

### ▶️ Kullanım

Uygulamayı başlatmak için terminale şu komutu girin:

```bash
python main.py
```

  * Web kameranız otomatik olarak açılacaktır.
  * Tespit edilen yüzler anında sansürlenecektir.
  * Çıkış yapmak için **ESC** tuşuna basabilirsiniz.

-----

<div align="center">
  Developed by <a href="https://github.com/emreefeyuksel">Emre Efe Yüksel</a>
</div>

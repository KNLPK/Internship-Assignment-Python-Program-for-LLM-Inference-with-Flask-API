# Python LLM Inference API (Ollama + Flask)

Ini adalah proyek Technical Assessment untuk posisi Internship Software Engineer (Python) di Appfuxion.
Proyek ini adalah API sederhana berbasis Flask yang menggunakan library Ollama untuk melakukan inference (tanya jawab) dengan model AI saya `llama2`.
Dibuat oleh: **Kevin Nathanael**

---

## Persyaratan
Sebelum menjalankan program, pastikan laptop sudah terinstall:
1.  **Python** (Versi 3.8 ke atas).
2.  **Ollama Desktop App**: Download di (https://ollama.com).

---

## Instalasi
Langkah-langkah di Terminal atau VS Code:

1.  **Siapkan Model AI**
    Pastikan aplikasi Ollama sudah berjalan di background, lalu buka terminal dan ketik perintah ini untuk mendownload modelnya:
    ```bash
    ollama pull llama2
    ```

2.  **Install Library Python**
    Install semua library yang dibutuhkan (Flask dan Ollama) menggunakan perintah:
    ```bash
    pip install -r requirements.txt
    ```

---

## Running

1.  Pastikan aplikasi **Ollama Desktop** sudah berjalan.
2.  Jalankan server Flask dengan perintah:
    ```bash
    python app.py
    ```
3.  Jika berhasil, akan muncul tulisan: `Running on http://127.0.0.1:5000`.

**Catatan:** Nanti biasanya ketika di klik linknya (`http://127.0.0.1:5000`) akan muncul **"Not Found"**. Itu normal karena saya tidak membuat halaman web nya jadi tidak akan muncul apa apa di link nya.

---

## Testing

Di terminal python jangan di keluarkan, biarkan dia berjalan. Sekarang buka New Terminal Baru. Lalu copy dan paste perintah di bawah ini ke terminal baru itu:

```powershell
Invoke-RestMethod -Uri "[http://127.0.0.1:5000/inference](http://127.0.0.1:5000/inference)" -Method Post -ContentType "application/json"
-Body '{"prompt": "Jelaskan apa itu Python secara singkat"}'
```

Yang di Bagian Body itu bisa di isi bebas sesuai kebutuhan untuk chat ke Ollama nya 
"-Body '{"prompt": "ISI DISINI"}'"

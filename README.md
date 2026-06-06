# ⏱️ AutoOff - Akıllı Kapatma Zamanlayıcısı (Smart PC Shutdown Timer)

AutoOff, Windows işletim sistemleri için geliştirilmiş, modern ve akıllı bir kapatma zamanlayıcı uygulamasıdır. Bilgisayarınızı belirli bir süre sonra **kapatmak**, **uyku moduna almak** veya **yeniden başlatmak** için kullanılır. 

Klasik zamanlayıcılardan en büyük farkı, süre bitiminde doğrudan kapanmak yerine **ekranı kaplayan agresif bir geri sayım uyarısı (overlay)** ve sesli alarm vermesidir. Bu sayede bilgisayar başında uyuya kalmadıysanız, tek tuşla işlemi iptal edip çalışmanıza veya filminize devam edebilirsiniz.

---

## ✨ Özellikler

*   **Modern Arayüz (Windows 11 Fluent Tasarımı):** CustomTkinter ile oluşturulmuş, işletim sistemiyle mükemmel uyum sağlayan minimalist ve göz yormayan karanlık mod arayüzü.
*   **Segmentli Buton Kontrolü:** Kapat, Uyku veya Yeniden Başlatma işlemlerini tek tıkla seçebilme.
*   **Hassas Süre Kontrolü (Senkronize Slider & Giriş Kutusu):** Süreyi ister kaydırıcıyla hızlıca ayarlayın, isterseniz doğrudan dakika kutusuna yazın.
*   **Görsel İlerleme Çubuğu:** Sürecin ne kadarının tamamlandığını gösteren şık bir progress bar.
*   **Agresif Tam Ekran Uyarı Ekranı (Overlay):** Son 60 saniyeye girildiğinde ekranı kaplayan, alarm çalan ve kullanıcının uyanık olup olmadığını sorgulayan koruma ekranı.
*   **Gelişmiş Uyku Modu Çözümü:** Windows'ta sıkça yaşanan "uyku yerine hazırda bekletme (hibernation) moduna geçme" hatasını doğrudan WinAPI üzerinden aşan PowerShell tetikleyicisi.
*   **Taşınabilir Tek EXE:** Harici kütüphane bağımlılığı olmadan doğrudan çift tıklanarak çalışabilen paketlenmiş `.exe` dosyası.

---

## 🛠️ Kurulum ve Çalıştırma

Eğer projeyi kaynak koddan çalıştırmak veya üzerinde geliştirme yapmak istiyorsanız:

### Gereksinimler
*   Python 3.8 veya üzeri
*   CustomTkinter kütüphanesi

### Geliştirici Kurulumu
1.  Gerekli kütüphaneyi yükleyin:
    ```bash
    pip install customtkinter
    ```
2.  Uygulamayı çalıştırın:
    ```bash
    python ShutTimer.py
    ```

### Standart Kullanım (.exe Olarak Paketleme)
Uygulamayı tek bir `.exe` dosyası haline getirmek için PyInstaller kullanabilirsiniz:
1.  PyInstaller yükleyin:
    ```bash
    pip install pyinstaller
    ```
2.  Derleme komutunu çalıştırın:
    ```bash
    python -m PyInstaller --noconsole --onefile --name="AutoOff" ShutTimer.py
    ```
3.  Derleme bittiğinde dosyanız **`dist/AutoOff.exe`** klasöründe hazır olacaktır.

---

## 🔮 Gelecek Yol Haritası (Future Roadmap)

Uygulamanın gelecek sürümlerinde eklenmesi planlanan gelişmiş özellikler:
*   **İnternet Hızı Takibi:** İndirme hızınız 2 dakika boyunca belirli bir seviyenin (örn. 100 KB/s) altına düştüğünde bilgisayarı otomatik kapatma.
*   **CPU/GPU Render Takibi:** Blender, After Effects gibi render programlarının işi bittiğinde (işlemci yükü 2 dakika boyunca %5'in altına düştüğünde) bilgisayarı otomatik kapatma.
*   **Sistem Tepsisi (Tray Menu):** Sağ altta gizlenerek çalışma ve hızlı erişim şablonları (30 dk, 1 saat vb.).

*Tüm yol haritası detaylarına [future.md](file:///c:/Users/Administrator/Desktop/WindowsShuttimer/future.md) dosyasından ulaşabilirsiniz.*

---

## 📄 Lisans
Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.

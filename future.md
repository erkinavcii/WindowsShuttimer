# 🔮 Gelecek Geliştirmeler & Yol Haritası (Future Improvements)

Bu doküman, **AutoOff Zamanlayıcı** uygulamasının gelecekteki sürümlerinde eklenmesi planlanan ve uygulamayı bir üst seviyeye taşıyacak akıllı özellikleri içerir.

---

## 🏃‍♂️ Yakın Zamanda Planlanan Özellikler

### 1. 🌐 Akıllı İndirme Takibi (Smart Download Monitoring)
*   **Amaç:** Büyük boyutlu oyun, film veya render gibi indirme işlemlerinin bittiği anı yakalayıp bilgisayarı kapatmak.
*   **Çalışma Mantığı:**
    *   Kullanıcı belirli bir eşik hız (örn. `100 KB/s`) belirler.
    *   Anlık hız dalgalanmaları veya saniyelik kesintilerin (micro-drops) uygulamayı yanıltmasını engellemek için **2 dakikalık bir doğrulama (grace period) süresi** eklenir.
    *   Eğer indirme hızı kesintisiz 2 dakika boyunca belirlenen eşiğin altında kalırsa, indirme tamamlanmış kabul edilerek tam ekran geri sayım uyarısı tetiklenir.

### 2. 💻 Render & İşlemci Takibi (CPU / GPU Monitoring)
*   **Amaç:** 3D Render (Blender, C4D), video çıktısı (After Effects, Premiere) veya kod derleme gibi ağır sistem işlemlerinin bittiğini tespit ederek bilgisayarı kapatmak.
*   **Çalışma Mantığı:**
    *   Uygulama arka planda CPU ve GPU kullanımını izler.
    *   Büyük işlerin bitiminde işlemci kullanımının aniden düşmesini algılar.
    *   Eğer toplam işlemci kullanımı **ardışık 2 dakika boyunca %5'in altında** kalırsa, render'ın bittiğini kabul eder ve kapatma mekanizmasını çalıştırır.

### 3. 📥 Sistem Tepsisi (System Tray) Entegrasyonu
*   **Amaç:** Uygulamanın masaüstünde yer kaplamadan arka planda sessizce çalışabilmesi.
*   **Çalışma Mantığı:**
    *   Kullanıcı uygulamayı kapattığında pencere tamamen kapanmak yerine sağ alta, Windows sistem tepsisine (Tray) simge durumunda küçülür.
    *   Tepsi simgesine sağ tıklandığında hızlı şablon menüsü açılır:
        *   *30 Dakika Sonra Kapat*
        *   *1 Saat Sonra Kapat*
        *   *2 Saat Sonra Kapat*
        *   *İptal Et*

---

## 🚀 Uzak Gelecek Hedefleri (Premium Modül Vizyonu)

*   **Windows Başlangıcında Otomatik Çalışma:** Kullanıcının bilgisayarı her açtığında uygulamanın otomatik olarak tepside başlaması seçeneği.
*   **Zengin Arayüz Temaları:** Windows 11 Fluent tasarımıyla daha da uyumlu akrilik/mika (transparency) efektleri ve alternatif renk paletleri.
*   **Özelleştirilebilir Uyarı Sistemleri:** Geri sayım başladığında çalacak alarm müziğinin kullanıcı tarafından seçilebilmesi ve ses düzeyinin ayarlanabilmesi.

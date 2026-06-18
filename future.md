# 🔮 Gelecek Geliştirmeler & Yol Haritası (Future Improvements & Roadmap)

Bu doküman, **AutoOff Zamanlayıcı** uygulamasının gelişim sürecini ve gelecekte eklenmesi planlanan özellikleri takip eder.

---

## 🚀 Tamamlanan Özellikler (Implemented Features)

*   [x] **🕒 Gelişmiş Geri Sayım Zamanlayıcısı:** Slider ve Giriş Kutusu ile entegre, hassas zaman ayarı.
*   [x] **🌐 Akıllı İndirme Takibi (Smart Download Monitoring):** İnternet hızı belirlenen eşiğin altına düştüğünde sistemi kapatma.
*   [x] **💻 Render & İşlemci Takibi (CPU Monitoring):** CPU yükü %5'in (veya belirlenen sınırın) altına düştüğünde kapatma.
*   [x] **⏱️ Özelleştirilebilir Doğrulama Süresi (Configurable Grace Period):** İndirme bittiğinde oyun istemcilerinin diske yazması veya render sonrası işlemler için bekleme süresinin (1-30 dakika) kullanıcı tarafından ayarlanabilmesi.
*   [x] **📥 Sistem Tepsisi (System Tray) Entegrasyonu:** Uygulamanın sağ altta arka planda gizlenerek çalışması ve Windows bildirimleri göndermesi.
*   [x] **🌎 Çoklu Dil Desteği (TR / EN):** Arayüz üzerinden tek tıkla dil değiştirme (Türkçe ve İngilizce) ve sistem tepsisi ile uyarı ekranlarının otomatik çevrilmesi.

---

## 🏃‍♂️ Yakın Zamanda Planlanan Özellikler (Planned Features)

### 1. ⚙️ Windows Başlangıcında Otomatik Çalışma (Auto Run on Startup)
*   **Amaç:** Bilgisayar her açıldığında uygulamanın sistem tepsisinde (Tray) otomatik olarak hazır başlaması.
*   **Çalışma Mantığı:** Arayüze "Başlangıçta Çalıştır" seçeneği eklenecek ve Windows Kayıt Defteri (Registry `Run` key) üzerinden tetiklenecek.

### 2. 🎵 Özelleştirilebilir Uyarı Sesleri (Custom Alert Sounds)
*   **Amaç:** Geri sayım başladığında çalan alarm sesinin kullanıcı tarafından değiştirilebilmesi.
*   **Çalışma Mantığı:** Ayarlar sekmesine bir ses dosyası seçici eklenerek kullanıcıya `.wav` veya `.mp3` formatında alarm seçme imkanı tanınacak.

### 3. 🎨 Akrilik Arayüz Temaları (Fluent Acrylic / Mica Effects)
*   **Amaç:** Windows 11 Fluent Tasarım sistemindeki yarı saydam (acrylic) arka plan efektlerini arayüze entegre etmek.

---

## 📄 Lisans
Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.

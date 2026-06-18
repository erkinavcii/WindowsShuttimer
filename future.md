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

### ⚙️ Altyapı ve Kararlılık / Infrastructure & Stability
*   **💾 Ayarların Kaydedilmesi (Settings Persistence):**
    *   *Amaç:* Dil seçimi, en son kullanılan süre ve eşik değerlerinin `config.json` dosyasında saklanması ve uygulama açılışında geri yüklenmesi.
*   **📋 İşlem Günlüğü ve Loglama (Action Logging):**
    *   *Amaç:* Zamanlayıcı başlatma, iptal edilme veya kapatma tetiklemelerinin tarih ve saat bilgisiyle `autooff.log` dosyasına kaydedilmesi.
*   **📦 Bağımlılık Yönetimi:**
    *   *Amaç:* Geliştiriciler için kurulumu kolaylaştırmak amacıyla `requirements.txt` dosyasının eklenmesi.

### 🎨 Arayüz ve Kullanılabilirlik / UI & Usability
*   **🎨 Tema Seçimi (Light / Dark Appearance):**
    *   *Amaç:* CustomTkinter'ın sunduğu Açık (Light) ve Koyu (Dark) tema desteğini kullanıcı tercihine sunmak.
*   **📌 Her Zaman Üstte (Always on Top):**
    *   *Amaç:* İsteğe bağlı olarak ana pencerenin diğer tüm pencerelerin üstünde kalmasını sağlayan bir seçenek eklemek.
*   **⌨️ Klavye Kısayolları (Hotkeys):**
    *   *Amaç:* Hızlı kontrol için `Esc` ile iptal etme, `Enter` ile başlatma gibi klavye kısayollarını tanımlamak.
*   **🎨 Akrilik Arayüz Temaları (Fluent Acrylic / Mica Effects):**
    *   *Amaç:* Windows 11 Fluent Tasarım sistemindeki yarı saydam (acrylic) arka plan efektlerini arayüze entegre etmek.

### ⏱️ Gelişmiş Tetikleyiciler / Advanced Triggers
*   **⏰ Saat Bazlı Zamanlama (Specific Time Shutdown):**
    *   *Amaç:* Geri sayım yerine direkt olarak "Saat 03:00'da kapat" şeklinde zamanlama yapılabilmesi.
*   **💾 Disk I/O Takibi (Disk activity Monitoring):**
    *   *Amaç:* Steam gibi oyun platformlarının indirme bittikten sonra diske yazma/doğrulama işlemlerinin bitmesini de denetleyerek erken kapanmayı önlemek.
*   **🔌 Süreç Bazlı Tetikleyici (Process-Based Trigger):**
    *   *Amaç:* Belirli bir program (örneğin `blender.exe` veya `render.exe`) kapandığında otomatik olarak sistemi kapatma tetikleyicisi eklemek.
*   **🔋 Pil Durumu Tetikleyicisi (Battery Level Trigger):**
    *   *Amaç:* Taşınabilir bilgisayarlarda pil seviyesi belirlenen bir yüzdenin altına düştüğünde otomatik olarak uyku moduna geçiş sağlamak.

### 🔔 Bildirim ve Uyarılar / Alerts & Notifications
*   **🎵 Özelleştirilebilir Uyarı Sesleri (Custom Alert Sounds):**
    *   *Amaç:* Geri sayım başladığında çalan alarm sesinin kullanıcı tarafından değiştirilebilmesi (`.wav` veya `.mp3`).
*   **🔔 Gelişmiş Windows Toast Bildirimleri:**
    *   *Amaç:* Kapanmaya 5 dakika ve 1 dakika kala sistem tepsisindeyken kullanıcıya ekranın sağ altından interaktif toast bildirimleri göndermek.
*   **🖥️ Çoklu Monitör Overlay Desteği (Multi-Monitor Overlay):**
    *   *Amaç:* Tam ekran geri sayım uyarısının (overlay) bağlı olan tüm monitörlerde gösterilmesini sağlayarak kullanıcının uyarıyı kaçırmasını önlemek.

---

## 📄 Lisans
Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.

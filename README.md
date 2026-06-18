# ⏱️ AutoOff - Akıllı Kapatma Zamanlayıcısı (Smart PC Shutdown Timer)

[Turkish README](#türkçe) | [English README](#english)

---

## Türkçe

AutoOff, Windows işletim sistemleri için geliştirilmiş, modern, güvenli ve akıllı bir kapatma zamanlayıcı uygulamasıdır. Bilgisayarınızı belirli bir süre sonra **kapatmak**, **uyku moduna almak** veya **yeniden başlatmak** için kullanılır. 

Klasik zamanlayıcılardan en büyük farkı, süre bitiminde doğrudan kapanmak yerine **ekranı kaplayan agresif bir geri sayım uyarısı (overlay)** ve sesli alarm vermesidir. Bu sayede bilgisayar başında uyuya kaldıysanız güvenli kapatma yapılır, uyanıksanız tek tuşla iptal edebilirsiniz.

### ✨ Gelişmiş Özellikler

*   **Modern Koyu Tema Arayüzü (Windows 11 Fluent Tasarımı):** CustomTkinter ile oluşturulmuş, işletim sistemiyle mükemmel uyum sağlayan minimalist tasarım.
*   **3 Farklı Tetikleme Modu (Sekmeli Yapı):**
    1.  **🕒 Süre (Timer):** Belirlediğiniz süre (dakika) sonunda kapatma.
    2.  **🌐 İndirme (Network):** İndirme hızınız belirlediğiniz eşiğin (KB/s) altına düştüğünde kapatma (Büyük indirmeler bittiğinde kapatmak için).
    3.  **💻 Render (CPU):** İşlemci yükünüz belirlediğiniz eşiğin (%) altına düştüğünde kapatma (Video render, 3D render veya kod derleme bittiğinde kapatmak için).
*   **Özelleştirilebilir Bekleme Süresi (Grace Period):** İndirme veya render bittiğinde, oyun istemcilerinin (Steam, Epic Games vb.) indirme bittikten sonra yaptığı diske yazma, kurulum veya doğrulama işlemleri için **1 ila 30 dakika arasında** ekstra bekleme süresi ayarlayabilme. Bu sayede indirme bitse dahi kurulumun tamamlanması için sistem açık kalır.
*   **Anlık İzleme Göstergeleri (Live Dashboard):** Uygulama arayüzünde aktif bir zamanlayıcı olmasa bile anlık indirme hızınızı ve CPU kullanımınızı gerçek zamanlı olarak görebilirsiniz.
*   **Tepsi Modu (System Tray) & Arka Plan Çalışması:** Uygulama `X` butonu ile kapatıldığında tamamen kapanmak yerine sağ altta tepsisinde gizlenir. Windows bildirimleriyle durum hakkında bilgi verir.
*   **🌎 Çoklu Dil Desteği (TR / EN):** Arayüzün sağ üst köşesinden tek tıkla dil değiştirebilme. Dil değiştirildiğinde sekmeler, butonlar, sistem tepsisi menüsü ve hata mesajları dinamik olarak değişir.
*   **Gelişmiş Uyku Modu:** Windows'ta sıkça yaşanan "uyku yerine hazırda bekletme (hibernation)" hatasını WinAPI/PowerShell üzerinden aşan kararlı yapı.

---

## English

AutoOff is a modern, secure, and smart shutdown timer application developed for Windows operating systems. It allows you to **Shutdown**, **Sleep**, or **Restart** your computer based on time or background system activity.

Unlike generic timers, instead of shutting down directly, AutoOff displays an **intrusive full-screen countdown overlay** accompanied by an audio warning. This ensures that if you fall asleep, the PC shuts down safely, and if you are still awake, you can cancel it with a single click.

### ✨ Advanced Features

*   **Modern Dark Theme UI (Windows 11 Fluent Style):** Built with CustomTkinter to match the operating system's dark theme aesthetics.
*   **3 Trigger Modes (Tabbed Layout):**
    1.  **🕒 Timer:** Shutdown after a set duration (minutes).
    2.  **🌐 Network:** Trigger action when your download speed falls below a defined threshold (KB/s) (e.g., when a game download finishes).
    3.  **💻 CPU:** Trigger action when processor load falls below a set threshold (%) (e.g., when rendering or compiling completes).
*   **Configurable Waiting Time (Grace Period):** Adjust buffer/wait time between **1 to 30 minutes** after a download or render completes. This allows launchers (like Steam or Epic Games) to unpack, install, or verify files to prevent premature shutdown before the installation is complete.
*   **Live Dashboard Metrics:** Monitor your current internet download speed and CPU utilization in real-time right inside the tabs, even when the timer is idle.
*   **System Tray Integration:** When minimized or closed via `X`, the app runs quietly in the system tray and sends Windows toast notifications. Right-clicking the tray icon gives quick access to show, cancel, or exit.
*   **🌎 Multilingual Support:** Dynamically switch between Turkish and English with a single click in the header. Tabs, sliders, segmented buttons, tray menus, and error messages translate instantly.
*   **Robust Sleep Command:** Bypasses the Windows "Hibernation-instead-of-Sleep" bug using PowerShell API calls.

---

## 🛠️ Kurulum & Çalıştırma / Installation & Execution

### Geliştirici Kurulumu / Developer Setup
```bash
# Bağımlılıkları yükleyin / Install dependencies
python -m pip install customtkinter psutil pystray pillow

# Uygulamayı çalıştırın / Run the application
python ShutTimer.py
```

### Tek EXE Paketleme / Packing to Portable EXE
Uygulamayı harici kütüphane bağımlılığı olmadan tek bir `.exe` dosyası halinde paketlemek için:
```bash
# PyInstaller yükleyin / Install PyInstaller
python -m pip install pyinstaller

# EXE olarak derleyin / Build as a single EXE
python -m PyInstaller --noconsole --onefile --name="AutoOff" ShutTimer.py
```
*Derleme bittiğinde dosyanız **`dist/AutoOff.exe`** klasöründe hazır olacaktır.*

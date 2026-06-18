# ⏱️ AutoOff - Akıllı Kapatma Zamanlayıcısı (Smart PC Shutdown Timer)

[Turkish README](#türkçe) | [English README](#english)

---

## Türkçe

AutoOff, Windows işletim sistemleri için geliştirilmiş, modern ve akıllı bir kapatma zamanlayıcı uygulamasıdır. Bilgisayarınızı belirli bir süre sonra **kapatmak**, **uyku moduna almak** veya **yeniden başlatmak** için kullanılır. 

Klasik zamanlayıcılardan en büyük farkı, süre bitiminde doğrudan kapanmak yerine **ekranı kaplayan agresif bir geri sayım uyarısı (overlay)** ve sesli alarm vermesidir. Bu sayede bilgisayar başında uyuya kaldıysanız güvenli kapatma yapılır, uyanıksanız tek tuşla iptal edebilirsiniz.

### ✨ Özellikler

*   **Modern Koyu Tema Arayüzü (Windows 11 Fluent Tasarımı):** CustomTkinter ile oluşturulmuş, işletim sistemiyle mükemmel uyum sağlayan minimalist tasarım.
*   **3 Farklı Tetikleme Modu (Sekmeli Yapı):**
    1.  **🕒 Süre (Timer):** Belirlediğiniz süre (dakika) sonunda kapatma.
    2.  **🌐 İndirme (Network):** İndirme hızınız belirlediğiniz eşiğin (KB/s) altına düştüğünde kapatma (Büyük indirmeler bittiğinde kapatmak için).
    3.  **💻 Render (CPU):** İşlemci yükünüz belirlediğiniz eşiğin (%) altına düştüğünde kapatma (Video render, 3D render veya kod derleme bittiğinde kapatmak için).
*   **Özelleştirilebilir Bekleme Süresi (Grace Period):** İndirme veya render bittiğinde, oyun istemcilerinin diske yazması veya son işlemler için **1 ila 30 dakika arasında** ekstra bekleme süresi ayarlayabilme.
*   **Tepsi Modu (System Tray):** Uygulama `X` butonu ile kapatıldığında arka planda çalışmaya devam eder ve tepsiden sağ tık menüsü ile kontrol edilebilir.
*   **🌎 Çoklu Dil Desteği:** TR / EN dilleri arasında tek tıkla dinamik geçiş.
*   **Gelişmiş Uyku Modu:** Windows'un meşhur "uyku yerine hazırda bekletme" hatasını WinAPI/PowerShell üzerinden aşan kararlı yapı.

---

## English

AutoOff is a modern and smart shutdown timer application developed for Windows operating systems. It can be used to **Shutdown**, **Sleep**, or **Restart** your computer.

Unlike generic timers, instead of shutting down directly, AutoOff displays an **intrusive full-screen countdown overlay** accompanied by an audio alarm. This ensures that if you are asleep, it safely shuts down the PC, and if you are still awake, you can cancel it with a single click.

### ✨ Features

*   **Modern Dark Theme UI (Windows 11 Fluent Style):** Built with CustomTkinter to match the operating system's aesthetics.
*   **3 Trigger Modes (Tabbed Layout):**
    1.  **🕒 Timer:** Shutdown after a set duration (minutes).
    2.  **🌐 Network:** Trigger action when your download speed falls below a defined threshold (KB/s) (e.g., when a game download finishes).
    3.  **💻 CPU:** Trigger action when processor load falls below a set threshold (%) (e.g., when rendering or compiling completes).
*   **Configurable Waiting Time (Grace Period):** Adjust buffer/wait time between **1 to 30 minutes** after a download or render completes (allowing launchers to write to disk or finalize tasks).
*   **System Tray Integration:** When minimized or closed via `X`, the app runs quietly in the system tray and sends Windows toast notifications.
*   **🌎 Multilingual Support:** Dynamically switch between Turkish and English with a single click.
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
```bash
# PyInstaller yükleyin / Install PyInstaller
python -m pip install pyinstaller

# EXE olarak derleyin / Build as a single EXE
python -m PyInstaller --noconsole --onefile --name="AutoOff" ShutTimer.py
```
*Derleme bittiğinde dosyanız **`dist/AutoOff.exe`** klasöründe hazır olacaktır.*

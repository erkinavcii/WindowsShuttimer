# 🐛 Bilinen Hatalar & Tasarım Eksiklikleri / Known Issues & Design Shortcomings

[Turkish](#türkçe) | [English](#english)

---

## Türkçe

### ✅ Düzeltilen Hatalar (Fixed Bugs)

Aşağıdaki hataların hepsi giderildi (Aralık 2026). Her maddenin sonunda nasıl düzeltildiği yazıyor.

1. **Overlay Çift Açılma Sorunu:** Network veya CPU modunda bekleme süresi bittiğinde overlay tetiklenir ve mod süre moduna (60 saniye) geçer. Geri sayım sırasında 60 saniyenin altına inildiğinde tekrar `show_overlay()` tetiklenerek üst üste iki overlay açılmasına neden olabilir.
   ✅ *Düzeltildi:* Overlay artık sadece geri sayım dalından açılıyor ve `show_overlay()` açık bir overlay varken yeni pencere açmıyor.
2. **Tab Algılama Hatası (`ShutTimer.py` - Satır 664):** Türkçe dil seçeneğinde `"Hız"` kelimesi aranmaktadır, ancak arayüzdeki sekme ismi `"🌐 İndirme / Network"`'tür. Bu nedenle Türkçe dilde hız kontrolü eşleşmesi `"Network"` kelimesi üzerinden dolaylı olarak yapılmaktadır, `"Hız"` araması ölü koddur.
   ✅ *Düzeltildi:* Mod artık sekmenin başlığındaki kelimelerle değil, `TAB_NAMES` tablosundaki sırasıyla belirleniyor. Ölü kod kaldırıldı.
3. **Eşik Değerinde Float Giriş Kontrolü Eksik:** `net_entry_changed` fonksiyonunda veri kontrolü `isdigit()` ile yapıldığından `100.5` gibi ondalıklı sayılar yazıldığında slider güncellenmez ancak başlatıldığında float dönüşümü yapılır.
   ✅ *Düzeltildi:* Hız ve CPU kutuları `parse_number()` ile ondalıklı değer kabul ediyor (`100.5` ve `100,5`). Eşik başlatırken bir kez okunup saklanıyor.
4. **Overlay Kapatırken Referans Sorunu:** `cancel_timer` çağrıldığında overlay nesnesi yok edilir ancak `self.overlay_label` gibi referanslar temizlenmez. Geri sayım döngüsünde anlık güncellemeler sırasında `TclError` riski oluşturur.
   ✅ *Düzeltildi:* `close_overlay()` pencereyi kapatmadan önce `self.overlay` ve `self.overlay_label` referanslarını temizliyor; geri sayım etiketi sadece overlay açıkken güncelleniyor.
5. **Küçük `time_diff` Değerlerinde Yanıltıcı Hız Göstergesi:** `update_idle_stats` fonksiyonunda `time_diff` değeri çok küçük (ör. 0.001sn) olduğunda internet indirme hızı anlık olarak anlamsız şekilde yüksek hesaplanabilir.
   ✅ *Düzeltildi:* Hız en az 0,5 saniyelik veriyle hesaplanıyor; sayaç geri giderse yeni başlangıç noktası alınıyor.
6. **Hızlı İptal + Yeniden Başlatmada Çift Geri Sayım:** İptal edip 1 saniye içinde tekrar başlatınca eski `after()` döngüsü de çalışmaya devam ediyor, geri sayım iki kat hızlı ilerliyordu.
   ✅ *Düzeltildi:* Bekleyen tick iptalde ve başlatmada `after_cancel` ile durduruluyor.

---

### ⚠️ Tasarım Eksiklikleri (Design Shortcomings)

1. **Ayarların Kaydedilmemesi (Persistence Eksikliği):** Uygulama kapatılıp açıldığında dil seçeneği, seçilen mod, süre ve eşik değerleri sıfırlanmaktadır.
2. **Loglama Eksikliği:** Zamanlayıcının başlama, iptal edilme veya kapatma aksiyonlarının kaydı tutulmamaktadır.
3. **Tek Dosya Mimarisi:** Tüm UI ve iş mantığı `ShutTimer.py` içinde (930+ satır) bulunmakta olup, modüler bir yapıya bölünmemiştir.
4. ~~**Bağımlılık Listesi (`requirements.txt`) Eksikliği:** Geliştiricilerin projeyi kurması için gerekli kütüphanelerin listelendiği standart bir dosya bulunmamaktadır.~~ ✅ *Giderildi:* `requirements.txt` eklendi.
5. **Uygulama İkonunun Eksikliği:** Pencerede ve derlenen EXE dosyasında özel bir uygulama ikonu kullanılmamaktadır.

---

## English

### ✅ Fixed Bugs

All of the bugs below are fixed (December 2026). Each item says how.

1. **Double Overlay Spawning:** When the grace period ends in Network or CPU mode, the overlay is triggered and the mode changes to Timer mode (60 seconds). During this countdown, once it hits below 60s, `show_overlay()` can be triggered again, causing multiple fullscreen overlays to overlay.
   ✅ *Fixed:* The overlay is opened only from the countdown branch, and `show_overlay()` returns early when one is already open.
2. **Tab Detection Bug (`ShutTimer.py` - Line 664):** In Turkish, the code checks for `"Hız"`, but the tab name is `"🌐 İndirme / Network"`. The code falls back to checking `"Network"`, rendering the `"Hız"` check dead code.
   ✅ *Fixed:* The mode is now picked by the tab's position in the `TAB_NAMES` table, not by words in its title. The dead check is gone.
3. **Missing Float Validation on Threshold Entry:** In `net_entry_changed`, the input is validated using `isdigit()`, which rejects decimal values like `100.5` even though the backend parses it as a float when starting the timer.
   ✅ *Fixed:* The Network and CPU entries accept decimals through `parse_number()` (`100.5` and `100,5`). The threshold is parsed once at start and stored.
4. **Overlay Destruction Reference Issue:** When `cancel_timer` destroys the overlay widget, references like `self.overlay_label` are not cleared, posing a potential `TclError` risk during the ongoing UI loop updates.
   ✅ *Fixed:* `close_overlay()` clears `self.overlay` and `self.overlay_label` before destroying the window, and the countdown only updates the label while the overlay is open.
5. **Spurious Speed Spikes with Small `time_diff`:** In `update_idle_stats`, if the calculated `time_diff` is extremely small (e.g. 0.001s), the current download speed can spike unreasonably high.
   ✅ *Fixed:* Speed is computed from at least 0.5 s of data, and a new baseline is taken if the byte counter goes backwards.
6. **Double Countdown on Quick Cancel + Restart:** Cancelling and starting again within a second left the old `after()` loop running, so the countdown ran twice as fast.
   ✅ *Fixed:* The pending tick is cancelled with `after_cancel` on cancel and on start.

---

### ⚠️ Design Shortcomings

1. **Lack of Settings Persistence:** Chosen language, active tab, timer inputs, and threshold configurations are reset every time the application restarts.
2. **No Logging System:** Startup, shutdown executions, and manual cancellations are not written to a log file.
3. **Single File Monolith:** The entire user interface and core application logic are tightly coupled in one single script (`ShutTimer.py`), which limits maintainability.
4. ~~**Missing Dependency List (`requirements.txt`):** The repository lacks a standard file list detailing pip requirements.~~ ✅ *Resolved:* `requirements.txt` added.
5. **No Custom Application Icon:** The interface and built output (EXE) lack a unique custom brand icon.

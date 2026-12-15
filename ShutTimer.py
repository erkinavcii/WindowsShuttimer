import customtkinter as ctk
from tkinter import messagebox
import os
import sys
import winsound
import threading
import time
import psutil
import pystray
from PIL import Image, ImageDraw

# Configure CustomTkinter appearance
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

LANGUAGES = {
    "TR": {
        "title": "AutoOff - Akıllı Kapatıcı",
        "header": "⏱️ AutoOff Zamanlayıcı",
        "action_lbl": "Yapılacak İşlem",
        "action_kapat": "Kapat",
        "action_uyku": "Uyku",
        "action_yeniden": "Yeniden Başlat",
        "time_lbl": "Süre Ayarı (Dakika)",
        "net_lbl": "Eşik Hız Sınırı (KB/s)",
        "net_grace_lbl": "Bekleme Süresi (Dakika)",
        "cpu_lbl": "Eşik CPU Yükü (%)",
        "cpu_grace_lbl": "Bekleme Süresi (Dakika)",
        "net_speed_idle": "Anlık Hız: Bekleniyor...",
        "net_speed_val": "Anlık Hız: {value}",
        "cpu_usage_idle": "Anlık CPU: Bekleniyor...",
        "cpu_usage_val": "Anlık CPU: %{value:.1f}",
        "btn_start": "ZAMANLAYICIYI BAŞLAT",
        "btn_stop": "İZLEMEYİ / ZAMANLAYICIYI İPTAL ET",
        "status_ready": "Hazır",
        "status_under_threshold": "Eşik Altı! {seconds} sn",
        "status_downloading": "İndiriliyor...",
        "status_rendering": "Render Yapılıyor...",
        "status_waiting": "Beklemede! {seconds} sn",
        "overlay_title": "OTOMATİK İŞLEM UYARISI",
        "overlay_desc": "Bilgisayarınız Süre Dolduğu İçin {action} Konumuna Alınacak!",
        "overlay_cancel": "İPTAL ET (Hala Buradayım!)",
        "tray_show": "Göster",
        "tray_cancel": "Zamanlayıcıyı İptal Et",
        "tray_exit": "Çıkış",
        "tray_notify_title": "AutoOff",
        "tray_notify_desc": "AutoOff arka planda çalışmaya devam ediyor.",
        "err_invalid_time": "Lütfen 1'den büyük geçerli bir süre girin!",
        "err_invalid_net": "Lütfen geçerli hız ve bekleme süresi girin!",
        "err_invalid_cpu": "Lütfen geçerli CPU yüzdesi ve bekleme süresi girin!",
    },
    "EN": {
        "title": "AutoOff - Smart Shutdown",
        "header": "⏱️ AutoOff Timer",
        "action_lbl": "Action to Perform",
        "action_kapat": "Shutdown",
        "action_uyku": "Sleep",
        "action_yeniden": "Restart",
        "time_lbl": "Duration (Minutes)",
        "net_lbl": "Threshold Speed (KB/s)",
        "net_grace_lbl": "Waiting Time (Minutes)",
        "cpu_lbl": "Threshold CPU Load (%)",
        "cpu_grace_lbl": "Waiting Time (Minutes)",
        "net_speed_idle": "Current Speed: Waiting...",
        "net_speed_val": "Current Speed: {value}",
        "cpu_usage_idle": "Current CPU: Waiting...",
        "cpu_usage_val": "Current CPU: {value:.1f}%",
        "btn_start": "START TIMER",
        "btn_stop": "CANCEL MONITORING / TIMER",
        "status_ready": "Ready",
        "status_under_threshold": "Below Threshold! {seconds}s",
        "status_downloading": "Downloading...",
        "status_rendering": "Rendering...",
        "status_waiting": "Waiting! {seconds}s",
        "overlay_title": "AUTOMATIC ACTION WARNING",
        "overlay_desc": "Your computer will be put into {action} mode shortly!",
        "overlay_cancel": "CANCEL (I'm Still Here!)",
        "tray_show": "Show",
        "tray_cancel": "Cancel Timer",
        "tray_exit": "Exit",
        "tray_notify_title": "AutoOff",
        "tray_notify_desc": "AutoOff is running in the background.",
        "err_invalid_time": "Please enter a valid duration greater than 1!",
        "err_invalid_net": "Please enter a valid threshold speed and wait time!",
        "err_invalid_cpu": "Please enter a valid CPU percentage and wait time!",
    }
}

def parse_number(text):
    """Parse a user-typed number; accepts both '100.5' and '100,5'. Returns None if invalid."""
    try:
        value = float(str(text).strip().replace(",", "."))
    except ValueError:
        return None
    if value != value or value in (float("inf"), float("-inf")):
        return None
    return value

# Shortest window used to compute download speed; smaller ones give bogus spikes
MIN_SPEED_SAMPLE_SECONDS = 0.5

# Tab titles per language; the position in each list is the mode it stands for
TAB_NAMES = {
    "TR": ["🕒 Süre / Timer", "🌐 İndirme / Network", "💻 Render / CPU"],
    "EN": ["🕒 Timer", "🌐 Network", "💻 CPU"],
}
MODES = ["🕒 Süre", "🌐 İndirme", "💻 Render"]

class ModernShutTimerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # State variables
        self.timer_running = False
        self.remaining_seconds = 0
        self.total_seconds = 0
        self.action_var = ctk.StringVar(value="Kapat")
        self.overlay = None
        self.overlay_label = None
        self.timer_job = None
        self.active_mode = "🕒 Süre"
        self.lang_var = ctk.StringVar(value="TR")

        # Network Monitoring variables
        self.last_net_bytes = psutil.net_io_counters().bytes_recv
        self.last_net_time = time.time()
        self.current_download_speed = 0.0
        self.grace_seconds = 120
        self.total_grace_seconds = 120
        self.net_threshold = 100.0
        self.cpu_threshold = 5.0

        # CPU Monitoring variables
        self.current_cpu_usage = 0.0

        # Tray variables
        self.tray_icon = None

        self.title(self.get_text("title"))
        self.geometry("380x600")
        self.resizable(False, False)
        
        # Center window on screen
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"+{x}+{y}")

        self._setup_ui()
        self.setup_tray()
        self.start_idle_monitor()

    def get_text(self, key, **kwargs):
        lang = self.lang_var.get()
        txt = LANGUAGES[lang].get(key, "")
        if kwargs:
            return txt.format(**kwargs)
        return txt

    def _setup_ui(self):
        # Top Header Frame
        self.header_frame = ctk.CTkFrame(self, height=60, corner_radius=0, fg_color="#1E1E24")
        self.header_frame.pack(fill="x", side="top")
        
        self.header_lbl = ctk.CTkLabel(
            self.header_frame, 
            text=self.get_text("header"), 
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color="#FFFFFF"
        )
        self.header_lbl.pack(side="left", padx=20, pady=15)

        # Language Switch (Right)
        self.lang_seg = ctk.CTkSegmentedButton(
            self.header_frame, 
            values=["TR", "EN"],
            width=60,
            command=self.change_language,
            font=ctk.CTkFont(family="Segoe UI", size=10, weight="bold")
        )
        self.lang_seg.set("TR")
        self.lang_seg.pack(side="right", padx=20, pady=17)

        # Main Container Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.pack(expand=True, fill="both", padx=25, pady=10)

        # --- Global Controls (Moved to the Top of Main Area) ---
        self.action_lbl = ctk.CTkLabel(
            self.main_frame, 
            text=self.get_text("action_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#AAAAAA"
        )
        self.action_lbl.pack(anchor="w", pady=(5, 2))

        self.action_seg = ctk.CTkSegmentedButton(
            self.main_frame, 
            values=[self.get_text("action_kapat"), self.get_text("action_uyku"), self.get_text("action_yeniden")],
            command=self.action_changed,
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold")
        )
        self.action_seg.set(self.get_text("action_kapat"))
        self.action_seg.pack(fill="x", pady=(0, 15))

        # Tabview for different modes
        self.tabview = ctk.CTkTabview(self.main_frame, height=250)
        self.tabview.pack(fill="both", expand=True, pady=(0, 10))

        # Add tabs
        self.tab_timer = self.tabview.add(TAB_NAMES["TR"][0])
        self.tab_network = self.tabview.add(TAB_NAMES["TR"][1])
        self.tab_cpu = self.tabview.add(TAB_NAMES["TR"][2])

        # --- 🕒 Süre Tab ---
        self.time_lbl = ctk.CTkLabel(
            self.tab_timer, 
            text=self.get_text("time_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#AAAAAA"
        )
        self.time_lbl.pack(anchor="w", pady=(10, 5))

        self.time_input_frame = ctk.CTkFrame(self.tab_timer, fg_color="transparent")
        self.time_input_frame.pack(fill="x", pady=(0, 5))

        self.entry_var = ctk.StringVar(value="60")
        self.entry_var.trace_add("write", self.entry_changed)

        self.time_entry = ctk.CTkEntry(
            self.time_input_frame, 
            width=70, 
            textvariable=self.entry_var, 
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            justify="center",
            height=30
        )
        self.time_entry.pack(side="left", padx=(0, 10))

        self.time_slider = ctk.CTkSlider(
            self.time_input_frame, 
            from_=5, 
            to=180, 
            number_of_steps=35,
            command=self.slider_changed,
            height=16
        )
        self.time_slider.set(60)
        self.time_slider.pack(side="left", expand=True, fill="x", pady=7)

        # --- 🌐 İndirme Tab ---
        self.net_lbl = ctk.CTkLabel(
            self.tab_network, 
            text=self.get_text("net_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#AAAAAA"
        )
        self.net_lbl.pack(anchor="w", pady=(2, 2))

        self.net_input_frame = ctk.CTkFrame(self.tab_network, fg_color="transparent")
        self.net_input_frame.pack(fill="x", pady=(0, 2))

        self.net_threshold_var = ctk.StringVar(value="100")
        self.net_threshold_var.trace_add("write", self.net_entry_changed)

        self.net_entry = ctk.CTkEntry(
            self.net_input_frame, 
            width=60, 
            textvariable=self.net_threshold_var, 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            justify="center",
            height=25
        )
        self.net_entry.pack(side="left", padx=(0, 10))

        self.net_slider = ctk.CTkSlider(
            self.net_input_frame, 
            from_=10, 
            to=2048, 
            number_of_steps=50,
            command=self.net_slider_changed,
            height=14
        )
        self.net_slider.set(100)
        self.net_slider.pack(side="left", expand=True, fill="x", pady=5)

        # Configurable Grace Period (Wait Time)
        self.net_grace_lbl = ctk.CTkLabel(
            self.tab_network, 
            text=self.get_text("net_grace_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#AAAAAA"
        )
        self.net_grace_lbl.pack(anchor="w", pady=(2, 2))

        self.net_grace_frame = ctk.CTkFrame(self.tab_network, fg_color="transparent")
        self.net_grace_frame.pack(fill="x", pady=(0, 2))

        self.net_grace_var = ctk.StringVar(value="2")
        self.net_grace_var.trace_add("write", self.net_grace_entry_changed)

        self.net_grace_entry = ctk.CTkEntry(
            self.net_grace_frame, 
            width=60, 
            textvariable=self.net_grace_var, 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            justify="center",
            height=25
        )
        self.net_grace_entry.pack(side="left", padx=(0, 10))

        self.net_grace_slider = ctk.CTkSlider(
            self.net_grace_frame, 
            from_=1, 
            to=30, 
            number_of_steps=29,
            command=self.net_grace_slider_changed,
            height=14
        )
        self.net_grace_slider.set(2)
        self.net_grace_slider.pack(side="left", expand=True, fill="x", pady=5)

        self.net_speed_lbl = ctk.CTkLabel(
            self.tab_network, 
            text=self.get_text("net_speed_idle"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#1F6AA5"
        )
        self.net_speed_lbl.pack(anchor="w", pady=(5, 0))

        # --- 💻 Render Tab ---
        self.cpu_lbl = ctk.CTkLabel(
            self.tab_cpu, 
            text=self.get_text("cpu_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#AAAAAA"
        )
        self.cpu_lbl.pack(anchor="w", pady=(2, 2))

        self.cpu_input_frame = ctk.CTkFrame(self.tab_cpu, fg_color="transparent")
        self.cpu_input_frame.pack(fill="x", pady=(0, 2))

        self.cpu_threshold_var = ctk.StringVar(value="5")
        self.cpu_threshold_var.trace_add("write", self.cpu_entry_changed)

        self.cpu_entry = ctk.CTkEntry(
            self.cpu_input_frame, 
            width=60, 
            textvariable=self.cpu_threshold_var, 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            justify="center",
            height=25
        )
        self.cpu_entry.pack(side="left", padx=(0, 10))

        self.cpu_slider = ctk.CTkSlider(
            self.cpu_input_frame, 
            from_=2, 
            to=100, 
            number_of_steps=49,
            command=self.cpu_slider_changed,
            height=14
        )
        self.cpu_slider.set(5)
        self.cpu_slider.pack(side="left", expand=True, fill="x", pady=5)

        # Configurable Grace Period (Wait Time)
        self.cpu_grace_lbl = ctk.CTkLabel(
            self.tab_cpu, 
            text=self.get_text("cpu_grace_lbl"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#AAAAAA"
        )
        self.cpu_grace_lbl.pack(anchor="w", pady=(2, 2))

        self.cpu_grace_frame = ctk.CTkFrame(self.tab_cpu, fg_color="transparent")
        self.cpu_grace_frame.pack(fill="x", pady=(0, 2))

        self.cpu_grace_var = ctk.StringVar(value="2")
        self.cpu_grace_var.trace_add("write", self.cpu_grace_entry_changed)

        self.cpu_grace_entry = ctk.CTkEntry(
            self.cpu_grace_frame, 
            width=60, 
            textvariable=self.cpu_grace_var, 
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            justify="center",
            height=25
        )
        self.cpu_grace_entry.pack(side="left", padx=(0, 10))

        self.cpu_grace_slider = ctk.CTkSlider(
            self.cpu_grace_frame, 
            from_=1, 
            to=30, 
            number_of_steps=29,
            command=self.cpu_grace_slider_changed,
            height=14
        )
        self.cpu_grace_slider.set(2)
        self.cpu_grace_slider.pack(side="left", expand=True, fill="x", pady=5)

        self.cpu_usage_lbl = ctk.CTkLabel(
            self.tab_cpu, 
            text=self.get_text("cpu_usage_idle"), 
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#1F6AA5"
        )
        self.cpu_usage_lbl.pack(anchor="w", pady=(5, 0))

        # --- Global Controls (Progress and Status at Bottom) ---
        self.progress_bar = ctk.CTkProgressBar(self.main_frame, height=6, corner_radius=3)
        self.progress_bar.set(0)
        self.progress_bar.pack(fill="x", pady=(10, 2))

        self.countdown_lbl = ctk.CTkLabel(
            self.main_frame, 
            text=self.get_text("status_ready"), 
            font=ctk.CTkFont(family="Consolas", size=20, weight="bold"),
            text_color="#555555"
        )
        self.countdown_lbl.pack(pady=10)

        # Action Buttons (Bottom)
        self.btn_start = ctk.CTkButton(
            self, 
            text=self.get_text("btn_start"), 
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            height=50,
            corner_radius=0,
            command=self.toggle_timer,
            fg_color="#1F6AA5",
            hover_color="#144870"
        )
        self.btn_start.pack(fill="x", side="bottom")

        # Overwrite window close button behavior
        self.protocol("WM_DELETE_WINDOW", self.minimize_to_tray)

    def change_language(self, lang):
        self.lang_var.set(lang)
        
        # Translate main window elements
        self.title(self.get_text("title"))
        self.header_lbl.configure(text=self.get_text("header"))
        self.action_lbl.configure(text=self.get_text("action_lbl"))
        
        # Translate Segmented Button
        current_action = self.action_var.get()
        tr_actions = ["Kapat", "Uyku", "Yeniden Başlat"]
        en_actions = ["Shutdown", "Sleep", "Restart"]
        
        if lang == "TR":
            self.action_seg.configure(values=tr_actions)
            if current_action in en_actions:
                idx = en_actions.index(current_action)
                self.action_seg.set(tr_actions[idx])
                self.action_var.set(tr_actions[idx])
        else:
            self.action_seg.configure(values=en_actions)
            if current_action in tr_actions:
                idx = tr_actions.index(current_action)
                self.action_seg.set(en_actions[idx])
                self.action_var.set(en_actions[idx])

        # Translate tab labels
        self.time_lbl.configure(text=self.get_text("time_lbl"))
        self.net_lbl.configure(text=self.get_text("net_lbl"))
        self.net_grace_lbl.configure(text=self.get_text("net_grace_lbl"))
        self.cpu_lbl.configure(text=self.get_text("cpu_lbl"))
        self.cpu_grace_lbl.configure(text=self.get_text("cpu_grace_lbl"))

        # Translate tab headers
        tr_tabs = TAB_NAMES["TR"]
        en_tabs = TAB_NAMES["EN"]
        
        current_tab = self.tabview.get()
        
        if lang == "TR":
            old_names = en_tabs
            new_names = tr_tabs
        else:
            old_names = tr_tabs
            new_names = en_tabs
            
        new_dict = {}
        for old, new in zip(old_names, new_names):
            if old in self.tabview._tab_dict:
                new_dict[new] = self.tabview._tab_dict[old]
            elif new in self.tabview._tab_dict:
                new_dict[new] = self.tabview._tab_dict[new]
                
        self.tabview._tab_dict = new_dict
        self.tabview._segmented_button.configure(values=new_names)
        
        if current_tab in old_names:
            idx = old_names.index(current_tab)
            self.tabview.set(new_names[idx])
        elif current_tab in new_names:
            self.tabview.set(current_tab)
        
        # Update Idle Labels immediately
        self.update_idle_stats_display()

        # Update button text
        if self.timer_running:
            self.btn_start.configure(text=self.get_text("btn_stop"))
        else:
            self.btn_start.configure(text=self.get_text("btn_start"))

        # Update status labels if in ready state
        if not self.timer_running:
            self.countdown_lbl.configure(text=self.get_text("status_ready"))

        # Update tray menu
        self.update_tray_menu()

    def update_idle_stats_display(self):
        # Update speed display
        speed = self.current_download_speed
        if speed >= 1024:
            self.net_speed_lbl.configure(text=self.get_text("net_speed_val", value=f"{speed/1024:.2f} MB/s"))
        else:
            self.net_speed_lbl.configure(text=self.get_text("net_speed_val", value=f"{speed:.1f} KB/s"))

        # Update CPU display
        cpu = self.current_cpu_usage
        self.cpu_usage_lbl.configure(text=self.get_text("cpu_usage_val", value=cpu))

    def action_changed(self, value):
        self.action_var.set(value)

    def slider_changed(self, value):
        self.time_entry.delete(0, "end")
        self.time_entry.insert(0, str(int(value)))

    def entry_changed(self, *args):
        val = self.entry_var.get()
        if val.isdigit():
            mins = int(val)
            if 5 <= mins <= 180:
                self.time_slider.set(mins)

    def net_slider_changed(self, value):
        self.net_entry.delete(0, "end")
        self.net_entry.insert(0, str(int(value)))

    def net_entry_changed(self, *args):
        speed = parse_number(self.net_threshold_var.get())
        if speed is not None and 10 <= speed <= 2048:
            self.net_slider.set(speed)

    def net_grace_slider_changed(self, value):
        self.net_grace_entry.delete(0, "end")
        self.net_grace_entry.insert(0, str(int(value)))

    def net_grace_entry_changed(self, *args):
        val = self.net_grace_var.get()
        if val.isdigit():
            mins = int(val)
            if 1 <= mins <= 30:
                self.net_grace_slider.set(mins)

    def cpu_slider_changed(self, value):
        self.cpu_entry.delete(0, "end")
        self.cpu_entry.insert(0, str(int(value)))

    def cpu_entry_changed(self, *args):
        cpu = parse_number(self.cpu_threshold_var.get())
        if cpu is not None and 2 <= cpu <= 100:
            self.cpu_slider.set(cpu)

    def cpu_grace_slider_changed(self, value):
        self.cpu_grace_entry.delete(0, "end")
        self.cpu_grace_entry.insert(0, str(int(value)))

    def cpu_grace_entry_changed(self, *args):
        val = self.cpu_grace_var.get()
        if val.isdigit():
            mins = int(val)
            if 1 <= mins <= 30:
                self.cpu_grace_slider.set(mins)

    def start_idle_monitor(self):
        self.update_idle_stats()

    def update_idle_stats(self):
        if not self.winfo_exists():
            return

        # Calculate network speed
        try:
            current_bytes = psutil.net_io_counters().bytes_recv
            current_time = time.time()
            time_diff = current_time - self.last_net_time
            bytes_diff = current_bytes - self.last_net_bytes

            if bytes_diff < 0:
                # Counter was reset (adapter reconnect etc.): start a new baseline
                self.last_net_bytes = current_bytes
                self.last_net_time = current_time
            elif time_diff >= MIN_SPEED_SAMPLE_SECONDS:
                # Too short a window (e.g. the first call right after startup)
                # inflates the speed, so keep accumulating until it is long enough
                self.current_download_speed = (bytes_diff / time_diff) / 1024
                self.last_net_bytes = current_bytes
                self.last_net_time = current_time
        except Exception:
            pass

        # Calculate CPU usage
        try:
            cpu_usage = psutil.cpu_percent()
            self.current_cpu_usage = cpu_usage
        except Exception:
            pass

        if self.winfo_exists():
            self.update_idle_stats_display()
            self.after(1000, self.update_idle_stats)

    def setup_tray(self):
        # Create icon in memory
        image = self.create_tray_image()
        self.tray_icon = pystray.Icon("AutoOff", image, "AutoOff")
        self.update_tray_menu()
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def update_tray_menu(self):
        if self.tray_icon:
            menu = pystray.Menu(
                pystray.MenuItem(self.get_text("tray_show"), self.show_window, default=True),
                pystray.MenuItem(self.get_text("tray_cancel"), self.tray_cancel_timer),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.get_text("tray_exit"), self.quit_app)
            )
            self.tray_icon.menu = menu

    def create_tray_image(self):
        image = Image.new('RGB', (64, 64), color="#2E2E2E")
        dc = ImageDraw.Draw(image)
        dc.ellipse([8, 8, 56, 56], fill="#1F6AA5", outline="white", width=2)
        dc.line([32, 32, 32, 18], fill="white", width=3)
        dc.line([32, 32, 44, 32], fill="white", width=3)
        return image

    def show_window(self):
        self.after(0, self._show_window_main)

    def _show_window_main(self):
        if self.winfo_exists():
            self.deiconify()
            self.focus_force()

    def minimize_to_tray(self):
        self.withdraw()
        if self.tray_icon:
            self.tray_icon.notify(self.get_text("tray_notify_desc"), self.get_text("tray_notify_title"))

    def tray_cancel_timer(self):
        self.after(0, self.cancel_timer)

    def quit_app(self):
        self.after(0, self._quit_app_main)

    def _quit_app_main(self):
        self.timer_running = False
        if self.tray_icon:
            try:
                self.tray_icon.stop()
            except Exception:
                pass
        if self.winfo_exists():
            self.destroy()
        sys.exit(0)

    def toggle_timer(self):
        if self.timer_running:
            self.cancel_timer()
        else:
            self.start_timer()

    def get_active_mode(self):
        # Match the selected tab by its position, not by words in its title,
        # so renaming or translating a tab can't break mode detection.
        active_tab = self.tabview.get()
        for names in TAB_NAMES.values():
            if active_tab in names:
                return MODES[names.index(active_tab)]
        return MODES[0]

    def start_timer(self):
        self.active_mode = self.get_active_mode()

        if self.active_mode == "🕒 Süre":
            try:
                val = self.time_entry.get()
                if not val.isdigit(): raise ValueError
                minutes = int(val)
                if minutes <= 0: raise ValueError
                self.remaining_seconds = minutes * 60
                self.total_seconds = self.remaining_seconds
            except ValueError:
                messagebox.showerror("Hata / Error", self.get_text("err_invalid_time"))
                return
        elif self.active_mode == "🌐 İndirme":
            try:
                threshold = parse_number(self.net_entry.get())
                if threshold is None or threshold <= 0: raise ValueError
                
                grace_val = self.net_grace_entry.get()
                if not grace_val.isdigit(): raise ValueError
                grace_mins = int(grace_val)
                if grace_mins <= 0: raise ValueError
                
                self.grace_seconds = grace_mins * 60
                self.total_grace_seconds = self.grace_seconds
                self.net_threshold = threshold
            except ValueError:
                messagebox.showerror("Hata / Error", self.get_text("err_invalid_net"))
                return
        elif self.active_mode == "💻 Render":
            try:
                threshold = parse_number(self.cpu_entry.get())
                if threshold is None or threshold <= 0 or threshold > 100: raise ValueError
                
                grace_val = self.cpu_grace_entry.get()
                if not grace_val.isdigit(): raise ValueError
                grace_mins = int(grace_val)
                if grace_mins <= 0: raise ValueError
                
                self.grace_seconds = grace_mins * 60
                self.total_grace_seconds = self.grace_seconds
                self.cpu_threshold = threshold
            except ValueError:
                messagebox.showerror("Hata / Error", self.get_text("err_invalid_cpu"))
                return

        self.timer_running = True
        
        # Disable Inputs
        self.time_entry.configure(state="disabled")
        self.time_slider.configure(state="disabled")
        self.net_entry.configure(state="disabled")
        self.net_slider.configure(state="disabled")
        self.net_grace_entry.configure(state="disabled")
        self.net_grace_slider.configure(state="disabled")
        self.cpu_entry.configure(state="disabled")
        self.cpu_slider.configure(state="disabled")
        self.cpu_grace_entry.configure(state="disabled")
        self.cpu_grace_slider.configure(state="disabled")
        self.action_seg.configure(state="disabled")
        self.lang_seg.configure(state="disabled")
        
        # Update Button style
        self.btn_start.configure(
            text=self.get_text("btn_stop"), 
            fg_color="#C42B1C", 
            hover_color="#A00000"
        )
        self.countdown_lbl.configure(text_color="#2E7D32")
        
        # Start UI update loop
        self.stop_tick()
        self.update_timer()

    def schedule_tick(self):
        self.timer_job = self.after(1000, self.update_timer)

    def stop_tick(self):
        # Cancel the pending tick so a quick cancel + restart can't leave
        # two countdown loops running at once
        if self.timer_job is not None:
            try:
                self.after_cancel(self.timer_job)
            except Exception:
                pass
            self.timer_job = None

    def cancel_timer(self):
        self.timer_running = False
        self.stop_tick()
        
        # Reset inputs
        self.time_entry.configure(state="normal")
        self.time_slider.configure(state="normal")
        self.net_entry.configure(state="normal")
        self.net_slider.configure(state="normal")
        self.net_grace_entry.configure(state="normal")
        self.net_grace_slider.configure(state="normal")
        self.cpu_entry.configure(state="normal")
        self.cpu_slider.configure(state="normal")
        self.cpu_grace_entry.configure(state="normal")
        self.cpu_grace_slider.configure(state="normal")
        self.action_seg.configure(state="normal")
        self.lang_seg.configure(state="normal")
        
        # Reset button
        self.btn_start.configure(
            text=self.get_text("btn_start"), 
            fg_color="#1F6AA5", 
            hover_color="#144870"
        )
        
        # Reset display
        self.countdown_lbl.configure(text=self.get_text("status_ready"), text_color="#555555")
        self.progress_bar.set(0)
        self.title(self.get_text("title"))
        
        self.close_overlay()

    def close_overlay(self):
        overlay = self.overlay
        # Drop references first so no later tick touches a destroyed widget
        self.overlay = None
        self.overlay_label = None
        if overlay is not None:
            try:
                if overlay.winfo_exists():
                    overlay.destroy()
            except Exception:
                pass

    def update_timer(self):
        self.timer_job = None
        if not self.timer_running:
            return

        if self.active_mode == "🕒 Süre":
            if self.remaining_seconds > 0:
                hours, remainder = divmod(self.remaining_seconds, 3600)
                mins, secs = divmod(remainder, 60)
                time_str = f"{hours:02d}:{mins:02d}:{secs:02d}"
                
                self.countdown_lbl.configure(text=time_str)
                self.title(f"AutoOff - {time_str}")
                
                progress = (self.total_seconds - self.remaining_seconds) / self.total_seconds
                self.progress_bar.set(progress)
                
                if self.remaining_seconds <= 60:
                    if not self.overlay_is_open():
                        self.show_overlay()
                    
                    if self.overlay_is_open() and self.overlay_label is not None:
                        try:
                            self.overlay_label.configure(text=str(self.remaining_seconds))
                        except Exception:
                            pass
                        
                    if self.remaining_seconds <= 10 or self.remaining_seconds % 10 == 0:
                        try:
                            winsound.MessageBeep(winsound.MB_ICONWARNING)
                        except Exception:
                            pass
                            
                self.remaining_seconds -= 1
                self.schedule_tick()
            else:
                self.execute_action()

        elif self.active_mode == "🌐 İndirme":
            speed = getattr(self, 'current_download_speed', 0.0)
            threshold = self.net_threshold
            
            if speed < threshold:
                self.grace_seconds -= 1
                progress = (self.total_grace_seconds - self.grace_seconds) / self.total_grace_seconds
                self.progress_bar.set(progress)
                self.countdown_lbl.configure(
                    text=self.get_text("status_under_threshold", seconds=self.grace_seconds),
                    text_color="#E53935"
                )
                self.title(f"AutoOff - {self.grace_seconds}s")
            else:
                self.grace_seconds = self.total_grace_seconds
                self.progress_bar.set(0)
                self.countdown_lbl.configure(text=self.get_text("status_downloading"), text_color="#1F6AA5")
                self.title(self.get_text("status_downloading"))
                
            if self.grace_seconds <= 0:
                # Hand over to the 60 s countdown; the timer branch opens the
                # overlay itself, so it is created in exactly one place.
                self.active_mode = "🕒 Süre"
                self.remaining_seconds = 60
                self.total_seconds = 60
            self.schedule_tick()

        elif self.active_mode == "💻 Render":
            cpu = getattr(self, 'current_cpu_usage', 0.0)
            threshold = self.cpu_threshold
            
            if cpu < threshold:
                self.grace_seconds -= 1
                progress = (self.total_grace_seconds - self.grace_seconds) / self.total_grace_seconds
                self.progress_bar.set(progress)
                self.countdown_lbl.configure(
                    text=self.get_text("status_waiting", seconds=self.grace_seconds),
                    text_color="#E53935"
                )
                self.title(f"AutoOff - {self.grace_seconds}s")
            else:
                self.grace_seconds = self.total_grace_seconds
                self.progress_bar.set(0)
                self.countdown_lbl.configure(text=self.get_text("status_rendering"), text_color="#1F6AA5")
                self.title(self.get_text("status_rendering"))
                
            if self.grace_seconds <= 0:
                # Hand over to the 60 s countdown; the timer branch opens the
                # overlay itself, so it is created in exactly one place.
                self.active_mode = "🕒 Süre"
                self.remaining_seconds = 60
                self.total_seconds = 60
            self.schedule_tick()

    def overlay_is_open(self):
        if self.overlay is None:
            return False
        try:
            return bool(self.overlay.winfo_exists())
        except Exception:
            return False

    def show_overlay(self):
        # Never stack a second fullscreen overlay on top of an open one
        if self.overlay_is_open():
            return
        self.deiconify()
        
        self.overlay = ctk.CTkToplevel(self)
        self.overlay.attributes("-fullscreen", True)
        self.overlay.attributes("-topmost", True)
        self.overlay.configure(fg_color="#8B0000") 
        self.overlay.protocol("WM_DELETE_WINDOW", self.cancel_timer)
        
        self.overlay.focus_force()

        title_lbl = ctk.CTkLabel(
            self.overlay, 
            text=self.get_text("overlay_title"), 
            font=ctk.CTkFont(family="Segoe UI", size=36, weight="bold"),
            text_color="white"
        )
        title_lbl.pack(pady=(150, 10))

        # Action translation mapping
        action_name = self.action_var.get()
        # Ensure it has correct casing and translation
        desc_lbl = ctk.CTkLabel(
            self.overlay, 
            text=self.get_text("overlay_desc", action=action_name.upper()), 
            font=ctk.CTkFont(family="Segoe UI", size=18),
            text_color="#EEEEEE"
        )
        desc_lbl.pack(pady=10)
        
        self.overlay_label = ctk.CTkLabel(
            self.overlay, 
            text=str(max(0, self.remaining_seconds)), 
            font=ctk.CTkFont(family="Consolas", size=140, weight="bold"),
            text_color="white"
        )
        self.overlay_label.pack(expand=True)

        cancel_btn = ctk.CTkButton(
            self.overlay, 
            text=self.get_text("overlay_cancel"), 
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            fg_color="white",
            text_color="#8B0000",
            hover_color="#DDDDDD",
            height=60,
            corner_radius=10,
            command=self.cancel_timer
        )
        cancel_btn.pack(ipadx=40, ipady=10, pady=120)

    def execute_action(self):
        action = self.action_var.get()
        self.cancel_timer()
        
        cmd = ""
        if action in ["Kapat", "Shutdown"]:
            cmd = "shutdown /s /t 0"
        elif action in ["Yeniden Başlat", "Restart"]:
            cmd = "shutdown /r /t 0"
        elif action in ["Uyku", "Sleep"]:
            cmd = 'powershell -Command "Add-Type -Assembly \'System.Windows.Forms\'; [System.Windows.Forms.Application]::SetSuspendState(\'Suspend\', $false, $false);"'
        
        if cmd:
            os.system(cmd)

if __name__ == "__main__":
    app = ModernShutTimerApp()
    app.mainloop()
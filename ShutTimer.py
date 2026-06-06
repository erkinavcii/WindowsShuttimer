import customtkinter as ctk
from tkinter import messagebox
import os
import sys
import winsound

# Configure CustomTkinter appearance
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class ModernShutTimerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("AutoOff")
        self.geometry("380x460")
        self.resizable(False, False)
        
        # Center window on screen
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"+{x}+{y}")

        # State variables
        self.timer_running = False
        self.remaining_seconds = 0
        self.total_seconds = 0
        self.action_var = ctk.StringVar(value="Kapat")
        self.overlay = None

        self._setup_ui()

    def _setup_ui(self):
        # Top Header Frame
        self.header_frame = ctk.CTkFrame(self, height=60, corner_radius=0, fg_color="#1E1E24")
        self.header_frame.pack(fill="x", side="top")
        
        self.header_lbl = ctk.CTkLabel(
            self.header_frame, 
            text="⏱️ AutoOff Zamanlayıcı", 
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color="#FFFFFF"
        )
        self.header_lbl.pack(pady=15)

        # Main Container Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.pack(expand=True, fill="both", padx=25, pady=15)

        # Segmented Button (Action Selection)
        self.action_lbl = ctk.CTkLabel(
            self.main_frame, 
            text="Yapılacak İşlem", 
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#AAAAAA"
        )
        self.action_lbl.pack(anchor="w", pady=(5, 5))

        self.action_seg = ctk.CTkSegmentedButton(
            self.main_frame, 
            values=["Kapat", "Uyku", "Yeniden Başlat"],
            command=self.action_changed,
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold")
        )
        self.action_seg.set("Kapat")
        self.action_seg.pack(fill="x", pady=(0, 20))

        # Time Input Area
        self.time_lbl = ctk.CTkLabel(
            self.main_frame, 
            text="Süre Ayarı (Dakika)", 
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#AAAAAA"
        )
        self.time_lbl.pack(anchor="w", pady=(0, 5))

        # Horizontal layout for Slider and Entry
        self.time_input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.time_input_frame.pack(fill="x", pady=(0, 10))

        self.entry_var = ctk.StringVar(value="60")
        self.entry_var.trace_add("write", self.entry_changed)

        self.time_entry = ctk.CTkEntry(
            self.time_input_frame, 
            width=80, 
            textvariable=self.entry_var, 
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            justify="center",
            height=35
        )
        self.time_entry.pack(side="left", padx=(0, 10))

        self.time_slider = ctk.CTkSlider(
            self.time_input_frame, 
            from_=5, 
            to=180, 
            number_of_steps=35,
            command=self.slider_changed,
            height=20
        )
        self.time_slider.set(60)
        self.time_slider.pack(side="left", expand=True, fill="x", pady=7)

        # Progress bar (Hidden or empty initially)
        self.progress_bar = ctk.CTkProgressBar(self.main_frame, height=8, corner_radius=4)
        self.progress_bar.set(0)
        self.progress_bar.pack(fill="x", pady=(15, 5))

        # Countdown display
        self.countdown_lbl = ctk.CTkLabel(
            self.main_frame, 
            text="Hazır", 
            font=ctk.CTkFont(family="Consolas", size=24, weight="bold"),
            text_color="#555555"
        )
        self.countdown_lbl.pack(pady=20)

        # Action Buttons (Bottom)
        self.btn_start = ctk.CTkButton(
            self, 
            text="ZAMANLAYICIYI BAŞLAT", 
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            height=50,
            corner_radius=0,
            command=self.toggle_timer,
            fg_color="#1F6AA5",
            hover_color="#144870"
        )
        self.btn_start.pack(fill="x", side="bottom")

    def action_changed(self, value):
        self.action_var.set(value)

    def slider_changed(self, value):
        # Update entry box when slider moves (prevent trigger loops)
        self.time_entry.delete(0, "end")
        self.time_entry.insert(0, str(int(value)))

    def entry_changed(self, *args):
        # Update slider when typing in entry box
        val = self.entry_var.get()
        if val.isdigit():
            mins = int(val)
            if 5 <= mins <= 180:
                self.time_slider.set(mins)

    def toggle_timer(self):
        if self.timer_running:
            self.cancel_timer()
        else:
            self.start_timer()

    def start_timer(self):
        try:
            val = self.time_entry.get()
            if not val.isdigit():
                raise ValueError
            minutes = int(val)
            if minutes <= 0:
                raise ValueError
            
            self.remaining_seconds = minutes * 60
            self.total_seconds = self.remaining_seconds
            self.timer_running = True
            
            # Disable Inputs
            self.time_entry.configure(state="disabled")
            self.time_slider.configure(state="disabled")
            self.action_seg.configure(state="disabled")
            
            # Update Button style
            self.btn_start.configure(
                text="ZAMANLAYICIYI İPTAL ET", 
                fg_color="#C42B1C", 
                hover_color="#A00000"
            )
            self.countdown_lbl.configure(text_color="#2E7D32")
            
            # Start UI update loop
            self.update_timer()
            
        except ValueError:
            messagebox.showerror("Hata", "Lütfen 1'den büyük geçerli bir süre girin!")

    def cancel_timer(self):
        self.timer_running = False
        
        # Reset inputs
        self.time_entry.configure(state="normal")
        self.time_slider.configure(state="normal")
        self.action_seg.configure(state="normal")
        
        # Reset button
        self.btn_start.configure(
            text="ZAMANLAYICIYI BAŞLAT", 
            fg_color="#1F6AA5", 
            hover_color="#144870"
        )
        
        # Reset display
        self.countdown_lbl.configure(text="Hazır", text_color="#555555")
        self.progress_bar.set(0)
        self.title("AutoOff")
        
        if self.overlay:
            self.overlay.destroy()
            self.overlay = None

    def update_timer(self):
        if not self.timer_running:
            return

        if self.remaining_seconds > 0:
            # Format time HH:MM:SS
            hours, remainder = divmod(self.remaining_seconds, 3600)
            mins, secs = divmod(remainder, 60)
            time_str = f"{hours:02d}:{mins:02d}:{secs:02d}"
            
            self.countdown_lbl.configure(text=time_str)
            self.title(f"AutoOff - {time_str}")
            
            # Update progress bar
            progress = (self.total_seconds - self.remaining_seconds) / self.total_seconds
            self.progress_bar.set(progress)
            
            # Warning Overlay trigger (Last 60 seconds)
            if self.remaining_seconds <= 60:
                if not self.overlay:
                    self.show_overlay()
                
                # Update overlay text
                if self.overlay and hasattr(self, 'overlay_label'):
                    self.overlay_label.configure(text=str(self.remaining_seconds))
                    
                # Play alert sound
                if self.remaining_seconds <= 10 or self.remaining_seconds % 10 == 0:
                    try:
                        winsound.MessageBeep(winsound.MB_ICONWARNING)
                    except:
                        pass
                        
            self.remaining_seconds -= 1
            self.after(1000, self.update_timer)
        else:
            self.execute_action()

    def show_overlay(self):
        self.deiconify()
        
        # Create full screen top level window
        self.overlay = ctk.CTkToplevel(self)
        self.overlay.attributes("-fullscreen", True)
        self.overlay.attributes("-topmost", True)
        self.overlay.configure(fg_color="#8B0000") # Emergency Red
        self.overlay.protocol("WM_DELETE_WINDOW", self.cancel_timer)
        
        self.overlay.focus_force()

        title_lbl = ctk.CTkLabel(
            self.overlay, 
            text="OTOMATİK İŞLEM UYARISI", 
            font=ctk.CTkFont(family="Segoe UI", size=36, weight="bold"),
            text_color="white"
        )
        title_lbl.pack(pady=(150, 10))

        action_name = self.action_var.get().upper()
        desc_lbl = ctk.CTkLabel(
            self.overlay, 
            text=f"Bilgisayarınız Süre Dolduğu İçin {action_name} Konumuna Alınacak!", 
            font=ctk.CTkFont(family="Segoe UI", size=18),
            text_color="#EEEEEE"
        )
        desc_lbl.pack(pady=10)
        
        self.overlay_label = ctk.CTkLabel(
            self.overlay, 
            text=str(self.remaining_seconds), 
            font=ctk.CTkFont(family="Consolas", size=140, weight="bold"),
            text_color="white"
        )
        self.overlay_label.pack(expand=True)

        cancel_btn = ctk.CTkButton(
            self.overlay, 
            text="İPTAL ET (Hala Buradayım!)", 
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
        if action == "Kapat":
            cmd = "shutdown /s /t 0"
        elif action == "Yeniden Başlat":
            cmd = "shutdown /r /t 0"
        elif action == "Uyku":
            # Direct PowerShell command to suspend (bypasses Hibernation-instead-of-Sleep bug)
            cmd = 'powershell -Command "Add-Type -Assembly \'System.Windows.Forms\'; [System.Windows.Forms.Application]::SetSuspendState(\'Suspend\', $false, $false);"'
        
        # Execute system command
        if cmd:
            os.system(cmd)

if __name__ == "__main__":
    app = ModernShutTimerApp()
    app.mainloop()
from __future__ import annotations


from .deps import datetime, filedialog, messagebox, os, platform, psutil, requests, scrolledtext, socket, tk, ttk
from .report import message_parts, post, save_report
from .constants import ACCENT, APP_NAME, BG, BOT_TOKEN, CHAT_ID, FONT, PRIMARY, PROJECT_NAME, SIDEBAR_BG, STATUS_BG, VERSION, WEBSITE, YEAR

class OwlOSLightApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # ---------- DPI / SCALING FIX ----------
        self.tk.call("tk", "scaling", 1.0)

        # ---------- WINDOW ----------
        self.title(f"{PROJECT_NAME} - {VERSION}")
        self.configure(bg=BG)

        if platform.system() != "Windows":
            self.attributes("-zoomed", True)
        else:
            self.state("zoomed")

        self.minsize(1024, 600)
        self.attributes("-alpha", 0.999)
        self.image_path = None

        self.protocol("WM_DELETE_WINDOW", self.safe_exit)

        self.build_style()
        self.build_ui()

    def build_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except:
            pass

        style.configure(
            "Treeview",
            background=BG,
            foreground=PRIMARY,
            fieldbackground=BG,
            rowheight=22,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background=SIDEBAR_BG,
            foreground=PRIMARY,
            font=(FONT, 9, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#003300")],
            foreground=[("selected", PRIMARY)]
        )

    def build_ui(self):
        # ---------- HEADER ----------
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x")

        tk.Label(
            header,
            text=f"🦉 {APP_NAME}",
            fg=PRIMARY,
            bg=BG,
            font=(FONT, 18, "bold")
        ).pack(side="left", padx=12, pady=6)

        tk.Button(
            header,
            text="HOW TO USE",
            fg=PRIMARY,
            bg=BG,
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=PRIMARY,
            font=(FONT, 9, "bold"),
            command=self.show_help
        ).pack(side="right", padx=12)

        # ---------- PANED ----------
        paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg=BG, borderwidth=0, sashwidth=4)
        paned.pack(expand=True, fill="both")

        # ---------- LEFT PANEL (CONTROLS) ----------
        left = tk.Frame(paned, bg=SIDEBAR_BG)
        paned.add(left, minsize=300)

        tk.Label(
            left,
            text="CONTROL PANEL",
            fg=PRIMARY,
            bg=SIDEBAR_BG,
            font=(FONT, 12, "bold")
        ).pack(anchor="w", padx=12, pady=8)

        ttk.Separator(left).pack(fill="x", padx=10)

        # Inputs
        tk.Label(left, text="User Name / ID:", fg=PRIMARY, bg=SIDEBAR_BG, font=(FONT, 9)).pack(anchor="w", padx=12, pady=(12, 4))
        self.name_entry = tk.Entry(left, bg="#111", fg=PRIMARY, insertbackground=PRIMARY, font=(FONT, 10))
        self.name_entry.pack(fill="x", padx=12)

        tk.Label(left, text="Inquiry Category:", fg=PRIMARY, bg=SIDEBAR_BG, font=(FONT, 9)).pack(anchor="w", padx=12, pady=(12, 4))
        self.type_combo = ttk.Combobox(left, values=["Bug Report", "Feature Request", "Technical Support", "Security Alert"], state="readonly")
        self.type_combo.current(0)
        self.type_combo.pack(fill="x", padx=12)

        tk.Label(left, text="Describe the problem:", fg=PRIMARY, bg=SIDEBAR_BG, font=(FONT, 9)).pack(anchor="w", padx=12, pady=(12, 4))
        self.message = scrolledtext.ScrolledText(left, height=8, width=30, bg="#111", fg=PRIMARY, wrap="word",
                                                 insertbackground=PRIMARY, font=(FONT, 10))
        self.message.pack(fill="x", padx=12)

        # Agreement
        self.attach_sysinfo = tk.BooleanVar(value=True)
        self.check_btn = tk.Checkbutton(left, text="Attach System Intelligence", variable=self.attach_sysinfo, 
                                        bg=SIDEBAR_BG, fg=PRIMARY, selectcolor=BG, activebackground=SIDEBAR_BG, 
                                        activeforeground=PRIMARY, font=(FONT, 8))
        self.check_btn.pack(anchor="w", padx=12, pady=10)

        # Buttons
        tk.Button(
            left, text="ATTACH SCREENSHOT",
            bg="#222", fg=PRIMARY,
            font=(FONT, 9, "bold"),
            command=self.select_image
        ).pack(fill="x", padx=12, pady=5)

        self.image_label = tk.Label(left, text="No file attached", fg="gray", bg=SIDEBAR_BG, font=(FONT, 7))
        self.image_label.pack(anchor="w", padx=12)

        tk.Button(
            left, text="SUBMIT DATA (START)",
            bg=PRIMARY, fg=BG,
            font=(FONT, 9, "bold"),
            command=self.send_report
        ).pack(fill="x", padx=12, pady=(20, 4))

        tk.Button(
            left, text="STOP / CLEAR",
            bg=ACCENT, fg=BG,
            font=(FONT, 9, "bold"),
            command=self.clear_fields
        ).pack(fill="x", padx=12)

        # ---------- RIGHT PANEL (LOG & OUTPUT) ----------
        right = tk.Frame(paned, bg=BG)
        paned.add(right, minsize=600)

        columns = ("Timestamp", "Event", "Status")
        self.tree = ttk.Treeview(right, columns=columns, show="headings")
        self.tree.heading("Timestamp", text="TIME")
        self.tree.heading("Event", text="EVENT")
        self.tree.heading("Status", text="STATUS")
        self.tree.column("Timestamp", width=150)
        self.tree.column("Event", width=250)
        self.tree.column("Status", width=100)

        self.tree.pack(expand=True, fill="both", padx=8, pady=8)

        tk.Label(right, text="DETAILED LOG OUTPUT", fg=PRIMARY, bg=BG, font=(FONT, 9, "bold")).pack(anchor="w", padx=8)
        self.details = scrolledtext.ScrolledText(
            right, height=10, bg=BG, fg=PRIMARY,
            insertbackground=PRIMARY, font=(FONT, 9), borderwidth=1, highlightthickness=1, highlightbackground="#333"
        )
        self.details.pack(fill="x", padx=8, pady=(0, 8))
        self.log_message("System initialized. Ready for data transmission.")

        # ---------- STATUS BAR ----------
        tk.Label(
            self,
            text=f"ID: READY | {PROJECT_NAME} | {WEBSITE} | © {YEAR}",
            bg=STATUS_BG, fg="gray", font=(FONT, 8), anchor="w", padx=10
        ).pack(side="bottom", fill="x")

    # ================= LOGIC FUNCTIONS =================
    def log_message(self, msg):
        now = datetime.now().strftime("%H:%M:%S")
        self.details.insert(tk.END, f"[{now}] {msg}\n")
        self.details.see(tk.END)

    def select_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
        if file_path:
            self.image_path = file_path
            self.image_label.config(text=f"Attached: {os.path.basename(file_path)}", fg=PRIMARY)
            self.log_message(f"Image attached: {os.path.basename(file_path)}")

    def collect_system_info(self, online=True):
        try:
            mem = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            public_ip = "not asked (nothing is sent)"
            if online:
                try:
                    r = requests.get('https://api.ipify.org', timeout=5)
                    public_ip = r.text.strip() if r.ok else "unknown"
                except requests.RequestException:
                    public_ip = "Hidden/Offline"
            try:
                local_ip = socket.gethostbyname(socket.gethostname())
            except OSError:
                local_ip = "unknown"
            battery = psutil.sensors_battery()
            batt_status = f"{battery.percent:.0f}%" if battery else "A/C Power"

            return (
                f"🌐 Public IP: {public_ip}\n"
                f"🏠 Local IP: {local_ip}\n"
                f"🆔 Machine: {platform.node()}\n"
                f"🖥 OS: {platform.system()} {platform.release()}\n"
                f"🧠 CPU: {psutil.cpu_count()} Cores\n"
                f"📟 RAM Usage: {mem.percent}%\n"
                f"🔋 Battery: {batt_status}"
            )
        except Exception as e:
            return f"Data Collection Failed: {str(e)}"

    def send_report(self):
        name = self.name_entry.get().strip() or "Unknown_Node"
        msg_type = self.type_combo.get()
        message = self.message.get("1.0", tk.END).strip()
        if not message:
            messagebox.showwarning("Nothing to report", "Describe the problem first.")
            return

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        online = bool(BOT_TOKEN and CHAT_ID)
        profile = self.collect_system_info(online) if self.attach_sysinfo.get() else ""

        if not online:
            self.log_message("OWL_TG_BOT_TOKEN/OWL_TG_CHAT_ID not set — nothing is sent.")
            self.finish(name, msg_type, message, profile, now, "Not sent (no token)", "SAVED",
                        "No Telegram credentials configured.\n"
                        "Set OWL_TG_BOT_TOKEN and OWL_TG_CHAT_ID to enable delivery.")
            return

        self.log_message("Sending the report...")
        self.update_idletasks()
        try:
            for part in message_parts(name, msg_type, message, profile, now):
                post("sendMessage", data={"chat_id": CHAT_ID, "text": part, "parse_mode": "HTML"}, timeout=15)
            if self.image_path:
                with open(self.image_path, "rb") as photo:
                    post("sendPhoto", data={"chat_id": CHAT_ID}, files={"photo": photo}, timeout=60)
        except (OSError, ValueError) as e:
            why = str(e).replace(BOT_TOKEN, "***")      # the address holds the token
            self.log_message(f"Not sent: {why}")
            self.finish(name, msg_type, message, profile, now, "Not sent", "FAILED", f"Telegram did not take the report:\n{why}")
            return

        self.tree.insert("", 0, values=(datetime.now().strftime("%H:%M:%S"), "Report sent", "SUCCESS"))
        self.log_message("Telegram accepted the report.")
        messagebox.showinfo("Success", "The report was delivered to Telegram.")

    def finish(self, name, msg_type, message, profile, now, event, status, reason):
        """Keep a report that could not be delivered in a file."""
        try:
            path = save_report(name, msg_type, message, profile, now, self.image_path)
        except OSError as e:
            self.tree.insert("", 0, values=(datetime.now().strftime("%H:%M:%S"), event, "FAILED"))
            messagebox.showerror("Error", f"{reason}\n\nThe report could not be saved either: {e}")
            return
        self.tree.insert("", 0, values=(datetime.now().strftime("%H:%M:%S"), event, status))
        self.log_message(f"Report saved: {path}")
        show = messagebox.showerror if status == "FAILED" else messagebox.showinfo
        show("Not sent", f"{reason}\n\nThe report is saved in\n{path}")

    def show_help(self):
        help_win = tk.Toplevel(self)
        help_win.title("HOW TO USE - OWL OS")
        help_win.geometry("500x400")
        help_win.configure(bg=BG)
        help_win.resizable(False, False)

        content = tk.Text(help_win, bg=BG, fg=PRIMARY, font=(FONT, 10), padx=20, pady=20, borderwidth=0)
        content.pack(fill="both", expand=True)
        
        help_text = """
🦉 HOW TO USE OWL OS TOOL:

1. IDENTIFICATION: Enter your node name or ID.
2. CATEGORY: Select the type of data packet.
3. DESCRIPTION: Write what happened.
4. SCREENSHOT: (Optional) Attach a visual report.
5. INTELLIGENCE: Keep 'Attach System Intelligence' 
   checked for full technical profiling.
6. TRANSMISSION: Click 'SUBMIT'. Without Telegram
   credentials the report is saved in a file.

        """
        content.insert(tk.END, help_text)
        content.config(state=tk.DISABLED)

        tk.Button(help_win, text="DISMISS", bg=PRIMARY, fg=BG, font=(FONT, 9, "bold"), 
                  command=help_win.destroy).pack(pady=10)

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.message.delete("1.0", tk.END)
        self.details.delete("1.0", tk.END)
        self.image_path = None
        self.image_label.config(text="No file attached", fg="gray")
        self.log_message("Dashboard cleared.")

    def safe_exit(self):
        if messagebox.askyesno("Exit", f"Terminate {PROJECT_NAME}?"):
            self.destroy()

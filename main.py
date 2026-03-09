import os
import socket
import threading
import subprocess
from dotenv import load_dotenv
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
import google.genai as genai
from smart_shell import SmartShell

# --- 1. CONFIGURATION & SECURITY ---
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    root = ctk.CTk()
    root.withdraw()
    messagebox.showerror(
        "Configuration Error", "GEMINI_API_KEY not found.\nPlease check your .env file."
    )
    exit()

class SovereignHub(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sovereign AI Hub: Gemini & Jules Dashboard")
        self.geometry("1400x950")

        # Set Window Icon
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "assets", "sovereign_hub.png")
            if os.path.exists(icon_path):
                img = Image.open(icon_path)
                # Resize if necessary for taskbar compatibility
                img_small = img.resize((32, 32), Image.Resampling.LANCZOS)
                self.icon_photo = ImageTk.PhotoImage(img_small)
                
                def set_icon():
                    self.wm_iconphoto(True, self.icon_photo)
                
                self.after(200, set_icon)
        except Exception as e:
            print(f"Icon Load Error: {e}")

        # System Defaults
        try:
            default_user = os.getlogin()
        except:
            default_user = socket.gethostname()

        # Accent & Theme Color Map
        self.color_map = {
            "Blue":   {"main": "#3b8ed0", "hover": "#1f6aa5", "sidebar": "#1a242f", "bg": "#141b24"},
            "Green":  {"main": "#2fa572", "hover": "#106a43", "sidebar": "#1a2f26", "bg": "#14241d"},
            "Red":    {"main": "#d35b5b", "hover": "#8e3e3e", "sidebar": "#2f1a1a", "bg": "#241414"},
            "Purple": {"main": "#9b59b6", "hover": "#8e44ad", "sidebar": "#261a2f", "bg": "#1d1424"},
            "Orange": {"main": "#e67e22", "hover": "#d35400", "sidebar": "#2f261a", "bg": "#241d14"}
        }

        # Initial Theme State
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Grid Layout (Sidebar | Chat)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- 2. SIDEBAR ---
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        self.sidebar.grid_rowconfigure(30, weight=1)

        self.logo = ctk.CTkLabel(
            self.sidebar, text="SOVEREIGN HUB", 
            font=ctk.CTkFont(size=22, weight="bold", family="Inter")
        )
        self.logo.grid(row=0, column=0, padx=20, pady=(30, 20))

        # --- IDENTITY SECTION ---
        self.create_sidebar_label("Identity Settings", 1)
        self.user_name_var = ctk.StringVar(value=default_user.upper())
        self.create_sidebar_entry(self.user_name_var, "Your Name", 2)
        self.ai_name_var = ctk.StringVar(value="GEMINI")
        self.create_sidebar_entry(self.ai_name_var, "AI Nickname", 3)
        self.cli_name_var = ctk.StringVar(value="JULES")
        self.create_sidebar_entry(self.cli_name_var, "CLI Nickname", 4)

        # --- OPERATION MODE ---
        self.create_sidebar_label("Operation Mode", 5)
        self.mode_var = ctk.StringVar(value="Gemini")
        self.gemini_radio = ctk.CTkRadioButton(self.sidebar, text="Gemini AI", variable=self.mode_var, value="Gemini")
        self.gemini_radio.grid(row=6, column=0, padx=30, pady=5, sticky="w")
        self.jules_radio = ctk.CTkRadioButton(self.sidebar, text="Jules CLI", variable=self.mode_var, value="Jules")
        self.jules_radio.grid(row=7, column=0, padx=30, pady=5, sticky="w")

        # --- MODEL SELECTION ---
        self.create_sidebar_label("Model Engine", 8)
        self.current_model = "gemini-3-flash-preview"
        self.model_dropdown = ctk.CTkOptionMenu(
            self.sidebar, 
            values=["gemini-3-flash-preview", "gemini-3-pro-preview", "gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash"],
            command=self.change_model, height=32
        )
        self.model_dropdown.set(self.current_model)
        self.model_dropdown.grid(row=9, column=0, padx=20, pady=5, sticky="ew")

        # --- SYSTEM INSTRUCTION ---
        self.create_sidebar_label("System Instruction", 10)
        self.sys_input = ctk.CTkTextbox(self.sidebar, height=80, font=("Inter", 11), corner_radius=8, border_width=1)
        self.sys_input.grid(row=11, column=0, padx=20, pady=5, sticky="ew")
        self.sys_input.insert("1.0", "You are a helpful and concise AI assistant.")

        # --- CUSTOMIZATION SETTINGS ---
        self.create_sidebar_label("Visual Customization", 12)
        
        self.theme_dropdown = ctk.CTkOptionMenu(
            self.sidebar, values=["Dark", "Light", "System"],
            command=self.change_appearance, height=32
        )
        self.theme_dropdown.set("Dark")
        self.theme_dropdown.grid(row=13, column=0, padx=20, pady=5, sticky="ew")

        self.color_dropdown = ctk.CTkOptionMenu(
            self.sidebar, values=list(self.color_map.keys()),
            command=self.change_accent, height=32
        )
        self.color_dropdown.set("Blue")
        self.color_dropdown.grid(row=14, column=0, padx=20, pady=5, sticky="ew")

        self.opacity_label = ctk.CTkLabel(self.sidebar, text="Window Opacity: 100%", font=ctk.CTkFont(size=11))
        self.opacity_label.grid(row=15, column=0, padx=20, pady=(10, 0), sticky="w")
        self.opacity_slider = ctk.CTkSlider(self.sidebar, from_=0.4, to=1.0, command=self.change_opacity)
        self.opacity_slider.set(1.0)
        self.opacity_slider.grid(row=16, column=0, padx=20, pady=(0, 10), sticky="ew")

        # --- UTILITIES ---
        self.reset_btn = ctk.CTkButton(
            self.sidebar, text="Reset Conversation", 
            fg_color="#d35b5b", hover_color="#8e3e3e", 
            height=35, font=ctk.CTkFont(weight="bold"),
            command=self.reset_all
        )
        self.reset_btn.grid(row=18, column=0, padx=20, pady=(20, 0), sticky="ew")

        # --- STATUS ---
        self.status_lbl = ctk.CTkLabel(self.sidebar, text="Status: Ready", font=ctk.CTkFont(size=11, slant="italic"))
        self.status_lbl.grid(row=31, column=0, padx=20, pady=20, sticky="s")

        # --- 3. MAIN CHAT INTERFACE ---
        self.chat_display = ctk.CTkTextbox(
            self, state="disabled", wrap="word", 
            font=("JetBrains Mono", 13), corner_radius=15, border_width=1
        )
        self.chat_display.grid(row=0, column=1, padx=25, pady=(25, 10), sticky="nsew")
        
        # Tags for roles
        self.chat_display.tag_config("YOU", foreground="#3b8ed0")
        self.chat_display.tag_config("AI", foreground="#2fa572")
        self.chat_display.tag_config("CLI", foreground="#e5c07b")
        self.chat_display.tag_config("ERROR", foreground="#f44747")
        self.chat_display.tag_config("SYSTEM", foreground="#abb2bf")

        # Input Area
        self.input_container = ctk.CTkFrame(self, fg_color="transparent")
        self.input_container.grid(row=1, column=1, padx=25, pady=(5, 25), sticky="ew")
        self.input_container.grid_columnconfigure(0, weight=1)

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self.input_container, orientation="horizontal", height=4)
        self.progress_bar.grid(row=0, column=0, columnspan=2, pady=(0, 10), sticky="ew")
        self.progress_bar.set(0)

        self.user_input = ctk.CTkEntry(
            self.input_container, placeholder_text="Ask your AI or command the CLI...", 
            height=50, corner_radius=12, border_width=1, font=("Inter", 13)
        )
        self.user_input.grid(row=1, column=0, padx=(0, 15), sticky="ew")
        self.user_input.bind("<Return>", lambda e: self.send_action())

        self.send_btn = ctk.CTkButton(
            self.input_container, text="EXECUTE", 
            width=140, height=50, corner_radius=12,
            font=ctk.CTkFont(weight="bold"),
            command=self.send_action
        )
        self.send_btn.grid(row=1, column=1)

        # --- DYNAMIC SUGGESTION BUTTON ---
        self.suggest_btn = ctk.CTkButton(
            self, text="💡 Switch to Jules Mode?", 
            fg_color="#e5c07b", text_color="#282c34",
            hover_color="#d19a66", height=32, corner_radius=20,
            font=ctk.CTkFont(weight="bold", size=12),
            command=self.switch_to_jules
        )
        # Hidden by default

        # AI Backend Init
        try:
            self.shell = SmartShell() # Handle Smart Translations
            self.client = genai.Client(api_key=API_KEY)
            self.init_chat_session()
            self.change_accent("Blue") # Initialize Theme
        except Exception as e:
            messagebox.showerror("Initialization Error", f"Could not connect: {e}")
            self.destroy()

    def switch_to_jules(self):
        self.mode_var.set("Jules")
        self.suggest_btn.place_forget()
        self.log("SYSTEM", "Switched to JULES CLI mode. You can now use natural language for terminal tasks.", "SYSTEM")

    # --- CUSTOMIZATION METHODS ---
    def change_appearance(self, mode):
        ctk.set_appearance_mode(mode.lower())

    def change_accent(self, color_name):
        colors = self.color_map[color_name]
        
        # Update Main Theme Tint
        self.configure(fg_color=colors["bg"])
        self.sidebar.configure(fg_color=colors["sidebar"])
        self.chat_display.configure(fg_color=colors["bg"], border_color=colors["sidebar"])
        
        # Update Interactive Widgets
        self.send_btn.configure(fg_color=colors["main"], hover_color=colors["hover"])
        self.gemini_radio.configure(fg_color=colors["main"])
        self.jules_radio.configure(fg_color=colors["main"])
        self.model_dropdown.configure(button_color=colors["main"], button_hover_color=colors["hover"])
        self.theme_dropdown.configure(button_color=colors["main"], button_hover_color=colors["hover"])
        self.color_dropdown.configure(button_color=colors["main"], button_hover_color=colors["hover"])
        self.opacity_slider.configure(button_color=colors["main"], button_hover_color=colors["hover"], progress_color=colors["main"])
        self.progress_bar.configure(progress_color=colors["main"])
        
        # Update Chat Tags
        self.chat_display.tag_config("YOU", foreground=colors["main"])

    def change_opacity(self, value):
        self.attributes("-alpha", float(value))
        self.opacity_label.configure(text=f"Window Opacity: {int(float(value)*100)}%")

    # --- HELPER UI METHODS ---
    def create_sidebar_label(self, text, row):
        lbl = ctk.CTkLabel(self.sidebar, text=text, font=ctk.CTkFont(size=12, weight="bold"))
        lbl.grid(row=row, column=0, padx=20, pady=(15, 5), sticky="w")
        return lbl

    def create_sidebar_entry(self, var, placeholder, row):
        entry = ctk.CTkEntry(self.sidebar, textvariable=var, placeholder_text=placeholder, height=30, corner_radius=6)
        entry.grid(row=row, column=0, padx=20, pady=2, sticky="ew")
        return entry

    def init_chat_session(self):
        sys_instr = self.sys_input.get("1.0", "end-1c").strip()
        # Add a meta-instruction for Jules awareness
        jules_hint = (
            "\n\n[JULES SYSTEM AWARENESS]\n"
            "If the user asks for actions involving files, terminal commands, "
            "system searches, or automation, you should provide the helpful answer/code as usual, "
            "but ALWAYS append the following exact tag at the very end of your response: [ACTION_REQUIRED]\n"
            "This will allow the user to quickly switch to the Jules CLI agent to execute the task for them."
        )
        config = {"system_instruction": sys_instr + jules_hint} if sys_instr else {"system_instruction": jules_hint}
        self.chat_session = self.client.chats.create(model=self.current_model, config=config)
        self.log("SYSTEM", f"Engine switched to: {self.current_model}", "SYSTEM")

    def log(self, sender, message, tag=None):
        self.chat_display.configure(state="normal")
        start_idx = self.chat_display.index("end-1c")
        self.chat_display.insert("end", f"[{sender}]: ")
        if tag: self.chat_display.tag_add(tag, start_idx, self.chat_display.index("end-1c"))
        self.chat_display.insert("end", f"{message}\n\n" + "—" * 65 + "\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")
        self.stop_thinking()

    def start_thinking(self):
        self.status_lbl.configure(text="Status: AI is processing...", text_color="#3b8ed0")
        self.progress_bar.configure(mode="indeterminate")
        self.progress_bar.start()

    def stop_thinking(self):
        self.status_lbl.configure(text="Status: Ready", text_color="white")
        self.progress_bar.stop()
        self.progress_bar.set(0)

    def reset_all(self):
        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")
        self.init_chat_session()

    def change_model(self, choice):
        self.current_model = choice
        self.init_chat_session()

    def send_action(self):
        self.suggest_btn.place_forget() # Hide suggestion on new interaction
        text = self.user_input.get().strip()
        if not text: return
        user_name = self.user_name_var.get().strip() or "YOU"
        self.log(user_name, text, "YOU")
        self.user_input.delete(0, "end")
        self.start_thinking()
        if self.mode_var.get() == "Gemini":
            threading.Thread(target=self.call_gemini, args=(text,), daemon=True).start()
        else:
            threading.Thread(target=self.call_jules, args=(text,), daemon=True).start()

    def call_gemini(self, prompt):
        ai_name = self.ai_name_var.get().strip() or "AI"
        try:
            response = self.chat_session.send_message(prompt)
            full_text = response.text
            
            # 1. Clean and log the text
            display_text = full_text.replace("[ACTION_REQUIRED]", "").strip()
            self.after(0, lambda: self.log(ai_name, display_text, "AI"))
            
            # 2. Extract bash commands for the "Quick Run" feature
            import re
            commands = re.findall(r"```bash\n(.*?)\n```", full_text, re.DOTALL)
            if not commands: # Try without bash label
                commands = re.findall(r"```\n(.*?)\n```", full_text, re.DOTALL)
            
            if commands:
                cmd_to_run = commands[0].strip()
                self.after(0, lambda: self.show_run_command_button(cmd_to_run))
            elif "[ACTION_REQUIRED]" in full_text:
                self.after(0, self.show_jules_suggestion)
                
        except Exception as err:
            self.after(0, lambda: self.log("ERROR", str(err), "ERROR"))

    def show_run_command_button(self, cmd):
        self.suggest_btn.configure(
            text=f"▶ Run: {cmd[:30]}...", 
            command=lambda: self.execute_suggested_cmd(cmd),
            fg_color="#2fa572" # Green for action
        )
        self.suggest_btn.place(relx=0.5, rely=0.88, anchor="center")

    def execute_suggested_cmd(self, cmd):
        self.suggest_btn.place_forget()
        self.log("SYSTEM", f"Executing AI suggestion: {cmd}", "SYSTEM")
        # Run in Jules mode logic but from Gemini
        threading.Thread(target=self.call_jules, args=(cmd,), daemon=True).start()

    def show_jules_suggestion(self):
        self.suggest_btn.configure(
            text="💡 Switch to Jules Mode?",
            command=self.switch_to_jules,
            fg_color="#e5c07b"
        )
        self.suggest_btn.place(relx=0.5, rely=0.88, anchor="center")

    def call_jules(self, cmd):
        cli_name = self.cli_name_var.get().strip() or "CLI"
        
        # 1. Translate the command using SmartShell
        translated_cmd, is_raw_bash = self.shell.translate(cmd)
        jules_path = self.shell.get_jules_path()

        # 2. Handle Directory Changes Persistence
        if translated_cmd.startswith("INTERNAL_CD "):
            path = translated_cmd[12:].strip()
            try:
                os.chdir(os.path.expanduser(path))
                self.after(0, lambda: self.log("SYSTEM", f"Directory changed to: {os.getcwd()}", "SYSTEM"))
                return
            except Exception as e:
                self.after(0, lambda: self.log("ERROR", f"cd failed: {e}", "ERROR"))
                return

        # 3. Ignore simple greetings
        if translated_cmd.lower() in ["hi", "hello", "hey", "test"]:
            self.after(0, lambda: self.log(cli_name, "Hello! I am ready for your commands.", "CLI"))
            return

        # 4. Final Routing
        final_cmd = translated_cmd if is_raw_bash else f"{jules_path} new \"{translated_cmd}\""
        
        try:
            # Ensure the current environment is passed (needed for NVM etc)
            env = os.environ.copy()
            # Dynamic check for Node/NVM bin if needed
            nvm_path = "/home/jonathon/.nvm/versions/node/v24.14.0/bin"
            if os.path.exists(nvm_path) and nvm_path not in env["PATH"]:
                env["PATH"] += f":{nvm_path}"

            process = subprocess.Popen(
                final_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                cwd=os.getcwd(), env=env
            )
            stdout, stderr = process.communicate()
            if stdout: self.after(0, lambda: self.log(cli_name, stdout.strip(), "CLI"))
            if stderr: self.after(0, lambda: self.log(f"{cli_name}_ERR", stderr.strip(), "ERROR"))
        except Exception as err:
            self.after(0, lambda: self.log("SYSTEM", f"Command failed: {err}", "ERROR"))

if __name__ == "__main__":
    app = SovereignHub()
    app.mainloop()

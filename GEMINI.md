# Sovereign AI Hub: Project Context & Standards

This document serves as the internal context for AI agents (Gemini CLI and Jules) interacting with this codebase.

## 🏗️ Architectural Overview
- **`main.py`**: The entry point. Handles the `customtkinter` GUI lifecycle and thread-safe communication between the UI and AI backends.
- **`smart_shell.py`**: The intent translation layer. Converts natural language into either raw bash commands or `jules new` tasks.
- **`launch.sh` / `setup_launcher.sh`**: Deployment scripts for Linux desktop environments.

## 🛠️ Development Standards
- **Thread Safety**: All AI calls (Gemini/Jules) MUST be run in a separate `threading.Thread` to prevent the GUI from hanging.
- **UI Updates**: Any UI updates triggered from a background thread MUST use `self.after(0, func)` to ensure compatibility with Tkinter's main loop.
- **Error Handling**: Use the `self.log("ERROR", ...)` method to bubble up system failures to the user without crashing the application.

## 🧩 Modularity
Keep the GUI logic (`main.py`) and the command logic (`smart_shell.py`) strictly separated. New semantic shortcuts should be added to the `SmartShell` class, not the UI class.

## 🚫 Exclusions
Always respect `.geminiignore` and `.gitignore`. Do not attempt to process or index the `venv/` or `__pycache__` directories.

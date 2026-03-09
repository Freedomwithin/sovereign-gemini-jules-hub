import os
import subprocess

class SmartShell:
    def __init__(self):
        # Common folder mapping for quick navigation
        self.home = os.path.expanduser("~")
        self.common_folders = {
            "downloads": os.path.join(self.home, "Downloads"),
            "documents": os.path.join(self.home, "Documents"),
            "desktop": os.path.join(self.home, "Desktop"),
            "projects": os.path.join(self.home, "projects"),
            "home": self.home
        }
        
        # Shell utilities that should run as raw bash
        self.raw_utils = [
            "ls", "cat", "pwd", "mkdir", "rm", "cp", "mv", "touch", "grep", "find", 
            "git", "python", "pip", "npm", "open", "xdg-open", "nano", "vi", "vim", "code"
        ]

    def translate(self, user_input):
        """
        Translates natural language intent into a bash command or Jules task.
        Returns (final_command, is_raw_bash)
        """
        cmd = user_input.strip()
        cmd_lower = cmd.lower()
        
        # 1. Handle "go to" / "cd" semantic navigation
        navigation_triggers = ["go to ", "move to ", "jump to ", "cd "]
        for trigger in navigation_triggers:
            if cmd_lower.startswith(trigger):
                target = cmd[len(trigger):].strip().strip("\"'")
                return self._handle_navigation(target)

        # 2. Handle "open" semantic
        if cmd_lower.startswith("open "):
            target = cmd[5:].strip().strip("\"'")
            return f"open \"{target}\"", True

        # 3. Detect raw bash vs Jules natural language
        first_word = cmd.split()[0] if cmd.split() else ""
        
        is_raw = (
            first_word in self.raw_utils or 
            "|" in cmd or ">" in cmd or 
            "/" in first_word or "." in first_word or
            cmd.startswith("./") or cmd.startswith("/")
        )
        
        return cmd, is_raw

    def _handle_navigation(self, target):
        """Resolves semantic folder names and returns a cd command."""
        target_lower = target.lower()
        
        # Check mapping (e.g., "go to downloads")
        if target_lower in self.common_folders:
            path = self.common_folders[target_lower]
        else:
            path = target
            
        # We return a special internal flag for CD so the GUI can handle persistence
        return f"INTERNAL_CD {path}", True

    def get_jules_path(self):
        """Finds the absolute path to jules."""
        try:
            path = subprocess.check_output(["which", "jules"], text=True).strip()
            if path: return path
        except:
            fallback = "/home/jonathon/.nvm/versions/node/v24.14.0/bin/jules"
            if os.path.exists(fallback): return fallback
        return "jules"

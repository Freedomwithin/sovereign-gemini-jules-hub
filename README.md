# Sovereign AI Hub: Gemini & Jules Dashboard

[Come check out the live demo here!](https://vimeo.com/user224914929)

Sovereign AI Hub is a one-of-a-kind, local-first GUI dashboard designed to unify AI models and CLI automation. Currently the only interface specifically built to harness the power of Google's newest Gemini and Jules CLI ecosystems.

---

## Features

- **Multi-Accent Themes:** Choose between Blue, Green, Red, Purple, or Orange visual styles.
- **Identity Customization:** Set personalized nicknames for yourself, the AI, and the CLI.
- **Operation Modes:** Toggle between Gemini AI (Natural Language) and Jules CLI (System Commands) in a single interface.
- **Smart Shell Translation:** Use natural language like "go to downloads" or "open README.md" instead of strict terminal syntax.
- **Quick-Run Suggestions:** One-click execution for bash commands suggested by Gemini.
- **Model Engine Control:** Switch between different Gemini model versions on the fly.
- **Real-time System Instructions:** Update the AI's core instructions or personality directly from the sidebar.
- **Window Opacity:** Adjust transparency to keep the dashboard visible while working in other applications.
- **Modern UI:** Responsive dark-mode interface built with customtkinter for a professional feel.

---

## 📅 Coming Soon & Future Roadmap

The Sovereign Hub is a living project. We are working on several advanced features to further bridge the gap between human intent and system execution:

- **🤖 Agentic Swarm Orchestration:** The ability to launch and manage multiple Jules agents simultaneously for complex, multi-repo tasks.
- **📁 Active File Watcher:** Real-time UI updates when the AI or Jules modifies your project files.
- **☁️ Sovereign Cloud Sync:** Optional, encrypted sync for your chat history and "Smart Shell" aliases across multiple devices.
- **🎨 Custom Theme Engine:** Create and share your own accent palettes and UI layouts.
- **📊 Performance Analytics:** Track AI token usage and agent success rates directly in the dashboard.

---

## Smart Shell & Semantic Shortcuts

The Jules CLI mode includes a translation layer that understands human-centric commands. You don't need to be a terminal expert to navigate your system:

- **Navigation:** Use `go to`, `move to`, or `jump to` followed by a folder name (e.g., `go to documents` or `jump to projects`).
- **Common Paths:** Shortcuts for `Downloads`, `Documents`, `Desktop`, and `Projects` are built-in.
- **Direct Opening:** Typing `open filename.txt` will automatically use your system's default application.
- **Smart Routing:** The Hub automatically determines if a command should be run as a local Bash script or sent to the Jules Agent for complex tasks.

---

## Optimal Workflow: Using the Hub as a Command Center

To get the most out of the Sovereign Hub, follow this workflow for complex project tasks (like debugging your `trustchain` frontend):

1. **Research in Gemini Mode:** Ask Gemini questions about your code or logic. Gemini will provide explanations and suggest terminal commands in code blocks.
2. **One-Click Execution:** When Gemini suggests a command (like `cat main.py` or `grep "error" log.txt`), click the green **▶ Run** button that appears.
3. **Agentic Tasks in Jules Mode:** For high-level tasks that require an agent to "think" (e.g., "Check the logic in main.py and fix the login bug"), switch to **Jules Mode** and type your request in plain English. The Hub will route this to the Jules agent and provide a tracking link.

---

## Installation and Setup

### Prerequisites
To use the full capabilities of the hub, ensure the following are installed:

1. **Gemini CLI:** The core engine for Gemini AI interactions.
   `npm install -g @google/gemini-cli`

2. **Jules CLI:** An advanced agent for system automation and file management.
   `npm install -g @google/jules`

### Local Installation (Linux/Mint/Ubuntu)

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/Freedomwithin/sovereign-gemini-jules-hub.git
   cd sovereign-gemini-jules-hub
   ```


2. **Environment Setup:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **API Configuration:**
   Create a `.env` file in the root directory and add your GEMINI_API_KEY.
   ```bash
   cp .env.example .env
   ```

4. **Desktop Launcher:**
   ```bash
   chmod +x setup_launcher.sh
   ./setup_launcher.sh
   ```
   *Note: On Linux Mint, right-click the desktop icon and select "Allow Launching".*

---

## Agent Configuration (Advanced)

The Sovereign Hub follows professional AI workspace standards. You can control the AI's behavior and access by placing these files in your project root:

### AGENT.md (or GEMINI.md)
This file acts as a persistent instruction manual. While the sidebar allows for temporary changes, AGENT.md ensures the AI adheres to your project's coding standards and long-term goals. Jules and Gemini will automatically read this file for context.

### .aiignore (or .geminiignore)
Use this to hide specific folders—such as node_modules, venv, or .git—from the AI's view. This improves performance and ensures the AI focuses only on relevant project files.

---

## Sovereign AI Subscription ($10/Month)

The Sovereign AI Subscription offers a complete productivity suite integrated with the Google ecosystem for $10 a month.

- **Gemini 3.0 Pro Access:** Use the highest-tier reasoning and performance models.
- **Jules CLI Pro:** Advanced agentic capabilities for complex coding and system administration.
- **Google Drive Sync:** Automatically backup and sync your workspace and chat history.
- **Calendar & Mail Integration:** Manage your schedule and communications directly from the hub.
- **Privacy First:** Local-first architecture ensures you maintain control over your data.

By providing model access and a powerful CLI agent for half the price of standard AI subscriptions, the Sovereign suite functions as a comprehensive AI operating system.

---

## Usage

### Desktop Application
Double-click the Sovereign AI Hub icon on your desktop.

### Terminal
```bash
./launch.sh
```

---

## Contributing
Contributions for new features, model support, or UI improvements are welcome. Please submit a pull request for review.

---

*A community-driven project for a more sovereign AI future.*

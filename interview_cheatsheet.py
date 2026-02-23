#!/usr/bin/env python3
"""Interview cheat sheet popout for Slack Desktop Engineer role."""

import os
import tkinter as tk
from tkinter import ttk


def build_gui():
    root = tk.Tk(className="slack-interview-prep")
    root.title("Slack Desktop Engineer - Interview Cheat Sheet")
    root.geometry("780x700")
    root.configure(bg="#1a1a2e")
    root.attributes("-topmost", True)
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", "interview.png")
    if os.path.exists(icon_path):
        root.iconphoto(True, tk.PhotoImage(file=icon_path))

    style = ttk.Style()
    style.theme_use("clam")

    # Colors
    BG = "#1a1a2e"
    CARD = "#16213e"
    ACCENT = "#e94560"
    TEXT = "#eaeaea"
    MUTED = "#a0a0b0"
    HIGHLIGHT = "#0f3460"
    GREEN = "#4ecca3"

    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=CARD, foreground=TEXT,
                    padding=[14, 6], font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab",
              background=[("selected", ACCENT)],
              foreground=[("selected", "#ffffff")])

    # Header
    header = tk.Frame(root, bg=ACCENT, height=60)
    header.pack(fill="x")
    header.pack_propagate(False)
    tk.Label(header, text="Desktop Application Engineer, Electron",
             font=("Segoe UI", 15, "bold"), fg="#fff", bg=ACCENT).pack(side="left", padx=16)
    tk.Label(header, text="Slack / Salesforce  |  Hiring Manager Round",
             font=("Segoe UI", 10), fg="#ffccd5", bg=ACCENT).pack(side="right", padx=16)

    # Role bar
    role_bar = tk.Frame(root, bg=HIGHLIGHT, height=36)
    role_bar.pack(fill="x")
    role_bar.pack_propagate(False)
    tk.Label(role_bar,
             text="Team: Architecture & Systems  |  Focus: Electron, Chromium, Node.js, V8, Performance, Security, OSS",
             font=("Segoe UI", 9), fg=MUTED, bg=HIGHLIGHT).pack(padx=12, pady=6)

    # Tabs
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=8, pady=8)

    def make_tab(parent, bg_color):
        frame = tk.Frame(parent, bg=bg_color)
        canvas = tk.Canvas(frame, bg=bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=bg_color)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        def _on_linux_scroll(event):
            if event.num == 4:
                canvas.yview_scroll(-3, "units")
            elif event.num == 5:
                canvas.yview_scroll(3, "units")

        canvas.bind("<MouseWheel>", _on_mousewheel)
        canvas.bind("<Button-4>", _on_linux_scroll)
        canvas.bind("<Button-5>", _on_linux_scroll)

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        return frame, inner

    def section(parent, title, items, bullet_color=ACCENT):
        tk.Label(parent, text=title, font=("Segoe UI", 12, "bold"),
                 fg=ACCENT, bg=CARD, anchor="w").pack(fill="x", padx=12, pady=(14, 4))
        for item in items:
            row = tk.Frame(parent, bg=CARD)
            row.pack(fill="x", padx=20, pady=1)
            var = tk.BooleanVar(value=False)
            cb = tk.Checkbutton(row, variable=var, bg=CARD, activebackground=CARD,
                                selectcolor=CARD, highlightthickness=0, bd=0)
            cb.pack(side="left", anchor="n")
            bl = tk.Label(row, text="\u25b8", fg=bullet_color, bg=CARD,
                     font=("Segoe UI", 10))
            bl.pack(side="left", anchor="n", padx=(0, 6))
            tl = tk.Label(row, text=item, font=("Segoe UI", 10), fg=TEXT, bg=CARD,
                     wraplength=620, justify="left", anchor="nw")
            tl.pack(side="left", fill="x")
            def _tog(bl=bl, tl=tl, bc=bullet_color, v=var):
                if v.get():
                    tl.configure(fg=MUTED, font=("Segoe UI", 10, "overstrike"))
                    bl.configure(fg=MUTED)
                else:
                    tl.configure(fg=TEXT, font=("Segoe UI", 10))
                    bl.configure(fg=bc)
            var.trace_add("write", lambda *a, t=_tog: t())

    # --- Tab 1: What They Care About ---
    tab1_frame, tab1 = make_tab(notebook, CARD)
    notebook.add(tab1_frame, text="  Key Priorities  ")

    section(tab1, "What the Hiring Manager Cares About", [
        "Chromium/Electron depth - Can you work at the browser engine level?",
        "Cross-functional leadership - Can you drive projects across teams?",
        "Stability & security mindset - OS-level concerns, not just app-level",
        "Developer productivity - Improving the experience for other engineers",
        "Communication - Identifying and resolving gaps across teams",
        "Open source experience - Contributions to large-scale projects",
    ])

    section(tab1, "Company Context", [
        "Slack desktop = one of the most widely-used Electron apps in the world",
        "Early Electron adopter (formerly Atom Shell)",
        "Major client architecture rewrite ~2019-2020 for performance",
        "Deals with: multi-workspace, memory at scale, OS integrations, a11y",
        "Salesforce acquired Slack in 2021 for ~$27.7B",
    ], bullet_color=GREEN)

    # --- Tab 2: Technical Topics ---
    tab2_frame, tab2 = make_tab(notebook, CARD)
    notebook.add(tab2_frame, text="  Technical  ")

    section(tab2, "Chromium / Electron Internals", [
        "Process model: main process (Node.js) + renderer processes (Chromium)",
        "Context isolation & contextBridge (security boundary preload <-> renderer)",
        "BrowserWindow, webContents, IPC (ipcMain / ipcRenderer)",
        "Chromium multi-process: browser, renderer, GPU processes",
        "V8 isolates, garbage collection, memory management",
        "Update mechanism: autoUpdater, Squirrel",
        "Native modules: N-API, node-gyp",
        "Sandboxing in Chromium/Electron",
    ])

    section(tab2, "Performance Profiling", [
        "Chrome DevTools: Performance tab, Memory tab, heap snapshots",
        "process.memoryUsage(), performance.mark() / measure()",
        "Chromium tracing: chrome://tracing, --trace-startup",
        "V8 flags: --prof, --trace-gc",
        "Electron: app.getAppMetrics(), contentTracing API",
        "Common issues: renderer bloat, IPC overhead, native module costs",
    ], bullet_color=GREEN)

    section(tab2, "Security", [
        "Context isolation prevents prototype pollution (renderer -> preload)",
        "nodeIntegration: false as default (and why it matters)",
        "Content Security Policy in Electron",
        "Remote code execution risks",
        "Chromium CVE patching cadence - keeping up to date",
        "Sandboxing renderer processes",
        "Secure handling of <webview> tags",
    ], bullet_color="#f0a500")

    # --- Tab 3: Behavioral / STAR ---
    tab3_frame, tab3 = make_tab(notebook, CARD)
    notebook.add(tab3_frame, text="  Behavioral  ")

    section(tab3, "Likely Questions", [
        "Tell me about a time you led a project across multiple teams.",
        "How do you handle conflicting priorities between teams?",
        "How do you communicate technical decisions to non-technical stakeholders?",
        "What open source projects have you contributed to?",
        "How do you approach a large, unfamiliar codebase?",
        "How do you handle upstream/downstream dependency management?",
    ])

    section(tab3, "Have STAR Stories Ready For", [
        "A cross-team project you led (Situation, Task, Action, Result)",
        "A time you resolved a communication gap between teams",
        "A time you balanced technical merit with stakeholder needs",
        "A difficult debugging session you navigated",
        "An open source contribution you're proud of",
    ], bullet_color=GREEN)

    section(tab3, "Architecture / Design Questions", [
        "How would you design an auto-update system for a desktop app?",
        "How would you migrate a large Electron app to a newer major version?",
        "What decisions would you make to improve developer productivity?",
    ], bullet_color="#f0a500")

    # --- Tab 4: Your Questions ---
    tab4_frame, tab4 = make_tab(notebook, CARD)
    notebook.add(tab4_frame, text="  Ask Them  ")

    section(tab4, "Questions for the Hiring Manager (pick 3-4)", [
        "What does the desktop team's roadmap look like for the next 6-12 months?",
        "What's the team's relationship with Electron upstream? Do you contribute back?",
        "What's the biggest technical challenge the desktop team is facing right now?",
        "How do you balance stability/maintenance vs. new feature development?",
        "What does on-call / incident response look like for desktop issues?",
        "How does the team measure developer productivity improvements?",
        "What does success look like in this role in the first 6 months?",
        "How large is the desktop team, and how is it structured?",
    ])

    # --- Tab 5: Reminders ---
    tab5_frame, tab5 = make_tab(notebook, CARD)
    notebook.add(tab5_frame, text="  Reminders  ")

    section(tab5, "Before the Call", [
        "Research the hiring manager on LinkedIn",
        "Have 2-3 STAR stories rehearsed (cross-team, debugging, OSS)",
        "Pick 3-4 questions from the 'Ask Them' tab",
        "Be specific - use concrete examples from your experience",
        "Show genuine enthusiasm for desktop platform engineering",
    ])

    section(tab5, "During the Call", [
        "Listen carefully before answering - it's OK to pause and think",
        "Tie answers back to Electron/Chromium/desktop whenever possible",
        "Mention specific tools: DevTools, heap snapshots, V8 profiling",
        "Show you understand the scale of Slack's desktop challenges",
        "Be honest about what you don't know - show how you'd learn it",
    ], bullet_color=GREEN)

    section(tab5, "Compensation Reference", [
        "Standard range: $117,200 - $176,700/yr",
        "SF/NYC metro: $141,200 - $194,200/yr",
        "Excludes bonuses, equity, and benefits",
    ], bullet_color="#f0a500")

    # Footer
    footer = tk.Frame(root, bg=BG, height=28)
    footer.pack(fill="x")
    footer.pack_propagate(False)
    tk.Label(footer, text="Always on top | Good luck!",
             font=("Segoe UI", 9, "italic"), fg=MUTED, bg=BG).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    build_gui()

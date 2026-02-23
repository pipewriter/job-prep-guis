#!/usr/bin/env python3
"""Analysis of what this role actually is and why it exists."""

import os
import tkinter as tk
from tkinter import ttk


def build_gui():
    root = tk.Tk(className="slack-role-analysis")
    root.title("What Is This Role, Actually? - Slack Desktop Engineer")
    root.geometry("860x740")
    root.configure(bg="#0d1117")
    root.attributes("-topmost", True)
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", "role.png")
    if os.path.exists(icon_path):
        root.iconphoto(True, tk.PhotoImage(file=icon_path))

    style = ttk.Style()
    style.theme_use("clam")

    BG = "#0d1117"
    CARD = "#161b22"
    TEXT = "#e6edf3"
    MUTED = "#8b949e"
    BORDER = "#30363d"
    ACCENT = "#f0883e"
    GREEN = "#3fb950"
    BLUE = "#58a6ff"
    PURPLE = "#bc8cff"
    RED = "#f85149"
    YELLOW = "#d29922"
    CYAN = "#39d353"

    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=BORDER, foreground=TEXT,
                    padding=[12, 5], font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab",
              background=[("selected", ACCENT)],
              foreground=[("selected", "#ffffff")])

    header = tk.Frame(root, bg="#9b4d1c", height=56)
    header.pack(fill="x")
    header.pack_propagate(False)
    tk.Label(header, text="What Is This Role, Actually?",
             font=("Segoe UI", 15, "bold"), fg="#fff", bg="#9b4d1c").pack(side="left", padx=16)
    tk.Label(header, text="Reading Between the Lines",
             font=("Segoe UI", 10), fg="#ffd4b0", bg="#9b4d1c").pack(side="right", padx=16)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=6, pady=6)

    def make_tab(parent, bg_color):
        frame = tk.Frame(parent, bg=bg_color)
        canvas = tk.Canvas(frame, bg=bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=bg_color)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        canvas.bind("<Button-4>", lambda e: canvas.yview_scroll(-3, "units"))
        canvas.bind("<Button-5>", lambda e: canvas.yview_scroll(3, "units"))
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
                     wraplength=680, justify="left", anchor="nw")
            tl.pack(side="left", fill="x")
            def _tog(bl=bl, tl=tl, bc=bullet_color, v=var):
                if v.get():
                    tl.configure(fg=MUTED, font=("Segoe UI", 10, "overstrike"))
                    bl.configure(fg=MUTED)
                else:
                    tl.configure(fg=TEXT, font=("Segoe UI", 10))
                    bl.configure(fg=bc)
            var.trace_add("write", lambda *a, t=_tog: t())

    def callout(parent, text, color=YELLOW):
        frame = tk.Frame(parent, bg=color, padx=2, pady=2)
        frame.pack(fill="x", padx=16, pady=(10, 4))
        inner = tk.Frame(frame, bg="#1c1c2e", padx=12, pady=8)
        inner.pack(fill="x")
        tk.Label(inner, text=text, font=("Segoe UI", 10, "italic"),
                 fg=color, bg="#1c1c2e", wraplength=700,
                 justify="left", anchor="nw").pack(fill="x")

    def subsection(parent, title, items, bullet_color=MUTED):
        tk.Label(parent, text=title, font=("Segoe UI", 10, "bold"),
                 fg=YELLOW, bg=CARD, anchor="w").pack(fill="x", padx=24, pady=(10, 2))
        for item in items:
            row = tk.Frame(parent, bg=CARD)
            row.pack(fill="x", padx=34, pady=1)
            var = tk.BooleanVar(value=False)
            cb = tk.Checkbutton(row, variable=var, bg=CARD, activebackground=CARD,
                                selectcolor=CARD, highlightthickness=0, bd=0)
            cb.pack(side="left", anchor="n")
            bl = tk.Label(row, text="\u2022", fg=bullet_color, bg=CARD,
                     font=("Segoe UI", 9))
            bl.pack(side="left", anchor="n", padx=(0, 6))
            tl = tk.Label(row, text=item, font=("Segoe UI", 9), fg=MUTED, bg=CARD,
                     wraplength=640, justify="left", anchor="nw")
            tl.pack(side="left", fill="x")
            def _tog(bl=bl, tl=tl, bc=bullet_color, v=var):
                if v.get():
                    tl.configure(fg=BORDER, font=("Segoe UI", 9, "overstrike"))
                    bl.configure(fg=BORDER)
                else:
                    tl.configure(fg=MUTED, font=("Segoe UI", 9))
                    bl.configure(fg=bc)
            var.trace_add("write", lambda *a, t=_tog: t())

    # =====================================================================
    # Tab 1: The Big Picture
    # =====================================================================
    t1f, t1 = make_tab(notebook, CARD)
    notebook.add(t1f, text="  The Big Picture  ")

    callout(t1,
        "This is NOT a product feature role. You are not building Slack features. "
        "You are maintaining and evolving the platform that Slack runs on. "
        "Think of it as: you build the stage, other teams perform on it.")

    section(t1, "What the Role Actually Is", [
        "You are the Electron/Chromium expert for one of the largest Electron apps on Earth",
        "Slack has ~40M+ daily active users. The desktop client is the primary interface for most.",
        "The 'Desktop team' owns the framework layer BENEATH the product UI",
        "You sit in 'Architecture & Systems' - this is infrastructure, not product",
        "Your 'customers' are other Slack engineering teams who build on your platform",
    ], bullet_color=BLUE)

    section(t1, "The Core Problem This Role Solves", [
        "Electron wraps Chromium, but at Slack's scale, Electron's abstractions leak constantly",
        "When 40M users hit edge cases, those edge cases become daily fires",
        "Chromium ships a new version every ~4 weeks. Each one can break things.",
        "Every Chromium CVE is a potential headline: 'Slack vulnerability exposes enterprise data'",
        "Memory, CPU, battery, startup time - desktop perf directly impacts enterprise sales",
        "Someone has to understand the ENTIRE stack: OS -> Chromium -> Electron -> Slack",
    ], bullet_color=RED)

    callout(t1,
        "The naive answer to 'why go deep into Chromium?' is: because at Slack's scale, "
        "you can't treat Chromium as a black box. When a renderer process OOMs on a "
        "customer's 32-workspace setup, 'just use Electron APIs' won't cut it. You need "
        "to understand V8 heap limits, Chromium's process model, and PartitionAlloc to "
        "actually diagnose and fix it.", color=BLUE)

    # =====================================================================
    # Tab 2: Day-to-Day Work
    # =====================================================================
    t2f, t2 = make_tab(notebook, CARD)
    notebook.add(t2f, text="  Day to Day  ")

    callout(t2,
        "A guess at how time breaks down: ~30% upgrade/maintenance, ~25% performance, "
        "~20% developer experience, ~15% security, ~10% architecture/design.",
        color=ACCENT)

    section(t2, "The Electron Upgrade Treadmill (~30%)", [
        "Electron releases a new major version every ~8 weeks, tracking Chromium",
        "Each upgrade: audit breaking changes, test regressions, fix compatibility issues",
        "Slack likely maintains patches on top of Electron (custom fork or patch set)",
        "Rebasing those patches on each new Electron version is painstaking work",
        "Must assess which Chromium changes affect Slack (new APIs, removed features, behavior changes)",
        "Coordinate with product teams: 'this upgrade breaks X, here's the migration path'",
    ])

    section(t2, "Performance Investigation & Optimization (~25%)", [
        "Profile startup time: Electron init -> main process ready -> first window painted",
        "Hunt memory leaks: users with 10+ workspaces open for days/weeks at a time",
        "Investigate renderer jank: 'typing in channel X lags on Windows with 4 workspaces open'",
        "Optimize IPC: main <-> renderer communication can bottleneck at scale",
        "Work with product teams to find perf-friendly patterns for new features",
        "Build performance dashboards and regression detection in CI",
    ], bullet_color=GREEN)

    section(t2, "Developer Experience & Tooling (~20%)", [
        "Build and maintain the desktop dev environment (build system, hot reload, etc.)",
        "Create APIs and abstractions that product teams use to build Slack features",
        "Write documentation for the desktop platform's internal APIs",
        "Debug tools: make it easier for product engineers to diagnose desktop-specific issues",
        "The JD says 'developer productivity' - your output multiplies across all desktop devs",
    ], bullet_color=BLUE)

    section(t2, "Security Response (~15%)", [
        "Monitor Chromium security releases and CVEs (weekly cadence)",
        "Assess: does this CVE affect Slack? Is our sandbox configured to mitigate?",
        "Emergency patches: a critical Chromium RCE means dropping everything to ship a fix",
        "Work with Salesforce security team on enterprise compliance requirements",
        "Audit Electron security config: CSP headers, context isolation, node integration",
    ], bullet_color=RED)

    section(t2, "Architecture & Cross-Team (~10%)", [
        "Design reviews for features that touch the desktop platform layer",
        "RFCs and design docs for major changes (new IPC patterns, process model changes)",
        "Represent the desktop team in cross-functional planning",
        "Contribute upstream to Electron (and possibly Chromium) when needed",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 3: Why Go Deep Into Chromium?
    # =====================================================================
    t3f, t3 = make_tab(notebook, CARD)
    notebook.add(t3f, text="  Why Chromium?  ")

    callout(t3,
        "Most Electron developers never need to think about Chromium internals. "
        "Slack is not most Electron apps. Here's why they need engine-level expertise.",
        color=RED)

    section(t3, "1. Scale Breaks Abstractions", [
        "An app with 3 windows works fine with Electron defaults",
        "An app with 30+ renderer processes (multi-workspace, threads, DMs) does not",
        "Each renderer = its own V8 heap + Blink DOM + compositor = ~100-300MB each",
        "10 workspaces = potentially 3-5GB just from renderer processes",
        "You MUST understand Chromium's process model to architect around this",
        "Slack's ~2020 rewrite moved to a single-renderer architecture for this exact reason",
    ], bullet_color=RED)

    section(t3, "2. Debugging Requires Engine Knowledge", [
        "User reports: 'Slack freezes for 5 seconds when I switch workspaces'",
        "Is it V8 GC? Blink layout? Compositor stall? IPC bottleneck? GPU process?",
        "You can't debug this with console.log - you need chrome://tracing, heap dumps, perf profiles",
        "Crash dumps from production: reading Chromium stack traces requires knowing the codebase",
        "Understanding Chromium's task scheduling to know WHY things happen in certain orders",
    ], bullet_color=ACCENT)

    section(t3, "3. Security Is Non-Negotiable", [
        "Slack handles confidential enterprise communication (banks, governments, FAANG)",
        "Electron apps are high-value targets: compromise the app = access to all messages",
        "Chromium CVEs are public. Attackers know exactly what's vulnerable.",
        "Must understand the sandbox architecture to assess real risk vs. theoretical risk",
        "One RCE in an unpatched Chromium version = front-page news for Salesforce",
    ], bullet_color=RED)

    section(t3, "4. OS Integration Lives at the Chromium Layer", [
        "Notifications: Chromium's notification system interacts differently per OS",
        "Screen sharing: desktopCapturer uses Chromium's media capture pipeline",
        "Accessibility: Chromium has its own accessibility tree that maps to OS a11y APIs",
        "GPU compositing: different behavior on different GPU drivers/versions",
        "Protocol handlers, file associations, deep links - all touch Chromium/OS boundary",
    ], bullet_color=BLUE)

    section(t3, "5. Upstream Contributions & Custom Patches", [
        "When Chromium/Electron has a bug that affects Slack, you can't just file an issue and wait",
        "At Slack's scale, you need to diagnose, fix, and sometimes upstream the patch yourself",
        "Slack likely carries custom Electron patches for Slack-specific needs",
        "Understanding Chromium's codebase lets you contribute fixes instead of working around bugs",
        "The JD explicitly calls for 'large-scale open source project experience' for this reason",
    ], bullet_color=GREEN)

    # =====================================================================
    # Tab 4: The Slack Desktop Architecture (Educated Guess)
    # =====================================================================
    t4f, t4 = make_tab(notebook, CARD)
    notebook.add(t4f, text="  Slack's Architecture  ")

    callout(t4,
        "This is speculative based on public blog posts, talks, and the JD. "
        "Slack's desktop architecture has evolved significantly over the years.",
        color=YELLOW)

    section(t4, "The History (Why It Matters)", [
        "~2014-2019: Classic multi-renderer Electron app. Each workspace = separate BrowserWindow.",
        "Problem: memory exploded with multi-workspace. 4 workspaces = 4x everything.",
        "~2019-2020: Major rewrite to 'modern' architecture (Slack publicly blogged about this)",
        "Moved to fewer renderer processes with smarter workspace management",
        "Rebuilt on a React-based UI with a more efficient data layer",
        "This role maintains and evolves THAT architecture",
    ])

    section(t4, "Likely Current Architecture", [
        "Main process: app lifecycle, tray, menus, auto-update, IPC router, native APIs",
        "Shared renderer: likely one primary renderer hosting most/all workspace UIs",
        "Workspace isolation done at the JS/React level, not the process level",
        "WebSocket connections: one per workspace for real-time messaging",
        "Preload scripts: bridge between Electron APIs and the web app",
        "Possible use of BrowserView/WebContentsView for workspace separation within one window",
    ], bullet_color=GREEN)

    section(t4, "Key Technical Challenges You'd Own", [
        "Memory management: keeping total footprint reasonable with many workspaces loaded",
        "Startup optimization: Electron cold start + workspace hydration must feel instant",
        "Multi-workspace state: switching between workspaces without jank or data loss",
        "Offline/reconnection: desktop must handle network transitions gracefully",
        "Update delivery: shipping updates to millions without disrupting work",
        "Cross-platform parity: Windows, macOS, Linux all behave differently at OS level",
    ], bullet_color=BLUE)

    subsection(t4, "The hardest problems are probably:", [
        "Memory: enterprise users with 20+ workspaces complaining about 4GB+ RAM usage",
        "Upgrades: keeping up with Electron releases without regressing stability",
        "Platform quirks: a Windows GPU driver causing compositor crashes, macOS Sonnet changing notification behavior, Linux Wayland vs X11 differences",
        "Balancing product team velocity (they want new APIs) vs platform stability (you want fewer changes)",
    ])

    # =====================================================================
    # Tab 5: What Makes Someone Good at This
    # =====================================================================
    t5f, t5 = make_tab(notebook, CARD)
    notebook.add(t5f, text="  Ideal Candidate  ")

    callout(t5,
        "This is a rare role. The intersection of 'deep Chromium knowledge' and "
        "'can communicate across teams' and 'cares about developer experience' is small. "
        "They're not expecting you to know everything - they're looking for someone who "
        "can go deep and learn what they don't already know.",
        color=GREEN)

    section(t5, "The Technical Bar", [
        "Can navigate Chromium's massive codebase and not be intimidated",
        "Understands process architecture deeply enough to reason about resource usage",
        "Can read a crash dump or performance trace and form hypotheses",
        "Knows the V8 execution pipeline well enough to optimize for it",
        "Has opinions on Electron security configuration and can justify them",
    ])

    section(t5, "The Soft Skills Bar (Equally Important)", [
        "Can say 'no' to product teams diplomatically when a feature would hurt stability",
        "Can write an RFC that non-desktop engineers can understand and provide feedback on",
        "Can identify when two teams are solving the same problem differently and align them",
        "Can mentor other engineers on desktop-specific concerns without being condescending",
        "Can prioritize: 'this Chromium CVE is critical' vs 'this can wait for next release'",
    ], bullet_color=GREEN)

    section(t5, "What They're Probably NOT Looking For", [
        "Someone who only writes product features in React/TypeScript (too high-level)",
        "A pure C++ systems programmer with no web platform experience (too low-level)",
        "Someone who memorized Chromium trivia but can't communicate or lead projects",
        "A solo hacker who doesn't want to work across teams and enable other engineers",
    ], bullet_color=RED)

    section(t5, "How to Signal Fit in the Interview", [
        "Show you can zoom between abstraction levels: 'here's the JS API, and here's what Chromium does under the hood'",
        "Talk about a time you debugged something that required going deeper than the framework layer",
        "Demonstrate that you think about the developer experience of your platform's users",
        "Show curiosity about Slack's specific challenges (multi-workspace, enterprise, scale)",
        "Be honest about gaps but show you have the fundamentals to fill them quickly",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 6: Conversation Starters
    # =====================================================================
    t6f, t6 = make_tab(notebook, CARD)
    notebook.add(t6f, text="  Talk About  ")

    callout(t6,
        "Things you can bring up naturally in conversation to show you 'get it'. "
        "Don't force these - use them when they fit the flow.",
        color=ACCENT)

    section(t6, "Show You Understand Their Pain", [
        "\"Multi-workspace memory pressure is probably one of the hardest problems - I'd love to hear how the team approaches that.\"",
        "\"The Electron upgrade cadence must create real tension between staying current for security and not regressing stability.\"",
        "\"I imagine the ~2020 architecture rewrite changed the team's relationship with Chromium's process model significantly.\"",
        "\"Enterprise customers probably surface edge cases around proxies, certificates, and managed devices that consumer apps never see.\"",
    ], bullet_color=BLUE)

    section(t6, "Show You Think About the Ecosystem", [
        "\"Do you contribute patches upstream to Electron, or mostly work within the abstraction?\"",
        "\"How do you handle the gap between an Electron release and getting it shipped to all users?\"",
        "\"What's the team's philosophy on native modules vs pure JS solutions?\"",
        "\"How do you balance cross-platform consistency vs leveraging OS-specific capabilities?\"",
    ], bullet_color=GREEN)

    section(t6, "Show You Care About Developer Experience", [
        "\"What does the inner development loop look like for someone building a Slack feature on desktop?\"",
        "\"How do product engineers interact with the desktop platform team day-to-day?\"",
        "\"What's the biggest friction point for engineers building on the desktop client today?\"",
    ], bullet_color=PURPLE)

    section(t6, "Show Technical Depth (When Asked)", [
        "\"For memory optimization, I'd look at V8 heap snapshots per renderer, but also Chromium's task memory via about:tracing to see if the issue is JS-side or native-side.\"",
        "\"Context isolation is the most important Electron security boundary - it prevents a compromised renderer from accessing Node APIs through prototype chain pollution.\"",
        "\"For startup perf, I'd separate the measurement into Electron bootstrap, main process init, renderer creation, and first meaningful paint, since each phase has different optimization strategies.\"",
    ], bullet_color=ACCENT)

    footer = tk.Frame(root, bg=BG, height=28)
    footer.pack(fill="x")
    footer.pack_propagate(False)
    tk.Label(footer, text="Always on top  |  You've got this.",
             font=("Segoe UI", 9, "italic"), fg=MUTED, bg=BG).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    build_gui()

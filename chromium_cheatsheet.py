#!/usr/bin/env python3
"""Chromium deep-dive cheat sheet for Slack Desktop Engineer interview."""

import os
import tkinter as tk
from tkinter import ttk


def build_gui():
    root = tk.Tk(className="slack-chromium")
    root.title("Chromium Cheat Sheet - Slack Desktop Engineer")
    root.geometry("820x720")
    root.configure(bg="#0d1117")
    root.attributes("-topmost", True)
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", "chromium.png")
    if os.path.exists(icon_path):
        root.iconphoto(True, tk.PhotoImage(file=icon_path))

    style = ttk.Style()
    style.theme_use("clam")

    # Colors
    BG = "#0d1117"
    CARD = "#161b22"
    ACCENT = "#58a6ff"
    RED = "#f85149"
    TEXT = "#e6edf3"
    MUTED = "#8b949e"
    BORDER = "#30363d"
    GREEN = "#3fb950"
    ORANGE = "#d29922"
    PURPLE = "#bc8cff"

    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=BORDER, foreground=TEXT,
                    padding=[12, 5], font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab",
              background=[("selected", ACCENT)],
              foreground=[("selected", "#ffffff")])

    # Header
    header = tk.Frame(root, bg="#1f6feb", height=56)
    header.pack(fill="x")
    header.pack_propagate(False)
    tk.Label(header, text="\u2699  Chromium Internals Cheat Sheet",
             font=("Segoe UI", 15, "bold"), fg="#fff", bg="#1f6feb").pack(side="left", padx=16)
    tk.Label(header, text="for Electron / Slack Desktop",
             font=("Segoe UI", 10), fg="#a5d6ff", bg="#1f6feb").pack(side="right", padx=16)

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

        def _on_linux_scroll(event):
            if event.num == 4:
                canvas.yview_scroll(-3, "units")
            elif event.num == 5:
                canvas.yview_scroll(3, "units")

        canvas.bind("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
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
                     wraplength=650, justify="left", anchor="nw")
            tl.pack(side="left", fill="x")
            def _tog(bl=bl, tl=tl, bc=bullet_color, v=var):
                if v.get():
                    tl.configure(fg=MUTED, font=("Segoe UI", 10, "overstrike"))
                    bl.configure(fg=MUTED)
                else:
                    tl.configure(fg=TEXT, font=("Segoe UI", 10))
                    bl.configure(fg=bc)
            var.trace_add("write", lambda *a, t=_tog: t())

    def subsection(parent, title, items, bullet_color=MUTED):
        tk.Label(parent, text=title, font=("Segoe UI", 10, "bold"),
                 fg=ORANGE, bg=CARD, anchor="w").pack(fill="x", padx=24, pady=(10, 2))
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
                     wraplength=620, justify="left", anchor="nw")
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
    # Tab 1: Multi-Process Architecture
    # =====================================================================
    t1f, t1 = make_tab(notebook, CARD)
    notebook.add(t1f, text="  Architecture  ")

    section(t1, "Multi-Process Model", [
        "Browser Process - the main/privileged process; one per Chromium instance",
        "Renderer Process - one per tab/site (site isolation); sandboxed, runs Blink + V8",
        "GPU Process - single process handling all GPU calls (compositing, WebGL, video decode)",
        "Utility Processes - network service, storage service, audio service, etc.",
        "Plugin Process (legacy) - mostly phased out with Flash deprecation",
    ])

    subsection(t1, "Why multi-process matters for Slack:", [
        "Crash isolation: one workspace renderer crash doesn't take down the app",
        "Security: sandboxed renderers can't access filesystem/OS directly",
        "Memory visibility: each process has its own heap (profiling per-workspace)",
        "In Electron: main process = browser process, each BrowserWindow = renderer",
    ])

    section(t1, "Process Communication (IPC)", [
        "Mojo - Chromium's modern IPC framework (replaced legacy IPC::Channel)",
        "Message pipes with typed interfaces defined in .mojom IDL files",
        "Browser <-> Renderer uses Mojo over platform channel (Unix domain sockets / named pipes)",
        "Electron exposes ipcMain / ipcRenderer built on Chromium IPC primitives",
    ], bullet_color=GREEN)

    section(t1, "Site Isolation", [
        "Each cross-origin site gets its own renderer process",
        "Defends against Spectre-class attacks (process boundary = memory boundary)",
        "OOPIF (Out-of-Process Iframes) - cross-origin iframes in separate processes",
        "Slack context: each workspace could be isolated depending on config",
    ], bullet_color=PURPLE)

    section(t1, "Threading Model", [
        "Browser process: UI thread (main), IO thread (IPC), plus thread pools",
        "Renderer process: main thread (Blink), compositor thread, worker threads",
        "Never block the main thread - use PostTask / SequencedTaskRunner",
        "TaskRunner abstraction decouples work from specific threads",
    ], bullet_color=ORANGE)

    # =====================================================================
    # Tab 2: Rendering Pipeline
    # =====================================================================
    t2f, t2 = make_tab(notebook, CARD)
    notebook.add(t2f, text="  Rendering  ")

    section(t2, "The Rendering Pipeline (Blink -> Viz)", [
        "1. Parse: HTML -> DOM tree, CSS -> CSSOM",
        "2. Style: Resolve computed styles for each DOM node",
        "3. Layout: Calculate geometry (position, size) -> LayoutTree",
        "4. Pre-Paint: Build property trees (transform, clip, effect, scroll)",
        "5. Paint: Generate display items (paint ops) from LayoutObjects",
        "6. Commit: Ship paint artifacts to compositor thread",
        "7. Tiling: Compositor breaks layers into tiles for rasterization",
        "8. Raster: Tiles rasterized on GPU (via Skia/Ganesh or Skia/Graphite)",
        "9. Draw: Compositor produces a CompositorFrame -> sent to Viz (GPU process)",
        "10. Display: Viz composites frames from all processes, presents to screen",
    ])

    section(t2, "Key Concepts", [
        "Compositing: offloading layers to GPU so transforms/opacity animate without re-paint",
        "will-change / translateZ(0): hints to promote elements to own compositing layer",
        "Layer explosion: too many compositing layers wastes GPU memory",
        "Compositor animations: CSS transforms & opacity run on compositor thread (off main thread)",
        "RAF (requestAnimationFrame): schedules work aligned with vsync for smooth 60fps",
    ], bullet_color=GREEN)

    subsection(t2, "Slack-relevant rendering concerns:", [
        "Long message lists -> virtualized rendering to avoid layout/paint cost",
        "Frequent DOM updates (new messages) -> batch and minimize forced reflows",
        "CSS containment (contain: layout paint) to limit restyle/relayout scope",
        "Multiple windows = multiple renderer compositors = more GPU memory",
    ])

    section(t2, "Blink Internals", [
        "Blink = Chromium's rendering engine (forked from WebKit in 2013)",
        "DOM lives in blink::Document; styling via StyleResolver",
        "Layout: LayoutNG is the modern layout engine (replaced legacy LayoutBlock tree)",
        "Paint: done via DisplayItemList; composited via cc::Layer tree",
        "Blink exposes Web APIs (DOM, Fetch, WebSocket, etc.) to JavaScript via V8 bindings",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 3: V8 Engine
    # =====================================================================
    t3f, t3 = make_tab(notebook, CARD)
    notebook.add(t3f, text="  V8 Engine  ")

    section(t3, "V8 Architecture", [
        "Ignition: bytecode interpreter (fast startup, lower memory)",
        "Sparkplug: baseline/non-optimizing JIT compiler (quick compile, moderate speed)",
        "Maglev: mid-tier optimizing compiler (between Sparkplug and TurboFan)",
        "TurboFan: top-tier optimizing JIT compiler (speculative optimizations, peak performance)",
        "Pipeline: Source -> Parse -> AST -> Ignition bytecode -> [Sparkplug] -> [Maglev] -> [TurboFan]",
    ])

    section(t3, "Memory Management & GC", [
        "Generational GC: Young generation (Scavenge/Minor GC) + Old generation (Mark-Sweep-Compact/Major GC)",
        "Young gen: objects allocated here first; frequent, fast GC (~1-2ms)",
        "Old gen: objects surviving 2+ young GC cycles get promoted here",
        "Orinoco: concurrent/parallel/incremental GC to minimize pause times",
        "Heap size: default max ~1.5GB (64-bit); configurable via --max-old-space-size",
    ], bullet_color=GREEN)

    subsection(t3, "Slack memory implications:", [
        "Each renderer (workspace) gets its own V8 heap",
        "Multiple workspaces = multiple heaps = memory multiplier",
        "Large message history / cached data can push into old gen -> longer GC pauses",
        "Detached DOM nodes: common leak pattern when removing UI but retaining JS refs",
    ])

    section(t3, "Isolates & Contexts", [
        "Isolate: an independent V8 instance with its own heap (one per thread)",
        "Context: a sandboxed execution environment within an isolate (global scope)",
        "Each renderer main thread has one Isolate, one Context per JS global",
        "Web Workers get their own Isolate on a separate thread",
        "Electron main process runs a Node.js Isolate (separate from renderers)",
    ], bullet_color=ORANGE)

    section(t3, "Profiling & Debugging V8", [
        "--prof: generates a v8.log file; process with v8-profiler or tick-processor",
        "--trace-gc: logs GC events to stdout (type, duration, heap size)",
        "--trace-opt / --trace-deopt: track optimization & bailouts",
        "Chrome DevTools: CPU profiler, Allocation timeline, Heap snapshots",
        "d8 (V8 shell): useful for isolated JS performance testing",
        "node --inspect: attach DevTools to Node.js process (Electron main process)",
    ], bullet_color=PURPLE)

    section(t3, "Optimization Tips", [
        "Monomorphic call sites: functions called with consistent types optimize well",
        "Hidden classes: objects with same property order share shape -> fast property access",
        "Avoid delete operator: mutates hidden class, causes deopt",
        "Avoid megamorphic sites (many different shapes at same call site)",
        "Use TypedArrays for binary data instead of regular arrays",
    ], bullet_color=RED)

    # =====================================================================
    # Tab 4: Networking & Security
    # =====================================================================
    t4f, t4 = make_tab(notebook, CARD)
    notebook.add(t4f, text="  Net & Security  ")

    section(t4, "Network Stack", [
        "Lives in the Network Service (separate utility process)",
        "URLLoaderFactory: primary interface for making requests from renderers",
        "CORS enforcement happens in the network service (not renderer - security)",
        "HTTP cache: split by top-level site (cache partitioning, privacy)",
        "DNS prefetching, TCP preconnect, HTTP/2 + HTTP/3 (QUIC) support",
        "WebSocket and WebTransport for persistent connections (Slack real-time)",
    ])

    subsection(t4, "Slack networking context:", [
        "Slack uses WebSocket for real-time messaging (RTM or Socket Mode)",
        "Reconnection handling is critical for desktop reliability",
        "Proxy support: enterprise environments often route through corporate proxies",
        "Certificate pinning / custom CA trust for enterprise deployments",
    ])

    section(t4, "Chromium Sandbox", [
        "Goal: even if renderer is compromised, attacker can't escape to OS",
        "Linux: Seccomp-BPF (syscall filtering) + namespaces (PID, network, mount)",
        "Windows: restricted token + job object + alternate desktop",
        "macOS: Seatbelt (sandbox profiles) + restricted entitlements",
        "Renderer can only talk to browser process via Mojo IPC",
    ], bullet_color=RED)

    section(t4, "Electron Security Model", [
        "contextIsolation: true (default since Electron 12) - separate JS worlds",
        "nodeIntegration: false (default) - renderers can't require('fs') etc.",
        "contextBridge.exposeInMainWorld() - safe API surface from preload to renderer",
        "sandbox: true - enables Chromium sandbox for renderer processes",
        "webSecurity: true - enforces same-origin policy (never disable in production)",
        "Content-Security-Policy: restrict eval, inline scripts, resource origins",
    ], bullet_color=GREEN)

    subsection(t4, "Common Electron security mistakes:", [
        "Enabling nodeIntegration in renderer (gives full OS access to web content)",
        "Disabling contextIsolation (prototype pollution from renderer to preload)",
        "Using shell.openExternal() with unvalidated URLs (command injection)",
        "Loading remote content without CSP (XSS -> RCE)",
        "Not updating Electron/Chromium (missing critical CVE patches)",
    ])

    section(t4, "Chromium Security Features", [
        "V8 sandbox: isolates V8 heap corruption from rest of process memory",
        "Control Flow Integrity (CFI): prevents ROP/JOP attacks",
        "MiraclePtr / BackupRefPtr: use-after-free protection",
        "PartitionAlloc: memory allocator with hardened partitions",
        "Origin Trials: safe way to gate experimental features",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 5: Electron Bridge
    # =====================================================================
    t5f, t5 = make_tab(notebook, CARD)
    notebook.add(t5f, text="  Electron  ")

    section(t5, "How Electron Builds on Chromium", [
        "Electron embeds Chromium's content module (libcontent) + Node.js runtime",
        "Main process: Chromium browser process + Node.js event loop (merged via libuv)",
        "Renderer process: Chromium renderer + optional Node.js integration",
        "Electron patches Chromium to add Node.js integration + custom APIs",
        "Follows Chromium release schedule (new Electron major ~ every 8 weeks)",
    ])

    section(t5, "Electron Process Model (for Slack)", [
        "Main process: app lifecycle, window management, system tray, menus, native APIs",
        "Renderer processes: each BrowserWindow runs web content (React/etc)",
        "Preload scripts: run in renderer but with access to Node.js APIs (if configured)",
        "Utility processes: Electron 22+ added utilityProcess for forking Node.js workers",
        "SharedWorker / ServiceWorker: available depending on Electron config",
    ], bullet_color=GREEN)

    section(t5, "Key Electron APIs (relevant to Slack)", [
        "BrowserWindow: create/manage windows; webPreferences control security",
        "BrowserView / WebContentsView: embed multiple web views in one window",
        "ipcMain / ipcRenderer: primary async communication channel",
        "app: lifecycle events (ready, before-quit, activate, certificate-error)",
        "session: control cookies, cache, proxy, protocol handlers, permissions",
        "autoUpdater: Squirrel-based auto-update (or electron-updater)",
        "crashReporter: Breakpad/Crashpad crash dumps -> upload to server",
        "nativeTheme: dark/light mode detection and switching",
        "Notification: OS-native notifications (vs web Notification API)",
        "desktopCapturer: screen/window capture for screen sharing",
        "powerMonitor: detect suspend/resume (reconnect WebSocket after wake)",
    ], bullet_color=ORANGE)

    section(t5, "Performance Patterns for Electron", [
        "Lazy window creation: don't create all BrowserWindows at startup",
        "Offload heavy work to utility processes (not renderer or main)",
        "Minimize IPC payload size: serialize efficiently, avoid chatty protocols",
        "Use v8 snapshots / bytecode caching to speed up JS startup",
        "Measure with app.getAppMetrics() to track per-process memory/CPU",
        "Electron Fuses: compile-time toggles for security/performance",
    ], bullet_color=PURPLE)

    section(t5, "Debugging Electron Apps", [
        "Main process: --inspect / --inspect-brk -> chrome://inspect",
        "Renderer: built-in DevTools (webContents.openDevTools())",
        "Environment: ELECTRON_ENABLE_LOGGING=1 for Chromium logs to console",
        "Crash dumps: crashReporter module -> Breakpad minidumps",
        "Process hangs: chrome://process-internals/, task manager (Shift+Esc)",
        "Memory: DevTools heap snapshot + process.memoryUsage() on both sides",
    ], bullet_color=RED)

    # =====================================================================
    # Tab 6: Performance & DevTools
    # =====================================================================
    t6f, t6 = make_tab(notebook, CARD)
    notebook.add(t6f, text="  Perf & Tools  ")

    section(t6, "Chrome DevTools Performance Panel", [
        "Record a trace: captures main thread activity, rendering, painting, GC",
        "Flame chart: visualize call stacks over time, find long tasks (>50ms)",
        "Summary: see breakdown of Scripting, Rendering, Painting, Idle time",
        "Bottom-Up / Call Tree / Event Log views for different analysis angles",
        "Look for: Layout thrashing, forced reflows, long GC pauses",
    ])

    section(t6, "Memory Profiling", [
        "Heap Snapshot: point-in-time graph of all JS objects on heap",
        "Allocation Timeline: track where allocations happen over time",
        "Allocation Sampling: lower-overhead sampling of allocation sites",
        "Comparison view: diff two snapshots to find growing objects (leak detection)",
        "Retainers view: walk GC root -> object to find why something isn't collected",
    ], bullet_color=GREEN)

    subsection(t6, "Common memory leak patterns in Electron:", [
        "Detached DOM trees: removed from document but referenced by JS closures",
        "Event listeners not cleaned up (especially on IPC or global objects)",
        "Closures capturing large scopes unintentionally",
        "Growing Maps/Sets used as caches without eviction",
        "Unreleased BrowserWindow / webContents references in main process",
    ])

    section(t6, "Chromium Tracing (about:tracing)", [
        "chrome://tracing or Perfetto UI for detailed trace analysis",
        "Categories: blink, cc, gpu, v8, ipc, net, etc.",
        "contentTracing API in Electron for programmatic trace capture",
        "--trace-startup captures from process launch (cold start profiling)",
        "Look for: long tasks, main thread jank, IPC latency, compositing delays",
    ], bullet_color=ORANGE)

    section(t6, "Key Performance Metrics", [
        "FCP (First Contentful Paint): how fast content appears",
        "LCP (Largest Contentful Paint): when main content is visible",
        "INP (Interaction to Next Paint): responsiveness to user input",
        "TTI (Time to Interactive): when app is fully usable",
        "For Slack: time-to-first-message, workspace switch latency, memory/process",
    ], bullet_color=PURPLE)

    section(t6, "Useful Chrome Flags & Env Vars", [
        "--enable-logging --v=1: verbose Chromium logging",
        "--js-flags='--trace-gc': V8 GC tracing",
        "--disable-gpu: debug GPU-related issues",
        "--remote-debugging-port=9222: headless/remote debugging",
        "ELECTRON_ENABLE_LOGGING=1: pipe Chromium logs to terminal",
        "ELECTRON_NO_ASAR=1: debug ASAR packaging issues",
    ], bullet_color=RED)

    # Footer
    footer = tk.Frame(root, bg=BG, height=28)
    footer.pack(fill="x")
    footer.pack_propagate(False)
    tk.Label(footer, text="Always on top  |  Chromium Internals Reference",
             font=("Segoe UI", 9, "italic"), fg=MUTED, bg=BG).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    build_gui()

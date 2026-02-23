#!/usr/bin/env python3
"""Web Standards & Specs cheat sheet for Slack Desktop Engineer interview."""

import os
import tkinter as tk
from tkinter import ttk


def build_gui():
    root = tk.Tk(className="slack-webspecs")
    root.title("Web Standards & Specs - Slack Desktop Engineer")
    root.geometry("840x720")
    root.configure(bg="#0d1117")
    root.attributes("-topmost", True)
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", "webspec.png")
    if os.path.exists(icon_path):
        root.iconphoto(True, tk.PhotoImage(file=icon_path))

    style = ttk.Style()
    style.theme_use("clam")

    BG = "#0d1117"
    CARD = "#161b22"
    TEXT = "#e6edf3"
    MUTED = "#8b949e"
    BORDER = "#30363d"
    ACCENT = "#79c0ff"
    GREEN = "#3fb950"
    ORANGE = "#d29922"
    PURPLE = "#bc8cff"
    RED = "#f85149"
    YELLOW = "#e3b341"
    BLUE = "#58a6ff"
    PINK = "#f778ba"

    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=BORDER, foreground=TEXT,
                    padding=[12, 5], font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab",
              background=[("selected", ACCENT)],
              foreground=[("selected", "#0d1117")])

    header = tk.Frame(root, bg="#1a5276", height=56)
    header.pack(fill="x")
    header.pack_propagate(False)
    tk.Label(header, text="Web Standards & Specs Cheat Sheet",
             font=("Segoe UI", 15, "bold"), fg="#fff", bg="#1a5276").pack(side="left", padx=16)
    tk.Label(header, text="What You'll Actually Use at Slack",
             font=("Segoe UI", 10), fg="#a9d4f5", bg="#1a5276").pack(side="right", padx=16)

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
                 fg=color, bg="#1c1c2e", wraplength=720,
                 justify="left", anchor="nw").pack(fill="x")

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
    # Tab 1: Real-Time Communication
    # =====================================================================
    t1f, t1 = make_tab(notebook, CARD)
    notebook.add(t1f, text="  Real-Time  ")

    callout(t1,
        "Slack is fundamentally a real-time messaging app. These specs are the backbone "
        "of how messages flow from server to your screen. This is bread and butter for the desktop team.",
        color=ACCENT)

    section(t1, "WebSocket Protocol (RFC 6455)", [
        "Full-duplex communication over a single TCP connection",
        "Starts as HTTP upgrade request, then switches to binary framing protocol",
        "Frames: opcode (text/binary/close/ping/pong) + payload length + masking + data",
        "Slack uses WebSocket for real-time messaging (RTM API / Socket Mode)",
        "Close codes: 1000 (normal), 1001 (going away), 1006 (abnormal - no close frame)",
        "Ping/pong frames for keepalive - detect dead connections before TCP timeout",
    ])

    subsection(t1, "Desktop-specific WebSocket concerns:", [
        "Reconnection after laptop sleep/wake (connection silently dies)",
        "Handling multiple WebSocket connections (one per workspace)",
        "Backpressure: what happens when messages arrive faster than the UI can render?",
        "Proxy/firewall traversal in enterprise environments (some block WebSocket upgrades)",
        "Electron's session API can intercept/modify WebSocket connections at the network layer",
    ])

    section(t1, "Server-Sent Events (SSE) - EventSource API", [
        "One-directional: server pushes events to client over HTTP",
        "Simpler than WebSocket: plain text, auto-reconnect built into the spec",
        "Content-Type: text/event-stream; fields: data, event, id, retry",
        "Last-Event-ID header on reconnect for resuming missed events",
        "Slack could use SSE as a fallback where WebSocket is blocked by firewalls",
    ], bullet_color=GREEN)

    section(t1, "WebRTC (Slack Huddles / Calls)", [
        "Peer-to-peer audio/video/data channels with NAT traversal",
        "ICE framework: STUN (discover public IP) + TURN (relay when P2P fails)",
        "SDP (Session Description Protocol): negotiate codecs, transport, media types",
        "getUserMedia() / getDisplayMedia(): camera, mic, screen capture",
        "RTCPeerConnection: the core API managing the peer connection lifecycle",
        "Slack Huddles uses WebRTC - the desktop team handles desktopCapturer for screen sharing",
    ], bullet_color=PURPLE)

    subsection(t1, "Desktop screen sharing specifics:", [
        "desktopCapturer.getSources() returns available screens/windows",
        "Chromium's media capture pipeline converts screen frames to MediaStream",
        "Performance: screen capture at 30fps + encoding + sending is CPU/GPU intensive",
        "Permission models differ by OS (macOS requires Screen Recording permission)",
    ])

    # =====================================================================
    # Tab 2: Storage & Caching
    # =====================================================================
    t2f, t2 = make_tab(notebook, CARD)
    notebook.add(t2f, text="  Storage  ")

    callout(t2,
        "A messaging app on desktop needs to store a LOT of data locally: messages, user "
        "profiles, channel lists, preferences, search indexes, file metadata. These APIs "
        "are how that data lives on disk.",
        color=GREEN)

    section(t2, "IndexedDB (Primary Local Storage)", [
        "Asynchronous, transactional, NoSQL object store in the browser/Electron",
        "Stores structured data with indexes for fast querying",
        "Object stores (like tables), indexes (like SQL indexes), key ranges for cursors",
        "Transactions: readonly or readwrite; auto-commit when all requests complete",
        "Slack almost certainly uses IndexedDB for local message cache, user data, channel state",
        "Storage quota: Chromium gives each origin a generous quota (% of disk space)",
    ])

    subsection(t2, "IndexedDB pain points Slack hits:", [
        "Performance degrades with large databases (millions of messages over months)",
        "No full-text search built in (need a separate search index or iterate with cursors)",
        "Schema migrations are manual (versionchange event, create/delete object stores)",
        "Blocking transactions: a long readwrite blocks other readwrites on same store",
        "Chromium's IndexedDB is backed by LevelDB on disk - I/O bound on slow disks",
    ])

    section(t2, "Cache API (Service Worker Caching)", [
        "Programmatic cache for Request/Response pairs",
        "caches.open(name) -> cache.put(request, response) / cache.match(request)",
        "Used alongside Service Workers for offline-capable apps",
        "Slack may use this for caching static assets (JS bundles, images, emoji sprites)",
        "Survives page reload; explicitly managed (no automatic eviction like HTTP cache)",
    ], bullet_color=BLUE)

    section(t2, "Web Storage (localStorage / sessionStorage)", [
        "Synchronous key-value store, ~5-10MB limit per origin",
        "localStorage persists across sessions; sessionStorage cleared on tab close",
        "BLOCKS the main thread on read/write - avoid for anything large or frequent",
        "Slack likely uses for: user preferences, feature flags, small config data",
        "In Electron: accessible from renderer process, scoped to BrowserWindow's origin",
    ], bullet_color=ORANGE)

    section(t2, "Storage APIs & Quotas", [
        "Storage Manager API: navigator.storage.estimate() -> usage + quota",
        "navigator.storage.persist() - request persistent storage (no automatic eviction)",
        "Chromium storage buckets: each origin gets a quota bucket",
        "StorageManager.getDirectory() - Origin Private File System (OPFS)",
        "OPFS: high-performance file access in the browser (SQLite over OPFS is a pattern)",
    ], bullet_color=PURPLE)

    section(t2, "File System Access API", [
        "showOpenFilePicker() / showSaveFilePicker() / showDirectoryPicker()",
        "Gives web apps read/write access to user-selected files/directories",
        "In Electron: Slack may use native dialog APIs instead, but the web spec exists",
        "Useful for: file uploads, downloading exports, accessing shared drives",
    ], bullet_color=MUTED)

    # =====================================================================
    # Tab 3: Performance APIs
    # =====================================================================
    t3f, t3 = make_tab(notebook, CARD)
    notebook.add(t3f, text="  Performance  ")

    callout(t3,
        "These are the web-standard APIs you'd use daily to measure, monitor, and "
        "optimize Slack's desktop performance. This is where 'web specs' and "
        "'desktop performance engineering' meet.",
        color=RED)

    section(t3, "Performance Timeline API", [
        "performance.mark(name) - place a named timestamp in the timeline",
        "performance.measure(name, startMark, endMark) - measure duration between marks",
        "PerformanceObserver: observe entries by type (measure, resource, longtask, paint, etc.)",
        "Entries: navigation, resource, paint, longtask, element, largest-contentful-paint",
        "Slack would instrument: time-to-first-message, workspace-switch-duration, search-latency",
    ])

    section(t3, "Long Tasks API", [
        "PerformanceObserver for 'longtask' entries - any task blocking main thread >50ms",
        "Reports: startTime, duration, attribution (which frame/context caused it)",
        "Critical for Slack: a long task while typing = visible input lag",
        "Monitor in production: aggregate long task frequency/duration to detect regressions",
    ], bullet_color=RED)

    section(t3, "requestAnimationFrame / requestIdleCallback", [
        "rAF: schedule work synchronized to display refresh rate (~16.6ms at 60Hz)",
        "Use rAF for visual updates: DOM mutations, animations, scroll-synced work",
        "rIC (requestIdleCallback): schedule low-priority work during idle periods",
        "Use rIC for: analytics, prefetching, non-urgent IndexedDB writes",
        "Deadline object tells you how much time remains in the idle period",
        "Slack pattern: render new messages in rAF, log analytics in rIC",
    ], bullet_color=GREEN)

    section(t3, "Resource Timing & Navigation Timing", [
        "PerformanceResourceTiming: detailed timing for every fetched resource",
        "DNS, TCP connect, TLS handshake, request, response, transfer size, etc.",
        "PerformanceNavigationTiming: page load lifecycle with timestamps",
        "domContentLoaded, loadEvent, domInteractive, etc.",
        "Useful for measuring: how long do Slack's JS bundles take to load?",
    ], bullet_color=BLUE)

    section(t3, "Web Vitals (Standardized Metrics)", [
        "LCP (Largest Contentful Paint): when the main content finishes rendering",
        "INP (Interaction to Next Paint): worst-case responsiveness to user input",
        "CLS (Cumulative Layout Shift): visual stability (elements jumping around)",
        "FCP (First Contentful Paint): time to first non-blank pixel",
        "TTFB (Time to First Byte): server response time",
        "For desktop Slack: INP is probably the most watched metric (typing lag = awful UX)",
    ], bullet_color=PURPLE)

    section(t3, "Scheduling APIs", [
        "scheduler.postTask(callback, { priority }) - prioritized main-thread scheduling",
        "Priorities: user-blocking > user-visible > background",
        "scheduler.yield() - yield back to the browser to avoid long tasks",
        "These are newer APIs but exactly what a perf-focused desktop team would adopt",
        "Pattern: break expensive work into chunks, yield between them",
    ], bullet_color=ORANGE)

    # =====================================================================
    # Tab 4: Workers & Concurrency
    # =====================================================================
    t4f, t4 = make_tab(notebook, CARD)
    notebook.add(t4f, text="  Workers  ")

    callout(t4,
        "The main thread is sacred in a messaging app. Any heavy computation MUST be "
        "offloaded. These are the web-standard ways to do parallel/background work.",
        color=PURPLE)

    section(t4, "Web Workers", [
        "Run JS in a background thread with its own global scope (no DOM access)",
        "new Worker('worker.js') / new Worker(new URL('./worker.js', import.meta.url))",
        "Communication via postMessage() / onmessage - structured clone algorithm",
        "Transferable objects: ArrayBuffer, MessagePort, OffscreenCanvas (zero-copy transfer)",
        "Slack uses: search indexing, message parsing/formatting, encryption, data sync",
    ])

    subsection(t4, "Structured Clone Algorithm (how postMessage works):", [
        "Deep copies most JS types: objects, arrays, Maps, Sets, Dates, RegExp, Blobs, etc.",
        "CANNOT clone: functions, DOM nodes, Error objects (in some cases), Symbols",
        "Transferables bypass cloning: ownership moves to receiver (original becomes unusable)",
        "For large data (message history sync), prefer transferring ArrayBuffers over cloning objects",
    ])

    section(t4, "SharedWorker", [
        "Single worker instance shared across multiple windows/tabs (same origin)",
        "Connected to via MessagePort (worker.port.postMessage / onmessage)",
        "Slack potential use: share a single WebSocket connection across multiple windows",
        "Or: share a single IndexedDB write queue to avoid transaction conflicts",
        "Survives individual window closes - only terminates when all ports disconnect",
    ], bullet_color=GREEN)

    section(t4, "Service Workers", [
        "Persistent background worker that intercepts network requests (programmable proxy)",
        "Lifecycle: install -> activate -> idle (can be terminated and restarted by browser)",
        "fetch event: intercept and cache/modify/redirect any network request",
        "push event: receive push notifications from server even when app is closed",
        "Sync event: defer work until next time the app has network connectivity",
        "Electron support: available but tricky - Electron's protocol handlers can conflict",
    ], bullet_color=ORANGE)

    section(t4, "SharedArrayBuffer & Atomics", [
        "SharedArrayBuffer: true shared memory between main thread and workers",
        "Atomics: atomic operations (load, store, add, compareExchange, wait, notify)",
        "Enables lock-free concurrent data structures between threads",
        "Requires cross-origin isolation: COOP + COEP headers (Spectre mitigation)",
        "High-perf use case: real-time audio processing, large dataset operations",
        "Slack context: probably not used directly, but understanding Spectre mitigations matters",
    ], bullet_color=RED)

    section(t4, "Electron's utilityProcess (Beyond Web Specs)", [
        "Electron 22+: fork Node.js child processes with IPC to main process",
        "Runs in a separate OS process (not just a thread like Web Workers)",
        "Can use native modules, filesystem, network - full Node.js capabilities",
        "Useful for: heavy crypto, file system indexing, native integration work",
        "Complements Web Workers (which are limited to web APIs)",
    ], bullet_color=PINK)

    # =====================================================================
    # Tab 5: Security Specs
    # =====================================================================
    t5f, t5 = make_tab(notebook, CARD)
    notebook.add(t5f, text="  Security  ")

    callout(t5,
        "Slack handles corporate secrets. These security specs aren't academic - they're "
        "the actual mechanisms protecting enterprise data in the desktop client.",
        color=RED)

    section(t5, "Content Security Policy (CSP)", [
        "HTTP header (or meta tag) that restricts what resources a page can load/execute",
        "default-src: fallback for all resource types",
        "script-src: which scripts can execute (critical for preventing XSS -> RCE in Electron)",
        "connect-src: which URLs can be fetched (XHR, WebSocket, fetch, EventSource)",
        "style-src, img-src, font-src, media-src, frame-src: per-resource-type controls",
        "'nonce-{random}' or 'sha256-{hash}': allow specific inline scripts without 'unsafe-inline'",
        "'strict-dynamic': trust scripts loaded by already-trusted scripts (propagating trust)",
    ])

    subsection(t5, "CSP in Electron specifically:", [
        "CSP prevents XSS in renderer from escalating to arbitrary code execution",
        "Without CSP, injected <script> in renderer = full app compromise (if nodeIntegration on)",
        "Even with nodeIntegration off, XSS can steal tokens, exfiltrate messages",
        "Slack's CSP is probably very strict: no eval, no inline, explicit source allowlist",
    ])

    section(t5, "Cross-Origin Policies (CORS / COOP / COEP / CORP)", [
        "CORS: controls which origins can read responses (Access-Control-Allow-Origin)",
        "Preflight: OPTIONS request for non-simple cross-origin requests",
        "COOP (Cross-Origin-Opener-Policy): isolate window's browsing context group",
        "COEP (Cross-Origin-Embedder-Policy): require all subresources to opt in to being loaded",
        "CORP (Cross-Origin-Resource-Policy): protect resources from being loaded cross-origin",
        "COOP + COEP together enable cross-origin isolation (required for SharedArrayBuffer)",
    ], bullet_color=ORANGE)

    section(t5, "Subresource Integrity (SRI)", [
        "<script src='...' integrity='sha384-...'> - verify fetched resource hasn't been tampered",
        "Browser checks hash of downloaded file against the integrity attribute",
        "Protects against CDN compromise or MITM (if somehow TLS is broken)",
        "Less relevant in Electron (loading from local asar), but matters for any remote resources",
    ], bullet_color=BLUE)

    section(t5, "Permissions API & Policy", [
        "navigator.permissions.query({ name: 'notifications' }) - check permission state",
        "States: granted, denied, prompt",
        "Permissions Policy (formerly Feature-Policy): HTTP header to restrict browser features",
        "Can disable: camera, microphone, geolocation, autoplay, etc. per-origin",
        "Electron: session.setPermissionRequestHandler() overrides web permission prompts",
        "Slack controls: notification permissions, media device access, clipboard access",
    ], bullet_color=GREEN)

    section(t5, "Credential Management & Web Authentication", [
        "Credential Management API: programmatic access to stored credentials",
        "Web Authentication (WebAuthn): FIDO2 hardware key / biometric authentication",
        "navigator.credentials.create() / get() - register/authenticate with security key",
        "Slack supports SSO, SAML, and could leverage WebAuthn for enterprise 2FA",
        "In Electron: WebAuthn works but platform authenticator support varies by OS",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 6: DOM, Rendering & UI Specs
    # =====================================================================
    t6f, t6 = make_tab(notebook, CARD)
    notebook.add(t6f, text="  DOM & UI  ")

    callout(t6,
        "The web platform APIs that directly impact how Slack renders its UI. "
        "A desktop platform engineer needs to know which APIs are fast, which cause "
        "layout thrashing, and which unlock better UX.",
        color=ACCENT)

    section(t6, "Intersection Observer", [
        "Observe when elements enter/leave the viewport (or a container)",
        "Replaces scroll event listeners for visibility detection (much more efficient)",
        "Use: lazy loading images, infinite scroll, 'unread' message markers",
        "Slack: detect which messages are visible to mark them as read",
        "Thresholds: [0, 0.5, 1.0] to trigger at different visibility percentages",
    ])

    section(t6, "Resize Observer", [
        "Observe element size changes (more reliable than window.resize)",
        "Callback receives: contentRect, borderBoxSize, contentBoxSize",
        "Slack: responsive layout adjustments, sidebar resize, message area reflow",
        "Avoid triggering layout inside the callback (causes infinite loops)",
    ], bullet_color=GREEN)

    section(t6, "Mutation Observer", [
        "Observe DOM tree changes: childList, attributes, characterData, subtree",
        "Replaces deprecated Mutation Events (which were synchronous and slow)",
        "Batched: callback fires after all mutations in a microtask, with a list of MutationRecords",
        "Slack: monitor DOM for dynamic content injection, accessibility tree updates",
    ], bullet_color=BLUE)

    section(t6, "CSS Containment & content-visibility", [
        "contain: layout paint size style - tell the browser what WON'T affect outside elements",
        "Limits the scope of layout/paint recalculations (huge for long message lists)",
        "content-visibility: auto - skip rendering off-screen elements entirely",
        "Combined with contain-intrinsic-size: auto [size] for scroll stability",
        "Slack: a channel with 10,000 messages benefits enormously from content-visibility",
    ], bullet_color=ORANGE)

    section(t6, "Notifications API", [
        "new Notification(title, { body, icon, tag, renotify, silent, ... })",
        "tag: replace existing notification with same tag (avoid spam)",
        "Actions: notification.actions for quick-reply buttons (limited support)",
        "Electron: supports both web Notification API and native Notification module",
        "Native notifications look better and integrate with OS notification center",
        "Slack: this is a critical UX feature - desktop notifications drive engagement",
    ], bullet_color=PURPLE)

    section(t6, "Clipboard API", [
        "navigator.clipboard.writeText() / readText() - async clipboard access",
        "navigator.clipboard.write() - rich content (HTML, images) via ClipboardItem",
        "Requires secure context + user gesture (or permission grant)",
        "Slack: copy message text, paste images/files, code block copy buttons",
        "Electron: clipboard module for more control (read/write RTF, HTML, images, bookmark)",
    ], bullet_color=RED)

    section(t6, "Drag and Drop API / File API", [
        "dragstart, dragover, drop events for interactive drag-and-drop",
        "dataTransfer.files: access dropped files as File objects",
        "File API: FileReader, Blob, File - read file contents in the browser",
        "ReadableStream on Blob for chunked reading of large files",
        "Slack: drag-and-drop file uploads, pasting images from clipboard",
    ], bullet_color=PINK)

    section(t6, "View Transitions API (Newer)", [
        "document.startViewTransition(() => { updateDOM() })",
        "Browser captures before/after snapshots and animates between them",
        "Smooth transitions for route changes, state switches, list reordering",
        "Slack: could animate workspace switches, thread open/close, search results",
        "Still evolving in the spec - but exactly the kind of thing desktop platform team evaluates",
    ], bullet_color=MUTED)

    footer = tk.Frame(root, bg=BG, height=28)
    footer.pack(fill="x")
    footer.pack_propagate(False)
    tk.Label(footer, text="Always on top  |  Web Standards for Desktop Engineers",
             font=("Segoe UI", 9, "italic"), fg=MUTED, bg=BG).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    build_gui()

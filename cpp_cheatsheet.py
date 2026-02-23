#!/usr/bin/env python3
"""C++ cheat sheet tailored to Chromium/Electron/V8 desktop development."""

import os
import tkinter as tk
from tkinter import ttk


def build_gui():
    root = tk.Tk(className="slack-cpp")
    root.title("C++ Cheat Sheet - Chromium / V8 / Electron")
    root.geometry("840x720")
    root.configure(bg="#0d1117")
    root.attributes("-topmost", True)
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", "cpp.png")
    if os.path.exists(icon_path):
        root.iconphoto(True, tk.PhotoImage(file=icon_path))

    style = ttk.Style()
    style.theme_use("clam")

    BG = "#0d1117"
    CARD = "#161b22"
    ACCENT = "#ff7b72"
    TEXT = "#e6edf3"
    MUTED = "#8b949e"
    BORDER = "#30363d"
    GREEN = "#3fb950"
    ORANGE = "#d29922"
    PURPLE = "#bc8cff"
    BLUE = "#58a6ff"
    CYAN = "#39d353"

    style.configure("TNotebook", background=BG, borderwidth=0)
    style.configure("TNotebook.Tab", background=BORDER, foreground=TEXT,
                    padding=[12, 5], font=("Segoe UI", 10, "bold"))
    style.map("TNotebook.Tab",
              background=[("selected", ACCENT)],
              foreground=[("selected", "#ffffff")])

    header = tk.Frame(root, bg="#b62324", height=56)
    header.pack(fill="x")
    header.pack_propagate(False)
    tk.Label(header, text="C++ Cheat Sheet",
             font=("Segoe UI", 15, "bold"), fg="#fff", bg="#b62324").pack(side="left", padx=16)
    tk.Label(header, text="Chromium / V8 / Electron / Node Native",
             font=("Segoe UI", 10), fg="#ffbdbd", bg="#b62324").pack(side="right", padx=16)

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
                     wraplength=670, justify="left", anchor="nw")
            tl.pack(side="left", fill="x")
            def _tog(bl=bl, tl=tl, bc=bullet_color, v=var):
                if v.get():
                    tl.configure(fg=MUTED, font=("Segoe UI", 10, "overstrike"))
                    bl.configure(fg=MUTED)
                else:
                    tl.configure(fg=TEXT, font=("Segoe UI", 10))
                    bl.configure(fg=bc)
            var.trace_add("write", lambda *a, t=_tog: t())

    def code_block(parent, code, label=None):
        if label:
            tk.Label(parent, text=label, font=("Segoe UI", 9, "bold"),
                     fg=ORANGE, bg=CARD, anchor="w").pack(fill="x", padx=24, pady=(8, 2))
        frame = tk.Frame(parent, bg="#0d1117", padx=10, pady=6)
        frame.pack(fill="x", padx=28, pady=(2, 6))
        tk.Label(frame, text=code, font=("Cascadia Code", 9), fg=CYAN, bg="#0d1117",
                 justify="left", anchor="nw").pack(anchor="w")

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
                     wraplength=630, justify="left", anchor="nw")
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
    # Tab 1: Modern C++ Essentials
    # =====================================================================
    t1f, t1 = make_tab(notebook, CARD)
    notebook.add(t1f, text="  Modern C++  ")

    section(t1, "Smart Pointers (C++11/14)", [
        "std::unique_ptr<T> - sole ownership, zero overhead, move-only",
        "std::shared_ptr<T> - reference-counted shared ownership (atomic refcount)",
        "std::weak_ptr<T> - non-owning observer of shared_ptr (breaks cycles)",
        "std::make_unique<T>(...) / std::make_shared<T>(...) - prefer over raw new",
        "Rule: never use raw new/delete in application code; smart pointers everywhere",
    ])

    code_block(t1,
        "auto widget = std::make_unique<Widget>(args);\n"
        "auto shared = std::make_shared<Config>();\n"
        "std::weak_ptr<Config> observer = shared;",
        "Usage:")

    section(t1, "Move Semantics & Rvalue References", [
        "std::move(x) - casts to rvalue ref, enabling move instead of copy",
        "Move constructor: T(T&& other) noexcept - steals resources from other",
        "Move assignment: T& operator=(T&& other) noexcept",
        "After move, source is in valid-but-unspecified state",
        "Critical for passing unique_ptr, large containers efficiently",
    ], bullet_color=GREEN)

    code_block(t1,
        "void ProcessData(std::unique_ptr<Data> data);  // takes ownership\n"
        "ProcessData(std::move(my_data));  // caller gives up ownership",
        "Ownership transfer:")

    section(t1, "Key Modern Features (C++14/17/20)", [
        "auto - type deduction; structured bindings: auto [key, val] = pair;",
        "constexpr - compile-time evaluation (Chromium uses heavily)",
        "std::optional<T> - nullable value type (Chromium: absl::optional)",
        "std::string_view - non-owning string reference (zero-copy)",
        "std::variant<Ts...> - type-safe tagged union",
        "Lambda captures: [=] by value, [&] by ref, [this], [x = std::move(y)]",
        "if constexpr - compile-time branching (C++17)",
        "Concepts (C++20) - constrain templates (Chromium starting to adopt)",
    ], bullet_color=BLUE)

    section(t1, "RAII (Resource Acquisition Is Initialization)", [
        "Core C++ idiom: acquire resource in constructor, release in destructor",
        "Guarantees cleanup even if exceptions thrown or early returns",
        "Smart pointers are RAII for heap memory",
        "Chromium: base::ScopedFD (file descriptors), base::AutoLock (mutexes)",
        "Electron: use RAII to ensure cleanup of native handles, temp files, etc.",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 2: Chromium C++ Patterns
    # =====================================================================
    t2f, t2 = make_tab(notebook, CARD)
    notebook.add(t2f, text="  Chromium C++  ")

    section(t2, "Chromium's base:: Library", [
        "base::FilePath - cross-platform path handling",
        "base::Time / base::TimeTicks / base::TimeDelta - time utilities",
        "base::Value - JSON-like dynamic value type (dict, list, string, etc.)",
        "base::StringPiece - non-owning string ref (like string_view)",
        "base::CommandLine - parse command-line flags",
        "base::Callback / base::OnceCallback / base::RepeatingCallback - type-erased callables",
    ])

    code_block(t2,
        "base::OnceCallback<void(int)> cb = base::BindOnce(&Foo::Bar, ptr, arg);\n"
        "std::move(cb).Run(42);  // OnceCallback must be moved to invoke",
        "Callbacks (base::Bind):")

    section(t2, "Threading & Task Posting", [
        "base::SequencedTaskRunner - post tasks to a specific sequence",
        "base::ThreadPool::PostTask() - run work on thread pool",
        "base::PostTask(FROM_HERE, {base::TaskPriority::USER_VISIBLE}, cb)",
        "content::BrowserThread::UI / IO - post to browser main or IO thread",
        "base::WaitableEvent, base::Lock, base::AutoLock for synchronization",
        "Rule: never block the UI thread; post work and callback on completion",
    ], bullet_color=GREEN)

    code_block(t2,
        "content::GetUIThreadTaskRunner({})->PostTask(\n"
        "    FROM_HERE,\n"
        "    base::BindOnce(&MyClass::OnResult, weak_factory_.GetWeakPtr(), result));",
        "Post to UI thread:")

    section(t2, "Prevent Use-After-Free", [
        "base::WeakPtr<T> - pointers that auto-null when T is destroyed",
        "weak_factory_.GetWeakPtr() pattern in async callbacks",
        "WeakPtr must be created and dereferenced on same sequence",
        "raw_ptr<T> (MiraclePtr) - Chromium's checked raw pointer (use-after-free detection)",
        "raw_ref<T> - checked raw reference",
    ], bullet_color=ACCENT)

    code_block(t2,
        "class MyClass {\n"
        "  void DoAsyncWork() {\n"
        "    PostTask(base::BindOnce(&MyClass::OnDone,\n"
        "                            weak_factory_.GetWeakPtr()));\n"
        "  }\n"
        "  void OnDone() { /* safe: weak_ptr nulled if this deleted */ }\n"
        "  base::WeakPtrFactory<MyClass> weak_factory_{this};  // must be LAST member\n"
        "};",
        "WeakPtr pattern:")

    section(t2, "Chromium Naming Conventions", [
        "Classes: PascalCase (MyClassName)",
        "Methods: PascalCase (DoSomething())",
        "Members: trailing underscore (member_variable_)",
        "Constants: kPascalCase (kMaxRetries)",
        "Namespaces: lowercase (content::, blink::, base::)",
        "Files: snake_case.cc / snake_case.h",
        "Build: GN (generate ninja) - BUILD.gn files, not CMake",
    ], bullet_color=ORANGE)

    # =====================================================================
    # Tab 3: V8 C++ API
    # =====================================================================
    t3f, t3 = make_tab(notebook, CARD)
    notebook.add(t3f, text="  V8 C++ API  ")

    section(t3, "Core V8 Types (v8:: namespace)", [
        "v8::Isolate - independent V8 VM instance (one per thread)",
        "v8::HandleScope - RAII scope for local handles (prevents leaks)",
        "v8::Local<T> - garbage-collected handle, valid within HandleScope",
        "v8::Persistent<T> - handle that outlives HandleScope (prevent premature GC)",
        "v8::Global<T> - movable persistent handle (preferred over Persistent)",
        "v8::Context - execution environment (global object, builtins)",
    ])

    code_block(t3,
        "v8::Isolate::Scope isolate_scope(isolate);\n"
        "v8::HandleScope handle_scope(isolate);\n"
        "v8::Local<v8::Context> ctx = v8::Context::New(isolate);\n"
        "v8::Context::Scope context_scope(ctx);",
        "Typical V8 setup:")

    section(t3, "Exposing C++ to JavaScript", [
        "v8::FunctionTemplate - blueprint for JS functions backed by C++",
        "v8::ObjectTemplate - blueprint for JS objects with C++ getters/setters",
        "SetNativeDataProperty() - define a property with C++ getter/setter",
        "SetCallHandler() - define a function template's C++ callback",
        "args.GetReturnValue().Set(value) - return a value from C++ to JS",
    ], bullet_color=GREEN)

    code_block(t3,
        "void MyFunction(const v8::FunctionCallbackInfo<v8::Value>& args) {\n"
        "  v8::Isolate* isolate = args.GetIsolate();\n"
        "  v8::Local<v8::String> result =\n"
        "      v8::String::NewFromUtf8(isolate, \"hello\").ToLocalChecked();\n"
        "  args.GetReturnValue().Set(result);\n"
        "}",
        "C++ function callable from JS:")

    section(t3, "V8 Embedder API Patterns", [
        "v8::TryCatch - catch JS exceptions in C++ code",
        "v8::MaybeLocal<T> - nullable handle (operation may fail); must check .IsEmpty()",
        "v8::Maybe<T> - nullable scalar; use .FromJust() (DCHECK) or .FromMaybe(default)",
        "isolate->ThrowException() - throw JS error from C++",
        "v8::External - wrap arbitrary C++ pointer as a JS value",
    ], bullet_color=BLUE)

    section(t3, "Memory & GC Integration", [
        "v8::EmbedderHeapTracer - let V8 GC trace C++ objects (unified GC)",
        "isolate->AdjustAmountOfExternalAllocatedMemory(delta) - hint GC about C++ memory",
        "CppHeap (Oilpan) - Chromium's traced C++ GC, integrated with V8 GC",
        "Mark C++ pointers as GC roots or trace them to prevent premature collection",
        "SetWeak() on Global handles: invoke callback before GC collects the object",
    ], bullet_color=PURPLE)

    code_block(t3,
        "// Mark external memory so V8 GC accounts for it\n"
        "isolate->AdjustAmountOfExternalAllocatedMemory(buffer_size);\n"
        "// Later, when buffer freed:\n"
        "isolate->AdjustAmountOfExternalAllocatedMemory(-buffer_size);",
        "External memory pressure:")

    # =====================================================================
    # Tab 4: Node.js Native Addons
    # =====================================================================
    t4f, t4 = make_tab(notebook, CARD)
    notebook.add(t4f, text="  Node Native  ")

    section(t4, "Node-API (N-API) - Stable ABI", [
        "C API that is ABI-stable across Node.js versions (no recompile needed)",
        "napi_env - opaque handle representing the N-API environment",
        "napi_value - opaque handle for any JS value",
        "napi_create_function() - expose C/C++ function to JS",
        "napi_get_cb_info() - extract args, this, data from callback",
        "Preferred over raw V8 API for Node addons (Electron recommends N-API)",
    ])

    code_block(t4,
        "napi_value MyFunc(napi_env env, napi_callback_info info) {\n"
        "  size_t argc = 1;\n"
        "  napi_value argv[1];\n"
        "  napi_get_cb_info(env, info, &argc, argv, nullptr, nullptr);\n"
        "  // ... process args, return result\n"
        "}",
        "N-API callback:")

    section(t4, "node-addon-api (C++ Wrapper)", [
        "C++ wrapper around N-API (header-only, zero overhead)",
        "Napi::Env, Napi::Value, Napi::Object, Napi::Function, etc.",
        "Napi::ObjectWrap<T> - wrap C++ class as JS object with ref tracking",
        "Napi::AsyncWorker - run C++ work off main thread, callback on completion",
        "Napi::ThreadSafeFunction - call JS from any C++ thread safely",
    ], bullet_color=GREEN)

    code_block(t4,
        "class MyWorker : public Napi::AsyncWorker {\n"
        "  void Execute() override { /* runs on worker thread */ }\n"
        "  void OnOK() override { /* runs on main thread, call JS callback */ }\n"
        "};",
        "AsyncWorker pattern:")

    section(t4, "Building Native Addons", [
        "node-gyp: build tool using GYP (binding.gyp config file)",
        "cmake-js: alternative using CMake (better IDE support)",
        "prebuild / prebuildify: distribute prebuilt binaries (skip compile on install)",
        "Electron-specific: electron-rebuild to recompile against Electron's Node headers",
        "ABI version: Electron's Node ABI may differ from stock Node.js",
    ], bullet_color=ORANGE)

    subsection(t4, "Electron native addon gotchas:", [
        "Must compile against Electron's headers (different V8/Node version)",
        "electron-rebuild or @electron/rebuild handles this",
        "Context-aware addons required for Electron's renderer process reuse",
        "NAPI_MODULE_INIT() for context-aware N-API modules",
        "ASAR packaging: native .node files must be unpacked (asarUnpack in config)",
    ])

    section(t4, "Thread Safety in Addons", [
        "JS is single-threaded: never call napi_* from non-main threads",
        "ThreadSafeFunction: queue calls from worker threads -> main thread executes them",
        "uv_async_send: libuv primitive for waking main loop from another thread",
        "Mutexes for shared C++ state accessed from both JS thread and workers",
        "Prevent deadlocks: always acquire locks in consistent order across threads",
    ], bullet_color=ACCENT)

    # =====================================================================
    # Tab 5: Memory & Performance
    # =====================================================================
    t5f, t5 = make_tab(notebook, CARD)
    notebook.add(t5f, text="  Memory & Perf  ")

    section(t5, "Memory Model", [
        "Stack: automatic storage, LIFO, fast alloc/dealloc, limited size (~1-8MB)",
        "Heap: dynamic storage (new/malloc), unlimited-ish, slower, must be freed",
        "RAII: tie heap lifetime to stack object lifetime (smart pointers, containers)",
        "Move semantics: avoid unnecessary heap copies of large objects",
        "Placement new: construct object in pre-allocated memory (arena allocation)",
    ])

    section(t5, "Chromium's Allocators", [
        "PartitionAlloc: Chromium's custom allocator (default for most allocations)",
        "Partitions separate allocation types (buffers, DOM nodes, etc.) for security",
        "Guards against use-after-free via quarantine and pool isolation",
        "BackupRefPtr (MiraclePtr): UAF detection via ref-count on partition slot",
        "Oilpan (cppgc): garbage-collected heap for Blink DOM objects",
    ], bullet_color=GREEN)

    section(t5, "Cache-Friendly C++", [
        "Data-oriented design: prefer arrays of structs or struct of arrays",
        "Contiguous memory (std::vector) is king for iteration perf (cache lines)",
        "std::vector > std::list for almost all use cases (cache locality)",
        "Avoid pointer chasing: deep pointer chains thrash the cache",
        "Hot/cold splitting: separate frequently/rarely accessed fields",
        "alignas(64) to align to cache line boundaries if needed",
    ], bullet_color=BLUE)

    section(t5, "Avoiding Copies & Allocations", [
        "Pass large objects by const& (const reference) not by value",
        "Return by value with NRVO (Named Return Value Optimization) - compiler elides copy",
        "std::string_view / base::StringPiece for read-only string params",
        "Reserve container capacity: vec.reserve(n) to avoid reallocations",
        "emplace_back() instead of push_back() to construct in-place",
        "Small Buffer Optimization (SBO): std::string stores short strings inline",
    ], bullet_color=ORANGE)

    section(t5, "Profiling C++ in Chromium", [
        "perf (Linux): sampling profiler, generates flame graphs",
        "Perfetto: Chromium's tracing framework, integrates with chrome://tracing",
        "TRACE_EVENT macro: instrument C++ code with trace categories",
        "AddressSanitizer (ASan): detect buffer overflows, use-after-free at runtime",
        "MemorySanitizer (MSan): detect use of uninitialized memory",
        "ThreadSanitizer (TSan): detect data races",
        "UndefinedBehaviorSanitizer (UBSan): detect undefined behavior",
        "valgrind/massif: heap profiling (heavier weight than ASan)",
    ], bullet_color=PURPLE)

    # =====================================================================
    # Tab 6: Patterns & Idioms
    # =====================================================================
    t6f, t6 = make_tab(notebook, CARD)
    notebook.add(t6f, text="  Patterns  ")

    section(t6, "Observer Pattern (Chromium-style)", [
        "base::ObserverList<Observer> - type-safe observer list with iteration safety",
        "Observers are raw pointers; must remove before destruction",
        "AddObserver() / RemoveObserver() / for (auto& obs : observer_list_)",
        "Used everywhere in Chromium: WebContentsObserver, WidgetObserver, etc.",
    ])

    code_block(t6,
        "class MyObserver : public base::CheckedObserver {\n"
        " public:\n"
        "  virtual void OnEvent(int data) = 0;\n"
        "};\n"
        "base::ObserverList<MyObserver> observers_;\n"
        "for (auto& obs : observers_) obs.OnEvent(42);",
        "Observer pattern:")

    section(t6, "Pimpl (Pointer to Implementation)", [
        "Hide implementation details from header (faster compile, stable ABI)",
        "Header declares class with std::unique_ptr<Impl>; .cc defines Impl",
        "Chromium uses this heavily to reduce header dependencies",
    ], bullet_color=GREEN)

    section(t6, "CRTP (Curiously Recurring Template Pattern)", [
        "class Derived : public Base<Derived> - static polymorphism",
        "Avoids virtual dispatch overhead; resolved at compile time",
        "Used in V8 and Blink for type-safe mixins and visitors",
    ], bullet_color=BLUE)

    section(t6, "Enum Classes & Flags", [
        "enum class: scoped, strongly typed (no implicit int conversion)",
        "Chromium bitfield pattern: DEFINE_ENUM_FLAG_OPERATORS(MyFlags)",
        "base::EnumSet<T> for type-safe set of enum values",
    ], bullet_color=ORANGE)

    section(t6, "Error Handling (Chromium Style)", [
        "No exceptions: Chromium disables C++ exceptions entirely (-fno-exceptions)",
        "Return bool / enum error codes from functions",
        "absl::optional<T> for nullable returns (prefer over nullptr/sentinel)",
        "CHECK() / DCHECK() macros for invariants (DCHECK = debug-only)",
        "LOG(ERROR) / LOG(WARNING) / VLOG(1) for diagnostics",
        "base::expected<T, E> (C++23 inspired) for Result-type returns",
    ], bullet_color=ACCENT)

    section(t6, "Concurrency Patterns", [
        "Sequence-based: bind work to a SequencedTaskRunner (no raw threads)",
        "base::Lock + base::AutoLock for critical sections (when needed)",
        "base::AtomicFlag, std::atomic<T> for lock-free single-value communication",
        "Prefer message passing (PostTask) over shared mutable state",
        "base::SequenceBound<T>: own an object that lives on another sequence",
    ], bullet_color=PURPLE)

    code_block(t6,
        "// Object lives and is destroyed on background sequence\n"
        "base::SequenceBound<MyService> service_(\n"
        "    base::ThreadPool::CreateSequencedTaskRunner({}),\n"
        "    constructor_arg1, constructor_arg2);\n"
        "service_.AsyncCall(&MyService::DoWork).Then(on_complete);",
        "SequenceBound (own object on another thread):")

    footer = tk.Frame(root, bg=BG, height=28)
    footer.pack(fill="x")
    footer.pack_propagate(False)
    tk.Label(footer, text="Always on top  |  C++ for Chromium / V8 / Electron",
             font=("Segoe UI", 9, "italic"), fg=MUTED, bg=BG).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    build_gui()

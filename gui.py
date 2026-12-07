# gui.py

import core.case_tools as case_tools
import core.cleaner_tools as cleaner_tools
import core.developer_tools as developer_tools

import tkinter as tk
from tkinter import ttk


def main(version: str = ""):
    root = tk.Tk()
    title = f"Text Toolbox v{version}" if version else "Text Toolbox"
    root.title(title)

    window_width = 800
    window_height = 600

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2

    root.geometry(
        f"{window_width}x{window_height}+{x}+{y}"
    )
    root.minsize(800, 600)

    # Main layout
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    main_frame = ttk.Frame(root, padding=10)
    main_frame.grid(row=0, column=0, sticky="nsew")
    main_frame.columnconfigure(0, weight=1)
    main_frame.columnconfigure(1, weight=1)
    main_frame.rowconfigure(0, weight=1)

    # Input area
    input_frame = ttk.LabelFrame(
        main_frame, text="Input", padding=5
    )
    input_frame.grid(
        row=0, column=0, sticky="nsew", padx=(0, 5)
    )
    input_frame.rowconfigure(0, weight=1)
    input_frame.columnconfigure(0, weight=1)

    input_text = tk.Text(input_frame, wrap="word")
    input_text.grid(row=0, column=0, sticky="nsew")

    input_scrollbar = ttk.Scrollbar(
        input_frame,
        orient="vertical",
        command=input_text.yview,
    )
    input_scrollbar.grid(row=0, column=1, sticky="ns")
    input_text.configure(yscrollcommand=input_scrollbar.set)

    # Output area (read-only, selection and copy enabled)
    output_frame = ttk.LabelFrame(
        main_frame, text="Output", padding=5
    )
    output_frame.grid(
        row=0, column=1, sticky="nsew", padx=(5, 0)
    )
    output_frame.rowconfigure(0, weight=1)
    output_frame.columnconfigure(0, weight=1)

    output_text = tk.Text(output_frame, wrap="word", state="disabled")
    output_text.grid(row=0, column=0, sticky="nsew")

    output_scrollbar = ttk.Scrollbar(
        output_frame,
        orient="vertical",
        command=output_text.yview,
    )
    output_scrollbar.grid(row=0, column=1, sticky="ns")
    output_text.configure(yscrollcommand=output_scrollbar.set)

    # Bind Ctrl+A for both text boxes & focus Output on click for easy Ctrl+C
    def select_all(widget):
        widget.tag_add(tk.SEL, "1.0", "end-1c")
        widget.mark_set(tk.INSERT, "1.0")
        widget.see(tk.INSERT)
        widget.focus_set()
        return "break"

    input_text.bind("<Control-a>", lambda e: select_all(input_text))
    input_text.bind("<Control-A>", lambda e: select_all(input_text))
    output_text.bind("<Control-a>", lambda e: select_all(output_text))
    output_text.bind("<Control-A>", lambda e: select_all(output_text))
    output_text.bind("<Button-1>", lambda e: output_text.focus_set())

    # Helper functions
    def count_lines(text: str) -> int:
        if not text:
            return 0
        normalized = text.replace("\r\n", "\n").replace("\r", "\n")
        return len(normalized.split("\n"))

    def set_output_text(text: str):
        output_text.configure(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert("1.0", text)
        output_text.configure(state="disabled")

    def update_stats():
        inp_text = input_text.get("1.0", "end-1c")
        out_text = output_text.get("1.0", "end-1c")

        inp_chars = len(inp_text)
        inp_words = len(inp_text.split()) if inp_text.strip() else 0
        inp_lines = count_lines(inp_text)

        out_chars = len(out_text)
        out_words = len(out_text.split()) if out_text.strip() else 0
        out_lines = count_lines(out_text)

        w_chars = max(len(str(inp_chars)), len(str(out_chars)), 1)
        w_words = max(len(str(inp_words)), len(str(out_words)), 1)
        w_lines = max(len(str(inp_lines)), len(str(out_lines)), 1)

        input_stats_var.set(
            f" Input: {inp_chars:>{w_chars}} chars | {inp_words:>{w_words}} words | {inp_lines:>{w_lines}} lines"
        )
        output_stats_var.set(
            f"Output: {out_chars:>{w_chars}} chars | {out_words:>{w_words}} words | {out_lines:>{w_lines}} lines"
        )

    def update_button_states(event=None):
        input_text.edit_modified(False)

        has_input = bool(
            input_text.get("1.0", "end-1c").strip()
        )
        has_output = bool(
            output_text.get("1.0", "end-1c")
        )

        input_state = "normal" if has_input else "disabled"
        output_state = "normal" if has_output else "disabled"

        for button in input_dependent_buttons:
            button.configure(state=input_state)

        line_ending_dropdown.configure(
            state="readonly" if has_input else "disabled"
        )

        copy_button.configure(state=output_state)
        replace_button.configure(state=output_state)

        update_stats()

    def convert_text(converter):
        text = input_text.get("1.0", "end-1c")
        result = converter(text)
        set_output_text(result)
        update_button_states()

    def run_uuid_generator():
        current_output = output_text.get("1.0", "end-1c")
        result = developer_tools.generate_uuid_output(current_output)
        set_output_text(result)
        output_text.see(tk.END)
        update_button_states()

    # Button definitions
    case_button_definitions = [
        ("UPPERCASE", case_tools.to_uppercase),
        ("lowercase", case_tools.to_lowercase),
        ("Title Case", case_tools.to_title_case),
        ("Sentence Case", case_tools.to_sentence_case),
        ("Invert Case", case_tools.invert_case),
        ("camelCase", case_tools.to_camel_case),
        ("PascalCase", case_tools.to_pascal_case),
        ("snake_case", case_tools.to_snake_case),
        ("kebab-case", case_tools.to_kebab_case),
        ("CONSTANT_CASE", case_tools.to_constant_case),
    ]

    cleaning_button_definitions = [
        ("Remove Leading/Trailing Spaces", cleaner_tools.remove_leading_trailing_spaces),
        ("Remove Extra Spaces", cleaner_tools.remove_extra_spaces),
        ("Remove Blank Lines", cleaner_tools.remove_blank_lines),
        ("Remove Duplicate Lines", cleaner_tools.remove_duplicate_lines),
        ("Remove Special Characters", cleaner_tools.remove_special_characters),
        ("Remove Digits", cleaner_tools.remove_digits),
        ("Remove Tabs", cleaner_tools.remove_tabs),
        ("Normalize to ASCII", cleaner_tools.normalize_to_ascii),
        ("Non-ASCII to Codes", cleaner_tools.escape_non_ascii),
        ("Find Non-ASCII", cleaner_tools.find_non_ascii),
    ]

    # (label, function, requires_input)
    developer_button_definitions = [
        ("Format JSON", developer_tools.format_json, True),
        ("Minify JSON", developer_tools.minify_json, True),
        ("Minify Python Code", developer_tools.minify_python_code, True),
        ("Generate UUID v4", run_uuid_generator, False),
        ("Base64 Encode", developer_tools.base64_encode, True),
        ("Base64 Decode", developer_tools.base64_decode, True),
        ("URL Encode", developer_tools.url_encode, True),
        ("URL Decode", developer_tools.url_decode, True),
        ("HTML Escape", developer_tools.html_escape, True),
        ("HTML Unescape", developer_tools.html_unescape, True),
        ("SHA-256 Hash", developer_tools.sha256_hash, True),
        ("MD5 Hash", developer_tools.md5_hash, True),
    ]

    input_dependent_buttons = []

    # Tabbed Tool Panel (Row 1) - all tabs use a uniform 4x3 grid
    notebook = ttk.Notebook(main_frame)
    notebook.grid(
        row=1, column=0, columnspan=2,
        sticky="ew", pady=(10, 0)
    )

    # Tab 1: Case Conversion (4x3 grid: 4, 4, 2)
    case_tab = ttk.Frame(notebook, padding=8)
    notebook.add(case_tab, text="Case Conversion")

    for i in range(4):
        case_tab.columnconfigure(i, weight=1)

    for index, (label, converter) in enumerate(case_button_definitions):
        button = ttk.Button(
            case_tab,
            text=label,
            command=lambda func=converter: convert_text(func),
        )
        row = index // 4
        column = index % 4
        button.grid(row=row, column=column, padx=5, pady=5, sticky="ew")
        input_dependent_buttons.append(button)

    # Tab 2: Text Cleaning (4x3 grid)
    cleaning_tab = ttk.Frame(notebook, padding=8)
    notebook.add(cleaning_tab, text="Text Cleaning")

    for i in range(4):
        cleaning_tab.columnconfigure(i, weight=1)

    for index, (label, cleaner) in enumerate(cleaning_button_definitions):
        button = ttk.Button(
            cleaning_tab,
            text=label,
            command=lambda func=cleaner: convert_text(func),
        )
        row = index // 4
        column = index % 4
        button.grid(row=row, column=column, padx=5, pady=5, sticky="ew")
        input_dependent_buttons.append(button)

    # Line-ending controls in Row 2, Columns 2-3
    line_ending_style = tk.StringVar(value="windows")

    line_ending_selector_frame = ttk.Frame(cleaning_tab)
    line_ending_selector_frame.grid(
        row=2, column=2, padx=5, pady=5, sticky="ew"
    )
    line_ending_selector_frame.columnconfigure(1, weight=1)

    ttk.Label(
        line_ending_selector_frame,
        text="Line Endings:",
    ).grid(row=0, column=0, padx=(0, 5), sticky="w")

    line_ending_dropdown = ttk.Combobox(
        line_ending_selector_frame,
        textvariable=line_ending_style,
        values=("windows", "unix", "mac"),
        state="readonly",
        width=8,
    )
    line_ending_dropdown.grid(row=0, column=1, sticky="ew")

    normalize_line_endings_button = ttk.Button(
        cleaning_tab,
        text="Normalize Line Endings",
        command=lambda: convert_text(
            lambda text: cleaner_tools.normalize_line_endings(
                text, line_ending_style.get()
            )
        ),
    )
    normalize_line_endings_button.grid(
        row=2, column=3, padx=5, pady=5, sticky="ew"
    )
    input_dependent_buttons.append(normalize_line_endings_button)

    # Tab 3: Developer Tools (4x3 grid)
    developer_tab = ttk.Frame(notebook, padding=8)
    notebook.add(developer_tab, text="Developer Tools")

    for i in range(4):
        developer_tab.columnconfigure(i, weight=1)

    for index, (label, func, requires_input) in enumerate(developer_button_definitions):
        button = ttk.Button(
            developer_tab,
            text=label,
            command=(
                (lambda f=func: convert_text(f))
                if requires_input
                else func
            ),
        )
        row = index // 4
        column = index % 4
        button.grid(row=row, column=column, padx=5, pady=5, sticky="ew")
        if requires_input:
            input_dependent_buttons.append(button)

    # Bottom Action & Stats Frame (Row 2)
    action_frame = ttk.Frame(main_frame)
    action_frame.grid(
        row=2, column=0, columnspan=2,
        sticky="ew", pady=(10, 0)
    )
    action_frame.columnconfigure(0, weight=1)
    action_frame.columnconfigure(1, weight=0)

    # Left side: Live Stats Labels (Using Consolas monospaced font)
    stats_frame = ttk.Frame(action_frame)
    stats_frame.grid(row=0, column=0, sticky="w")

    input_stats_var = tk.StringVar(value=" Input: 0 chars | 0 words | 0 lines")
    output_stats_var = tk.StringVar(value="Output: 0 chars | 0 words | 0 lines")

    ttk.Label(stats_frame, textvariable=input_stats_var, font=("Consolas", 9)).grid(row=0, column=0, sticky="w")
    ttk.Label(stats_frame, textvariable=output_stats_var, font=("Consolas", 9)).grid(row=1, column=0, sticky="w")

    # Output actions
    status_var = tk.StringVar(value="")
    status_after_id = None

    def show_status(message: str):
        nonlocal status_after_id
        if status_after_id is not None:
            root.after_cancel(status_after_id)
        status_var.set(message)
        status_after_id = root.after(2000, lambda: status_var.set(""))

    def copy_output():
        text = output_text.get("1.0", "end-1c")
        root.clipboard_clear()
        root.clipboard_append(text)
        show_status("Copied!")

    def replace_input():
        text = output_text.get("1.0", "end-1c")
        input_text.delete("1.0", tk.END)
        input_text.insert("1.0", text)
        update_button_states()

    def clear_text():
        input_text.delete("1.0", tk.END)
        set_output_text("")
        input_text.focus_set()
        update_button_states()

    # Right side: Feedback label + Action Buttons
    buttons_subframe = ttk.Frame(action_frame)
    buttons_subframe.grid(row=0, column=1, sticky="e")

    ttk.Label(buttons_subframe, textvariable=status_var, foreground="green").grid(row=0, column=0, padx=(0, 8))

    copy_button = ttk.Button(buttons_subframe, text="Copy Output", command=copy_output)
    copy_button.grid(row=0, column=1, padx=3)

    replace_button = ttk.Button(buttons_subframe, text="Replace Input", command=replace_input)
    replace_button.grid(row=0, column=2, padx=3)

    ttk.Button(buttons_subframe, text="Clear", command=clear_text).grid(row=0, column=3, padx=3)
    ttk.Button(buttons_subframe, text="Exit", command=root.destroy).grid(row=0, column=4, padx=(3, 0))

    # Monitor changes in Input area and initialize button states at startup
    input_text.bind("<<Modified>>", update_button_states)
    update_button_states()

    root.mainloop()

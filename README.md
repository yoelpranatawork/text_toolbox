# Text Toolbox

**Text Toolbox** is a lightweight desktop application built with Python and Tkinter that brings everyday text manipulation, cleaning, and developer utilities together in one offline interface.

Instead of relying on external websites or online converters, Text Toolbox lets you process text locally with quick, one-click tools.

## Features

### 1. Case Conversion

Convert text across prose and programming case styles (programming cases are processed line by line):

- **UPPERCASE** - Converts all letters to uppercase.
- **lowercase** - Converts all letters to lowercase.
- **Title Case** - Capitalizes the first letter of each word.
- **Sentence Case** - Capitalizes the first character of the text.
- **Invert Case** - Swaps uppercase letters to lowercase and vice versa.
- **camelCase** - Converts each line to `camelCase`.
- **PascalCase** - Converts each line to `PascalCase`.
- **snake_case** - Converts each line to `snake_case`.
- **kebab-case** - Converts each line to `kebab-case`.
- **CONSTANT_CASE** - Converts each line to `CONSTANT_CASE`.

### 2. Text Cleaning

Clean, inspect, and normalize text with built-in utilities:

- **Remove Leading/Trailing Spaces** - Strips leading and trailing spaces or tabs from each line.
- **Remove Extra Spaces** - Collapses consecutive spaces while preserving leading and trailing spaces.
- **Remove Blank Lines** - Removes empty or whitespace-only lines.
- **Remove Duplicate Lines** - Removes duplicate lines while preserving original order.
- **Remove Special Characters** - Keeps only alphanumeric characters, spaces, tabs, and line breaks.
- **Remove Digits** - Removes all numeric digits.
- **Remove Tabs** - Removes tab characters.
- **Normalize to ASCII** - Converts supported Unicode characters (smart quotes, dashes, ellipsis, non-breaking spaces, accented letters) into ASCII equivalents and strips unsupported characters.
- **Non-ASCII to Codes** - Replaces non-ASCII characters inline with Unicode escapes (`\uXXXX` or `\UXXXXXXXX`).
- **Find Non-ASCII** - Generates a report listing every non-ASCII character with its line, column, Unicode name, decimal value, and hex code (`U+XXXX`).
- **Normalize Line Endings** - Converts line endings to Windows (`CRLF`), Unix (`LF`), or Classic Mac (`CR`).

### 3. Developer Tools

Quick utilities for formatting, encoding, escaping, hashing, and ID generation:

- **Format JSON** - Validates and pretty-prints JSON with 4-space indentation.
- **Minify JSON** - Validates and compacts JSON onto a single line.
- **Minify Python Code** - Strips comments and docstrings from Python code using `ast`.
- **Generate UUID v4** - Generates a random UUID v4 (always enabled, even when Input is empty). Appends a new UUID on a new line if Output currently contains only UUIDs, or replaces non-UUID content with a fresh UUID.
- **Base64 Encode / Base64 Decode** - Encodes text to or decodes text from Base64.
- **URL Encode / URL Decode** - Percent-encodes or decodes URL text.
- **HTML Escape / HTML Unescape** - Escapes or unescapes HTML special characters and entities.
- **SHA-256 Hash / MD5 Hash** - Computes the SHA-256 or MD5 hex digest of the input text.

### 4. Interface & Usability

- Organized 3-tab layout (`Case Conversion`, `Text Cleaning`, `Developer Tools`) designed to fit cleanly at `800x600` and larger resolutions.
- Side-by-side **Input** and read-only **Output** text areas (with selection and copying enabled).
- Live character, word, and line counters for both Input and Output, plus live cursor position (`Ln`, `Col`) for Input.
- **Word Wrap** toggle (off by default, with horizontal scrollbars shown when disabled).
- `Ctrl+A` keyboard shortcut to select all text in Input or Output.
- Action bar with **Copy Output** (with `"Copied!"` confirmation), **Replace Input**, **Clear**, and **Exit**.
- **Help → About Text Toolbox** menu dialog displaying version, author, copyright, and license details.
- Automatic button state management based on Input and Output content.

## Getting Started

### 1. Download and Extract Text Toolbox

Download the release archive (`texttoolbox-v1.1.1.zip`) from the [Text Toolbox v1.1.1 release](https://github.com/yoelpranatawork/text_toolbox/releases/tag/v1.1.1) and extract it.

> Note: The v1.1.1 release will be available after it has been published.

The extracted `texttoolbox-v1.1.1` folder contains:

```text
texttoolbox-v1.1.1/
 texttoolbox.exe
 README.md
 LICENSE
 THIRD_PARTY_NOTICES.txt
```

### 2. Run Text Toolbox

Double-click `texttoolbox.exe` to launch the application-no separate Python installation is required.

1. Enter or paste your text into the **Input** area.
2. Select a tab (**Case Conversion**, **Text Cleaning**, or **Developer Tools**) and click a tool button.
3. Review the result in the **Output** area, then use **Copy Output** or **Replace Input** as needed.

## Running from Source & Building the Executable

If you want to run Text Toolbox directly with Python or build the standalone `.exe`:

1. **Clone the repository:**

   ```bash
   git clone https://github.com/[USERNAME]/text_toolbox.git
   cd text_toolbox
   ```

2. **Run from source:**

   ```bash
   python app.py
   ```

   No third-party packages are required to run from source-Text Toolbox uses only Python's standard library.

3. **Build the standalone Windows executable (optional):**

   Install PyInstaller:

   ```bash
   pip install -r requirements.txt
   ```

   Build the executable:

   ```bash
   pyinstaller --onefile --windowed --name texttoolbox app.py
   ```

   The compiled executable will be placed in the `dist\` folder (`dist\texttoolbox.exe`).

   > **Note:** PyInstaller builds executables for the operating system it runs on. Build separately for each target OS.

## Important Notes

- Text Toolbox runs completely offline and does not send your text to any external servers or APIs.
- Text Toolbox has currently been tested on Windows.

## Requirements

- **Standalone executable:** Windows (no separate Python installation required).
- **Running from source:** Python 3.9 or later with Tkinter (included with standard Python installations on Windows). `PyInstaller` in `requirements.txt` is only needed if you want to build the `.exe`.

## Disclaimer

Text Toolbox is provided **"as is" and "as available,"** without any express or implied warranties, to the fullest extent permitted by applicable law.

There is no guarantee that the tool will work without errors, meet every user's requirements, or receive future updates, new features, bug fixes, maintenance, or technical support. The author has no obligation to continue developing or maintaining the project.

Users are solely responsible for how they use this application and for any outputs or consequences resulting from its use. To the fullest extent permitted by applicable law, the author shall not be held liable for any loss, damage, or other liability arising from the use of, inability to use, or reliance on this application.

## Version

Current application version: **1.1.1**

## License

Text Toolbox is distributed under the **Text Toolbox Custom Free Distribution License**. Free personal and internal work use, modification, and non-commercial redistribution are permitted under the license terms, subject to attribution requirements and restrictions on commercial distribution and commercial benefit.

Any commercial distribution or activity that generates commercial benefit connected to Text Toolbox requires prior written permission from the original copyright holder.

The software is provided "as is", without warranty. No updates, bug fixes, technical support, or future features are guaranteed.

See the [LICENSE](LICENSE) file for the complete terms and [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt) for applicable third-party notices.

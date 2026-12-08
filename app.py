# app.py

import gui


APP_NAME = "Text Toolbox"
VERSION = "1.1.1"
AUTHOR = "Yoel Pranata <yoelpranata.work@gmail.com>"
COPYRIGHT = "Copyright (c) 2026 Yoel Pranata"

def main():
    gui.main(
        app_name=APP_NAME,
        version=VERSION,
        author=AUTHOR,
        copyright_text=COPYRIGHT,
    )


if __name__ == "__main__":
    main()

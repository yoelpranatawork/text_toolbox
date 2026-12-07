# core/developer_tools.py

import ast
import base64
import hashlib
import html
import json
import re
import urllib.parse
import uuid


_UUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)

def minify_python_code(text: str) -> str:
    """Strips comments and docstrings from Python code using ast."""
    try:
        tree = ast.parse(text)

        def remove_docstring(node):
            if (
                node.body
                and isinstance(node.body[0], ast.Expr)
                and isinstance(node.body[0].value, ast.Constant)
                and isinstance(node.body[0].value.value, str)
            ):
                node.body.pop(0)
                if not node.body:
                    node.body.append(ast.Pass())

        # Remove module-level docstring if present
        remove_docstring(tree)

        # Remove function, class, and async function docstrings
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                remove_docstring(n)

        return ast.unparse(tree)
    except Exception as e:
        return f"# Error cleaning Python code: {str(e)}"


def format_json(text: str) -> str:
    """Pretty prints and validates JSON text."""
    try:
        parsed = json.loads(text)
        return json.dumps(parsed, indent=4)
    except Exception as e:
        return f"Invalid JSON: {str(e)}"


def minify_json(text: str) -> str:
    """Minifies and validates JSON text."""
    try:
        parsed = json.loads(text)
        return json.dumps(parsed, separators=(",", ":"))
    except Exception as e:
        return f"Invalid JSON: {str(e)}"


def base64_encode(text: str) -> str:
    """Encodes text to Base64."""
    return base64.b64encode(text.encode("utf-8")).decode("utf-8")


def base64_decode(text: str) -> str:
    """Decodes text from Base64."""
    try:
        return base64.b64decode(text.encode("utf-8")).decode("utf-8")
    except Exception as e:
        return f"Invalid Base64: {str(e)}"


def url_encode(text: str) -> str:
    """URL encodes text."""
    return urllib.parse.quote(text)


def url_decode(text: str) -> str:
    """URL decodes text."""
    return urllib.parse.unquote(text)


def html_escape(text: str) -> str:
    """Escapes HTML special characters."""
    return html.escape(text, quote=True)


def html_unescape(text: str) -> str:
    """Unescapes HTML entities."""
    return html.unescape(text)


def sha256_hash(text: str) -> str:
    """Returns the SHA-256 hex digest of the text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def md5_hash(text: str) -> str:
    """Returns the MD5 hex digest of the text."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def generate_uuid(_text: str = "") -> str:
    """Generates a random UUID v4."""
    return str(uuid.uuid4())


def generate_uuid_output(current_output: str = "") -> str:
    """Appends a UUID v4 if current_output only contains UUIDs, otherwise returns a fresh UUID v4."""
    new_uuid = generate_uuid()
    stripped = current_output.strip()
    if stripped:
        lines = stripped.splitlines()
        if all(_UUID_PATTERN.match(line.strip()) for line in lines):
            return "\n".join(line.strip() for line in lines) + "\n" + new_uuid
    return new_uuid

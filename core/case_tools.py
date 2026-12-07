# core/case_tools.py

import re


def to_uppercase(text: str) -> str:
    return text.upper()

def to_lowercase(text: str) -> str:
    return text.lower()

def to_title_case(text: str) -> str:
    return text.title()

def to_sentence_case(text: str) -> str:
    return text.capitalize()

def invert_case(text: str) -> str:
    return text.swapcase()

def _split_words(line: str) -> list:
    spaced = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", line)
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", spaced)
    return [word for word in re.split(r"[\W_]+", spaced) if word]

def _convert_lines(text: str, converter) -> str:
    lines = text.splitlines(keepends=True)
    converted = []
    for line in lines:
        if line.endswith("\r\n"):
            content, ending = line[:-2], "\r\n"
        elif line.endswith(("\n", "\r")):
            content, ending = line[:-1], line[-1]
        else:
            content, ending = line, ""

        words = _split_words(content)
        converted.append((converter(words) if words else "") + ending)
    return "".join(converted)

def to_camel_case(text: str) -> str:
    return _convert_lines(
        text,
        lambda words: words[0].lower()
        + "".join(word.capitalize() for word in words[1:]),
    )

def to_pascal_case(text: str) -> str:
    return _convert_lines(
        text,
        lambda words: "".join(word.capitalize() for word in words),
    )


def to_snake_case(text: str) -> str:
    return _convert_lines(
        text,
        lambda words: "_".join(word.lower() for word in words),
    )

def to_kebab_case(text: str) -> str:
    return _convert_lines(
        text,
        lambda words: "-".join(word.lower() for word in words),
    )

def to_constant_case(text: str) -> str:
    return _convert_lines(
        text,
        lambda words: "_".join(word.upper() for word in words),
    )

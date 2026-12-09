"""Cross-platform command argument splitter and safe display joiner."""
from __future__ import annotations

import shlex


def split_command_args(command_line: str, posix: bool = True) -> list[str]:
    cleaned = command_line.strip()
    if not cleaned:
        return []
    return shlex.split(cleaned, posix=posix)


def redact_flag_values(tokens: list[str], secret_flags: set[str] | None = None) -> list[str]:
    flags = secret_flags or {"--token", "--api-key", "--password", "-p"}
    out: list[str] = []
    mask_next = False
    for tok in tokens:
        if mask_next:
            out.append("***")
            mask_next = False
            continue
        if tok in flags:
            out.append(tok)
            mask_next = True
        elif any(tok.startswith(f + "=") for f in flags):
            k, _ = tok.split("=", 1)
            out.append(f"{k}=***")
        else:
            out.append(tok)
    return out

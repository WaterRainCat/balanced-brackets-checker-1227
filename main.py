"""Balanced brackets checker.

Reads the single ``<id>.in`` file from the input directory and writes
``<id>.out`` to the output directory: one lowercase ``true`` or ``false``
per input line, each followed by an LF.

Only the six ASCII bracket bytes ``( ) [ ] { }`` count; every other byte
(including quotes, backslashes, angle brackets, wide brackets, a BOM and
NUL bytes) is ignored.  A line ends at an LF and nowhere else, so empty
lines anywhere -- first, last, or between others -- each get their own
verdict, and characters such as VT, FF, U+0085, U+2028 and U+2029 stay
inside their line.  Working on raw bytes makes all of that automatic:
none of those characters contains a bracket byte or an LF byte.

A line is balanced when every opener is closed later on the same line by
the matching kind, in reverse order of opening.  A line with no brackets
at all (the empty line included) is balanced.
"""

import os

# Every byte except the six brackets and LF is deleted before checking.
# bytes.translate does this in C, so even a 12 MB file of prose is cheap,
# and afterwards each line holds only the brackets that decide it.
_KEEP = b"()[]{}" + b"\n"
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# For a closer byte, the opener byte it must match; 0 for every other
# byte (openers included, since the filtered lines hold nothing else).
_MATCHES = [0] * 256
_MATCHES[41] = 40  # ) matches (
_MATCHES[93] = 91  # ] matches [
_MATCHES[125] = 123  # } matches {


def is_balanced(brackets):
    """True when the bracket bytes of one line nest properly."""
    if len(brackets) % 2:
        return False
    stack = bytearray()
    push = stack.append
    pop = stack.pop
    matches = _MATCHES
    for byte in brackets:
        opener = matches[byte]
        if not opener:
            push(byte)
        elif stack and stack[-1] == opener:
            pop()
        else:
            # A closer with nothing open, or kinds crossing like ([)].
            return False
    return not stack


def solve(data):
    """Return the output bytes for one whole input file."""
    if not data:
        return b""
    filtered = data.translate(None, _DELETE)
    lines = filtered.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; it does not start another.
        lines.pop()
    out = []
    append = out.append
    # The many-line tests repeat short bracket patterns heavily, so cache
    # verdicts for short lines only.  The cap keeps the cache bounded on
    # inputs of all-distinct lines; long lines are checked directly and
    # never hashed into the cache.
    cache = {b"": b"true\n"}
    for line in lines:
        if len(line) <= 32:
            verdict = cache.get(line)
            if verdict is None:
                verdict = b"true\n" if is_balanced(line) else b"false\n"
                if len(cache) < 65536:
                    cache[line] = verdict
            append(verdict)
        else:
            append(b"true\n" if is_balanced(line) else b"false\n")
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Only regular files can be the input; a directory (or other special
    # entry) that happens to end in .in must not be picked and then fail
    # to open.  The brief promises exactly one <id>.in file.
    entries = [
        name
        for name in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, name))
    ]
    names = sorted(name for name in entries if name.endswith(".in"))
    if not names:
        names = sorted(entries)
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, stem + ".out")
    with open(output_path, "wb") as handle:
        handle.write(solve(data))
    # The grader reads the answer as another user; keep it world-readable
    # whatever umask the run started with.  Best effort only: the answer
    # is already written, so a filesystem that refuses chmod must not
    # turn a correct run into a non-zero exit.
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

import os

# Balanced brackets checker: for each input line, say whether the six
# bracket characters ()[]{} in it are balanced and properly nested.
# Every other character is ignored entirely. Lines end at LF only.

KEEP = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in KEEP)
OPENERS = b"([{"
MATCH = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {


def balanced(line):
    brackets = line.translate(None, DELETE)
    if len(brackets) % 2:
        return False
    if not brackets:
        return True
    stack = []
    push = stack.append
    pop = stack.pop
    for ch in brackets:
        if ch in OPENERS:
            push(ch)
        elif stack and stack[-1] == MATCH[ch]:
            pop()
        else:
            return False
    return not stack


def main():
    in_dir = (os.environ.get("MAKEFUN_INPUT_DIR") or "").strip() or "/input"
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()  # the LF ending the last line starts no new line
        out = b"".join(
            b"true\n" if balanced(line) else b"false\n" for line in lines
        )
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(out)


if __name__ == "__main__":
    main()

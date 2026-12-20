# First-to-Pass Even-Square Sum entry.
# Reads the single /input/<id>.in file (or $MAKEFUN_INPUT_DIR) and writes
# the sum of squares of the even integers to the matching /output/<id>.out.
# Exact Python integers throughout: inputs may hold 1,000-digit values,
# so no float or fixed-width arithmetic is ever used.
import os


def paths():
    # Locate the one input file and its matching output path.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    return os.path.join(in_dir, name), os.path.join(out_dir, name[:-3] + ".out")


def solve(data):
    # Variant B: parity from the last digit byte, so odd tokens (including
    # 1,000-digit ones) are never converted; only evens go through int().
    total = 0
    for tok in data.split():
        if tok[-1] & 1 == 0:
            x = int(tok)
            total += x * x
    return total


def main():
    src, dst = paths()
    with open(src, "rb") as fh:
        data = fh.read()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w") as fh:
        fh.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()

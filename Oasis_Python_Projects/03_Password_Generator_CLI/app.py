import argparse
import math
import secrets
import string
import sys
try:
    import pyperclip
except Exception:
    pyperclip = None

def build_charset(use_lower, use_upper, use_digits, use_symbols):
    charset = ""
    if use_lower: charset += string.ascii_lowercase
    if use_upper: charset += string.ascii_uppercase
    if use_digits: charset += string.digits
    if use_symbols: charset += string.punctuation
    if not charset:
        raise ValueError("No character classes selected.")
    return charset

def entropy(bits_per_char, length):
    return bits_per_char * length

def main(argv=None):
    p = argparse.ArgumentParser(description="Strong Password Generator")
    p.add_argument("--length", type=int, default=16)
    p.add_argument("--lower", action="store_true", help="include lowercase")
    p.add_argument("--upper", action="store_true", help="include uppercase")
    p.add_argument("--digits", action="store_true", help="include digits")
    p.add_argument("--symbols", action="store_true", help="include punctuation")
    p.add_argument("--copy", action="store_true", help="copy to clipboard if possible")
    args = p.parse_args(argv)

    # Default to all classes if none specified
    if not any([args.lower, args.upper, args.digits, args.symbols]):
        args.lower = args.upper = args.digits = args.symbols = True

    if args.length < 8:
        print("Warning: length < 8 may be weak.", file=sys.stderr)

    charset = build_charset(args.lower, args.upper, args.digits, args.symbols)
    pw = "".join(secrets.choice(charset) for _ in range(args.length))
    bits_per_char = math.log2(len(charset))
    H = entropy(bits_per_char, args.length)

    print(f"Password: {pw}")
    print(f"Entropy ~ {H:.1f} bits (charset={len(charset)})")

    if args.copy and pyperclip:
        pyperclip.copy(pw)
        print("Copied to clipboard.")
    elif args.copy:
        print("pyperclip not available; skipping clipboard.")

if __name__ == "__main__":
    main()

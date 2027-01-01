#!/usr/bin/env python3
"""Gate 4: Verify embedded IKCFG (/proc/config.gz) inside Image leaks 0 custom symbols or comments."""
import gzip
import re
import sys

BANNED_PATTERN = re.compile(
    r"(?<![a-z])ksu(?![a-z])"
    r"|kernelsu|bakasu|sukisu|4ksu"
    r"|susfs"
    r"|simonpunk"
    r"|baseband"
    r"|(?<![a-z])bbg(?![a-z])"
    r"|bbr3"
    r"|(?<![a-z])adios(?![a-z])"
    r"|ntsync",
    re.IGNORECASE,
)

EXPECTED_STOCK_LSM = (
    'CONFIG_LSM="landlock,lockdown,yama,loadpin,safesetid,selinux,'
    'smack,tomoyo,apparmor,ipe,bpf"'
)


def check_ikcfg_text(cfg: str) -> None:
    leaked = [
        (lineno, line)
        for lineno, line in enumerate(cfg.splitlines(), 1)
        if BANNED_PATTERN.search(line)
    ]
    if leaked:
        preview = "\n".join(f"  L{n}: {l}" for n, l in leaked[:25])
        sys.exit(
            f"ERROR: IKCFG Stealth Gate FAILED! Leaked {len(leaked)} lines:\n{preview}"
        )
    if 'CONFIG_DEFAULT_TCP_CONG="cubic"' not in cfg:
        sys.exit('ERROR: Expected spoofed CONFIG_DEFAULT_TCP_CONG="cubic" in IKCFG')
    if EXPECTED_STOCK_LSM not in cfg:
        lsm_lines = [l for l in cfg.splitlines() if l.startswith("CONFIG_LSM=")]
        sys.exit(
            f"ERROR: CONFIG_LSM in IKCFG does not match stock OnePlus 15!\n"
            f"  Expected: {EXPECTED_STOCK_LSM}\n"
            f"  Actual:   {lsm_lines}"
        )


def main() -> None:
    path = sys.argv[1]
    data = open(path, "rb").read()
    if b"IKCFG_ST" in data:
        st = data.index(b"IKCFG_ST") + 8
        ed = data.index(b"IKCFG_ED", st)
        cfg = gzip.decompress(data[st:ed]).decode("utf-8", errors="replace")
    elif len(sys.argv) >= 3 and sys.argv[2] == "--text":
        cfg = data.decode("utf-8", errors="replace")
    else:
        sys.exit(f"ERROR: IKCFG_ST marker not found in {path}")

    check_ikcfg_text(cfg)
    print(
        "[+] Gate 4 (IKCFG Stealth Gate) PASSED: 0 leaked lines & exact stock CONFIG_LSM in /proc/config.gz!"
    )


if __name__ == "__main__":
    main()

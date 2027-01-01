#!/usr/bin/env python3
"""Gate 2: Verify 0-CRC-Drift against real OPlus 6.12-GEN6 KMI symbol CRCs (4,947 symbols)."""
import sys


def load_symvers(path: str) -> dict[str, int]:
    syms: dict[str, int] = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[0].startswith("0x"):
                syms[parts[1]] = int(parts[0], 16)
    return syms


def load_baseline(path: str) -> list[tuple[str, int, str]]:
    rows: list[tuple[str, int, str]] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2:
                crc = int(parts[0], 16)
                sym = parts[1]
                mod = parts[4] if len(parts) >= 5 else "-"
                rows.append((sym, crc, mod))
    return rows


def main() -> None:
    if len(sys.argv) < 4:
        sys.exit("Usage: verify_kmi_gen6.py <Module.symvers> <OPlus-6.12-GEN6.tsv> <out-abi-gate.txt>")

    symvers = load_symvers(sys.argv[1])
    baseline = load_baseline(sys.argv[2])
    out_path = sys.argv[3]

    missing: list[tuple[str, int, str]] = []
    drifted: list[tuple[str, int, int, str]] = []
    matched = 0

    for sym, stock_crc, mod in baseline:
        if sym not in symvers:
            missing.append((sym, stock_crc, mod))
        elif symvers[sym] != stock_crc:
            drifted.append((sym, symvers[sym], stock_crc, mod))
        else:
            matched += 1

    lines = [
        "OnePlus 15 (CPH2745 / SM8850) 6.12.69-android16-6 ABI Gate",
        f"Baseline symbols (OPlus-6.12-GEN6.tsv): {len(baseline)}",
        f"Matched exact CRC:                      {matched}",
        f"Missing symbols:                        {len(missing)}",
        f"CRC drifted:                            {len(drifted)}",
    ]
    if missing:
        lines.append("\nMissing symbols (first 30):")
        for sym, sc, mod in missing[:30]:
            lines.append(f"  {sym}  stock=0x{sc:08x}  used_by={mod}")
    if drifted:
        lines.append("\nDrifted symbols (first 30):")
        for sym, oc, sc, mod in drifted[:30]:
            lines.append(f"  {sym}  ours=0x{oc:08x}  stock=0x{sc:08x}  used_by={mod}")

    report = "\n".join(lines) + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(report)

    if missing or drifted:
        sys.exit(
            f"ERROR: ABI GATE FAILED! missing={len(missing)}, drifted={len(drifted)}. "
            "Refusing to ship unsafe kernel for 691 OPlus/QCOM modules."
        )
    print(f"[+] Gate 2 (0-CRC ABI Gate) PASSED: {matched}/{len(baseline)} OPlus 6.12-GEN6 symbols match verbatim!")


if __name__ == "__main__":
    main()

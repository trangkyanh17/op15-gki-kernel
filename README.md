# OnePlus 15 (`CPH2745` / `OP611FL1`, SM8850 `canoe`) — Full-Topping GKI `6.12.69-android16-6` Kernel

Custom GKI kernel built from exact stock AOSP `android16-6.12` commit `5fd39602326ec050bf53ae07528e1fe1ecefb531` (`6.12.69-android16-6`, `KMI_GENERATION=6`, Android Clang `r536225` 19.0.1, Rust `1.82.0`, `CONFIG_LTO_NONE=y`, strict `CFI_CLANG=y`), tailored for **OxygenOS 17 (Android 17)** and **`1vivy/gbl-chainload` Mode 1 (EFISP fake-lock)**.

## Stack & Features
- **Root:** `Baka-SU/BakaSU` (`main`, built-in `CONFIG_KSU_SUSFS=y`, `CONFIG_KSU_MULTI_MANAGER_SUPPORT=y`, Android 17 `zygote_next` support)
- **Stealth:** `simonpunk/susfs4ksu` (`gki-android16-6.12` @ `6f9e0f80`, v2.4.0) + Dual-SID inline `avc_spoof` (`u:r:ksu:s0` & `u:r:su:s0`) + POSIX `clean_config.sed` IKCFG sanitizer + `/proc/net/unix` filter (`/dev/socket/adbd`, `@jdwp-control`, `/data/adb/*`) + `unicode_bypass_fix_6.1+`
- **Partition Guard:** `vc-teahouse/Baseband-guard` (`CONFIG_BBG=y`, `CONFIG_BBG_BLOCK_BOOT=n`, `CONFIG_BBG_BLOCK_RECOVERY=n` — protects `efisp`/`abl`/`oplusreserve1`/`modem` while allowing `boot` updates)
- **Networking:** 0-struct-change `BBRv3` (Bouteillepleine v8 + per-socket ctx ownership) + `FQ`/`FQ_CODEL`/`CAKE`/`FQ_PIE` + `TFO=3` + `tcp_slow_start_after_idle=0` + `IP_SET` + `TTL/HL`
- **Storage:** `ADIOS v4.0.0-rc1` (benchmarked −43% cold app launch under background write load on OnePlus 15 UFS 4.1)
- **Gaming & FS:** Full `NTSync` (6.14 backport) + `JOYDEV` + `XPAD_FF` + `NTFS3` + `ISO9660` + `UDF`
- **Security & Micro-Opts:** 0-header-change `6.12` CVE backports + Sultan's `kernfs_stackbuf_6.12`, `clear_page_16bytes_align`, `avoid_extra_s2idle_wake_attempts` + optional `-mcpu=oryon-1`
- **Packaging:** `AnyKernel3` with **`PATCH_VBMETA_FLAG=0`** (`boot` partition only — safe for `gbl-chainload` Mode 1)

## 4 Mandatory CI Gates
1. **Gate 1 (`.config Safety`):** Enforces OnePlus 15 invariants (`CONFIG_ZRAM=m`, `CONFIG_ZSMALLOC=m`, `CONFIG_KASAN=y`, `CONFIG_MEM_ALLOC_PROFILING=y`, `CONFIG_CFI_CLANG=y`, `CONFIG_CFI_PERMISSIVE=n`, `CONFIG_GENDWARFKSYMS=y`, `CONFIG_BBG_BLOCK_BOOT=n`, `CONFIG_KPM=n`).
2. **Gate 2 (`0-CRC ABI Gate`):** Verifies **4,947 / 4,947** real OPlus `6.12-GEN6` KMI symbol CRCs (`kmi/OPlus-6.12-GEN6.tsv`) with **0 missing & 0 CRC drift**.
3. **Gate 3 (`Branding Gate`):** Verifies `6.12.69-android16-6-PrixAndButLup-trangkyanh17-4k (PrixAndButLup@trangkyanh17)`.
4. **Gate 4 (`IKCFG Stealth Gate`):** Verifies `0` leaked custom symbols/comments and exact stock `CONFIG_LSM` inside embedded `/proc/config.gz`.

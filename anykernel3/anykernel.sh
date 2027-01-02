### AnyKernel3 Ramdisk Mod Script
## osm0sis @ xda-developers
## Configured for OnePlus 15 (CPH2745 / OP611FL1, SM8850) with gbl-chainload Mode 1 safety

### AnyKernel setup
# global properties
properties() { '
kernel.string=OnePlus 15 (6.12.69-PrixAndButLup-trangkyanh17) — v3.0 Stock-BTF + Full-Topping
do.devicecheck=0
do.modules=0
do.systemless=1
do.cleanup=1
do.cleanuponabort=0
device.name1=OP611FL1
device.name2=CPH2745
device.name3=CPH2745IN
supported.versions=16-17
supported.patchlevels=
'; } # end properties

### AnyKernel install
# boot shell variables
BLOCK=boot;
IS_SLOT_DEVICE=1;
RAMDISK_COMPRESSION=auto;
# CRITICAL for gbl-chainload Mode 1 (EFISP fake-lock): NEVER touch vbmeta!
PATCH_VBMETA_FLAG=0;

# import functions/variables and setup patching - see for reference (DO NOT REMOVE)
. tools/ak3-core.sh;

# boot install (kernel-only swap; preserves stock ramdisk & vbmeta)
split_boot;
flash_boot;
## end boot install

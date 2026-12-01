# Post-setup script: links with the Pico SDK 2.3 linker scripts.
#
# The proton builder points the linker at
#   src/rp2_common/pico_crt0/<mcu>/memmap_default.ld
# which SDK 2.3 removed. In 2.3, memmap_default.ld lives in
# src/<mcu>/pico_platform/ and is assembled from INCLUDE fragments, so
# this script does what the SDK's CMake (pico_standard_link) does:
#   - use the new memmap_default.ld
#   - add the fragment folders to the linker search path (-L)
#   - load default_locations.ld first (RAM/scratch defaults)
#   - generate pico_psram_region.ld (no PSRAM: length 0)
# The builder already generates pico_flash_region.ld in the same folder.
# This does nothing on older SDKs that still have the old script.
Import("env")  # noqa: F821
import os
from os.path import join

fw = env.PioPlatform().get_package_dir("framework-picosdk")  # noqa: F821
mcu = env.BoardConfig().get("build.mcu")  # noqa: F821
platform_dir = join(fw, "src", mcu, "pico_platform")
new_script = join(platform_dir, "memmap_default.ld")
old_script = join(fw, "src", "rp2_common", "pico_crt0", mcu, "memmap_default.ld")

if not os.path.exists(old_script) and os.path.exists(new_script):
    genned_dir = join(env.subst("$PROJECT_BUILD_DIR"), env.subst("$PIOENV"), "generated")  # noqa: F821
    os.makedirs(genned_dir, exist_ok=True)
    with open(join(genned_dir, "pico_psram_region.ld"), "w") as f:
        f.write("PSRAM(rwx) : ORIGIN = 0x11000000, LENGTH = 0\n")

    env.Replace(LDSCRIPT_PATH=new_script)  # noqa: F821
    # PlatformIO has already expanded the old path into LINKFLAGS by the time
    # post scripts run, so rewrite it there too.
    env.Replace(LINKFLAGS=[  # noqa: F821
        f.replace(old_script, new_script) if isinstance(f, str) else f
        for f in env["LINKFLAGS"]  # noqa: F821
    ])
    env.Append(  # noqa: F821
        LIBPATH=[
            genned_dir,
            join(platform_dir, "script_include"),
            join(fw, "src", "rp2_common", "pico_standard_link", "script_include"),
        ],
        LINKFLAGS=[
            "-Wl,--script=" + join(platform_dir, "script_include", "default_locations.ld"),
        ],
    )

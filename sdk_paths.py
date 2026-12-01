# Pre-build script: patches gaps between the proton picosdk builder and
# Pico SDK 2.3.1. Runs before every build; both fixes are no-ops once done.
Import("env")  # noqa: F821
import os
from os.path import join

fw = env.PioPlatform().get_package_dir("framework-picosdk")  # noqa: F821

# 1. hardware_flash includes "hardware/xip_cache.h", but the builder only
#    compiles hardware_xip_cache and never puts its include/ folder on the path.
env.Append(CPPPATH=[  # noqa: F821
    join(fw, "src", "rp2_common", "hardware_xip_cache", "include"),
])

# 2. The builder runs src/rp2350/boot_stage2/pad_checksum with "-s 0xffffffff".
#    SDK 2.3 renamed that script to "pad" and dropped -s, so create a
#    pad_checksum wrapper that strips -s and runs pad.
_boot2 = join(fw, "src", "rp2350", "boot_stage2")
_shim = join(_boot2, "pad_checksum")
if not os.path.exists(_shim) and os.path.exists(join(_boot2, "pad")):
    with open(_shim, "w") as f:
        f.write(
            "#!/usr/bin/env python3\n"
            "# Created by the PiPod sdk_paths.py: SDK 2.3 renamed this script\n"
            "# to 'pad' and removed its -s option.\n"
            "import os, runpy, sys\n"
            "args, it = [], iter(sys.argv[1:])\n"
            "for a in it:\n"
            "    if a == '-s':\n"
            "        next(it, None)\n"
            "    elif not a.startswith('-s'):\n"
            "        args.append(a)\n"
            "pad = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pad')\n"
            "sys.argv = [pad] + args\n"
            "runpy.run_path(pad, run_name='__main__')\n"
        )

# PlatformIO pre-build script: reads .env and injects its keys as C/C++ string macros.
import os

Import("env")

ENV_FILE = os.path.join(env.subst("$PROJECT_DIR"), ".env")
KEYS = ("APP_KEY", "APP_SECRET", "DEVICE_ID")

if not os.path.isfile(ENV_FILE):
    print("[load_env] .env not found - using placeholder credentials from main.cpp")
else:
    values = {}
    with open(ENV_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")

    for key in KEYS:
        if values.get(key):
            # Prefixed so the global define can't collide with identifiers inside libraries
            env.Append(CPPDEFINES=[("SINRIC_" + key, env.StringifyMacro(values[key]))])
            print("[load_env] %s injected from .env" % key)
        else:
            print("[load_env] %s missing in .env - using placeholder" % key)

# Lab Exercise: Cloud-to-Edge IoT Provisioning & Remote Asset Control
**Course:** IoT for Business (MBA)  
**Hardware:** M5Stack Stick S3 (`ESP32-S3-PICO-1-N8R8`)  
**Cloud Platform:** Sinric Pro (Custom Device / Elements)  

---

## Demo Video
* **Student Name:** `Karrthini Raju`
* **Video Link:** `https://drive.google.com/file/d/18Xti8GUu6MGLdx6l1nsUtghr-I1aY9WK/view?usp=sharing`

---

## Overview

A cloud-connected display controller on the M5Stack Stick S3 that:
* Provisions Wi-Fi through a **SoftAP captive portal** (`M5StickS3-Setup` → `http://192.168.4.1`) instead of hardcoded credentials.
* Turns the screen **ON/OFF** and adjusts **brightness** remotely via **Sinric Pro Elements** (Power, Toggle, Range).
* Syncs physical **BtnA** presses back to the Sinric Pro dashboard in real time.

## Project Structure

```text
├── include/
│   └── mbedtls_hmac_shim.h   # mbedTLS 4.0 HMAC compatibility header for SinricPro
├── src/
│   └── main.cpp              # SoftAP + SinricPro Elements + M5Unified LCD firmware
├── platformio.ini            # PlatformIO build & board configuration
├── README.md                 # Lab instructions & video demo submission link
└── REFLECTION.md             # MBA strategic business analysis answers
```

## Build & Flash

1. Copy `.env.example` to `.env` and fill in your Sinric Pro `APP_KEY`, `APP_SECRET`, and `DEVICE_ID`.
   `scripts/load_env.py` injects them at build time, so `src/main.cpp` keeps placeholders and `.env` is git-ignored.
2. Run:
   ```bash
   pio run -e m5stack-s3 -t upload -t monitor
   ```
3. If the screen stays blank after upload, single-click the side power/reset button once.

## Usage

* **First boot:** screen turns navy (`Wi-Fi Setup`). Connect to `M5StickS3-Setup`, open `192.168.4.1`, pick a **2.4 GHz** network, and save.
* **Reset Wi-Fi:** hold **BtnA** while powering on until `Resetting Wi-Fi settings...` appears.
* **Online:** LCD shows green `Sinric: ONLINE`, SSID, IP, and brightness.
* **Cloud control:** Power/Toggle turns the screen on/off; the Range slider (0–100) sets brightness.
* **Local control:** press **BtnA** to toggle the screen; the Sinric Pro dashboard updates automatically.

## Security Note

Live Sinric Pro credentials are **not** committed to this repository. They live in a local, git-ignored `.env` file; `src/main.cpp` contains placeholder values only.

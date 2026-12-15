<p align="center">
  <img src="./assets/icon.svg" width="128" alt="PS5 Nexus Mirrors" />
</p>
<h1 align="center">PS5 Nexus Mirrors</h1>
<p align="center">
  Standalone 100% offline PS5 payload download catalog and starter pack &mdash; keeping your console disconnected and safe from accidental firmware updates.<br>
  Created by <b><a href="https://github.com/Edigax">Edigax</a></b>.
</p>

> [!WARNING]
> **Testing Disclaimer:** Please test carefully before relying on new builds on your console. Jailbreak payloads interact directly with low-level PS5 kernel and system services and may cause **system instability, unexpected reboots, or kernel panics**.

<p align="center">
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest"><img src="https://img.shields.io/badge/Release-v1.0.0-53EAFD?style=flat-square" alt="Latest Release" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/actions"><img src="https://img.shields.io/github/actions/workflow/status/Edigax/PS5-Nexus-Mirrors/update_mirror.yml?style=flat-square" alt="Mirror Sync" /></a>
</p>

<p align="center">
  <b>Catalog Preview</b><br>
  <img src="./.github/media/preview.png" width="760" alt="PS5 Nexus Mirrors Preview" />
</p>

## Why PS5 Nexus Mirrors?

**PS5 Nexus Mirrors** keeps all essential PS5 homebrew payloads in one offline-ready download archive so your console never needs internet access:

- **100% offline console workflow.** Download the starter archive or individual payloads on your PC/phone, keep your PS5 completely offline to block Sony firmware updates, and transfer files via USB or FTP.
- **Standalone download catalog (no Manager cloud sync).** Completely independent from [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager), which stays strictly offline without any remote mirror or source fetching.
- **15 essential payloads only.** Curates verified HEN, FPKG, backup mounters, loaders, file servers, save tools, and kernel debuggers with rapid upstream release tracking and zero bloat.
- **One-click starter bundle.** Publishes `ps5-nexus-mirrors-pack-v1.0.0.zip` ready for USB (`/mnt/usb0/nexus_autoloader/`) or internal (`/data/nexus_autoloader/`) setup.

---

## Setup Instructions

### Starter Bundle (`ps5-nexus-mirrors-pack-v1.0.0.zip`)

1. Download [`ps5-nexus-mirrors-pack-v1.0.0.zip`](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-mirrors-pack-v1.0.0.zip) from the [`v1.0.0` release](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest).
2. Extract `nexus_autoloader/` to a USB drive (`/mnt/usb0/nexus_autoloader/`) or internal storage (`/data/nexus_autoloader/`, or copy `.elf`/`.bin` payloads to `/data/nexusmgr/`).
3. Edit `autoload.txt` if using **PS5 Nexus Loader** or launch payloads manually from **PS5 Nexus Manager**.

---

## How to Use

- Download individual `.elf` / `.bin` payloads from the table below on another device, or download `ps5-nexus-mirrors-pack-v1.0.0.zip` once to get all core starter payloads together.
- Transfer payloads to your jailbroken PS5 over USB or local Wi-Fi **without connecting your PS5 to the internet**.

### Available Essential Payloads

<!-- PAYLOADS_START -->
| Payload | Version | Description | Last Updated | Source | Download |
| --- | --- | --- | --- | --- | --- |
| **ps5upload** | `v13.1.38` | Fast, reliable transfers from your computer to your PS5 (requires PC app) | `2026-12-14` | [Source](https://github.com/phantomptr/ps5upload/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5upload_v13.1.38.elf) |
| **onionHEN** | `v1.0.0-beta8` | A homebrew enabler and Toolbox for jailbroken PS5 consoles, built on etaHEN | `2026-12-14` | [Source](https://github.com/aydencharles/onionHEN/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/onionHEN_v1.0.0-beta8.elf) |
| **ps5-web-file-manager** | `v1.16` | A file manager for PS5 with a web UI | `2026-12-09` | [Source](https://github.com/owendswang/ps5-web-file-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-web-file-manager_v1.16.elf) |
| **kstuff-ng** | `v1.04` | Next-generation kstuff with FPKG support (FW 1.00-13.60) | `2026-12-04` | [Source](https://github.com/EchoStretch/kstuff-ng/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/kstuff-ng_v1.04.elf) |
| **garlic-savemgr** | `v2.0.4` | PS5 save decrypt/encrypt/browse with embedded web UI. | `2026-12-04` | [Source](https://github.com/earthonion/garlic-savemgr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/garlic-savemgr_v2.0.4.elf) |
| **ps5debug-NG** | `1.3.3` | PS5 debugger payload - userland TCP wire-protocol server hosted inside SceShellCore. | `2026-11-29` | [Source](https://github.com/Pharaoh2k/ps5debug-NG/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5debug-NG_1.3.3.elf) |
| **elfldr** | `v0.28` | An ELF loader for jailbroken PS5s that accepts payloads on port 9021 | `2026-11-19` | [Source](https://github.com/ps5-payload-dev/elfldr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/elfldr_v0.28.elf) |
| **ftpsrv** | `v0.22` | A simple FTP server that accepts connections on port 2121 | `2026-11-08` | [Source](https://github.com/ps5-payload-dev/ftpsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ftpsrv_v0.22.elf) |
| **ShadowMountPlus** | `1.7beta12` | A fully automated, background 'Auto-Mounter' payload for Jailbroken PlayStation 5 consoles. | `2026-11-08` | [Source](https://github.com/drakmor/ShadowMountPlus/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ShadowMountPlus_1.7beta12.elf) |
| **PKG-Manager** | `v1.5.1` | Browse and install PKGs from USB, disc, or SMB shares directly on your PS5 | `2026-10-10` | [Source](https://github.com/itsPLK/ps5-pkg-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/PKG-Manager_v1.5.1.elf) |
| **ps5-app-dumper** | `v2.10` | A small utility to dump PS5 application files from the console's pfsmnt to a connected USB storage device. | `2026-10-03` | [Source](https://github.com/EchoStretch/ps5-app-dumper/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-app-dumper_v2.10.elf) |
| **kstuff-lite** | `v1.11` | Lite version of kstuff | `2026-09-20` | [Source](https://github.com/EchoStretch/kstuff-lite/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/kstuff-lite_v1.11.elf) |
| **websrv** | `v0.34` | A simple web server that accepts connections on port 8080 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/websrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/websrv_v0.34.elf) |
| **klogsrv** | `v0.9` | A simple socket server that redirects /dev/klog to sockets connected on port 3232 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/klogsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/klogsrv_v0.9.elf) |
| **etaHEN** | `2.5B` | AIO HEN payload | `2025-12-25` | [Source](https://github.com/etaHEN/etaHEN/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/etaHEN_2.5B.bin) |
<!-- PAYLOADS_END -->

---

## PS5 Nexus Ecosystem

| Project | Role | Supported FW | Latest Release |
| :--- | :--- | :--- | :--- |
| **[PS5-Nexus](https://github.com/Edigax/PS5-Nexus)** | Central hub &amp; 100% offline setup guides | `3.00 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus/releases/latest) |
| **[PS5-Nexus-WebKit](https://github.com/Edigax/PS5-Nexus-WebKit)** | Offline WebKit tile installer + Wobkot Relapse &amp; PC setup host | `3.00 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus-WebKit/releases/latest) |
| **[PS5-Nexus-Y2JB](https://github.com/Edigax/PS5-Nexus-Y2JB)** | Offline YouTube (`download0.dat` &amp; `y2jb_update.zip`) entrypoint | `4.03 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus-Y2JB/releases/latest) |
| **[PS5-Nexus-Loader](https://github.com/Edigax/PS5-Nexus-Loader)** | Unified native ELF autoloader + embedded offline Manager fallback | `All` | [Releases](https://github.com/Edigax/PS5-Nexus-Loader/releases/latest) |
| **[PS5-Nexus-Manager](https://github.com/Edigax/PS5-Nexus-Manager)** | Standalone 100% offline payload manager | `All` | [Releases](https://github.com/Edigax/PS5-Nexus-Manager/releases/latest) |

---

## For Developers

```bash
python3 -m unittest discover -s tests -v
python3 update_payloads.py --dry-run
```

Catalog metadata files:
- `payloads_v2.json` / `payloads.json` &mdash; Curated payload tracking manifests for automated mirror releases.

---

## Credits

Code references and foundational tooling used by this project:

- **[itsPLK](https://github.com/itsPLK)** &mdash; [ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror) catalog sync &amp; mirror workflow architecture
- **Payload Maintainers** &mdash; Open-source developers behind `etaHEN`, `kstuff-ng`, `kstuff-lite`, `onionHEN`, `ShadowMountPlus`, `PKG-Manager`, `ps5-app-dumper`, `elfldr`, `ftpsrv`, `websrv`, `ps5upload`, `ps5-web-file-manager`, `garlic-savemgr`, `ps5debug-NG`, and `klogsrv`
- **[Edigax](https://github.com/Edigax)** &mdash; **PS5 Nexus Mirrors** offline starter bundle curation &amp; release integration

---

## Disclaimer

This project is provided as-is for research and educational use only. Use at your own risk.

## License

Licensed under the repository open-source license terms. Please open an issue in [Issues](https://github.com/Edigax/PS5-Nexus-Mirrors/issues/new) for broken links or payload suggestions.

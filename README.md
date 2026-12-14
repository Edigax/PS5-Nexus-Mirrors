<p align="center">
  <img src="./assets/icon.svg" width="128" alt="PS5 Nexus Mirrors" />
</p>
<h1 align="center">PS5 Nexus Mirrors</h1>
<p align="center">
  Curated, verified essential PS5 payloads feed and starter bundle.<br>
  Color palette <b>#041016 / #53EAFD</b> &bull; Created by <b><a href="https://github.com/Edigax">Edigax</a></b>.
</p>

> [!WARNING]
> **Beta / Pre-release Notice:** This project is in **Beta**. Jailbreak payloads interact directly with low-level PS5 kernel and system services and may cause **system instability, unexpected reboots, or kernel panics**. Always keep backups and expect occasional reboots during testing.

<p align="center">
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/releases"><img src="https://img.shields.io/badge/Pre--release-ps5--nexus--mirrors--v1.0.1-53EAFD?style=flat-square" alt="Pre-release" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/actions"><img src="https://img.shields.io/github/actions/workflow/status/Edigax/PS5-Nexus-Mirrors/update_mirror.yml?style=flat-square" alt="Mirror Sync" /></a>
</p>

<p align="center">
  <b>Catalog Preview</b><br>
  <img src="./.github/media/preview.png" width="760" alt="PS5 Nexus Mirrors Preview" />
</p>

## Why PS5 Nexus Mirrors?

**PS5 Nexus Mirrors** serves as the official payload feed for [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager) and [**PS5 Nexus Loader**](https://github.com/Edigax/PS5-Nexus-Loader):

- **15 essential payloads only.** Focuses strictly on verified HEN, FPKG, backup mounters, loaders, file servers, save tools, and kernel debuggers with zero catalog clutter.
- **One-click offline starter bundle.** Publishes `ps5-nexus-mirrors-pack-v1.0.1.zip` alongside individual ELF/BIN assets for instant USB or `/data/nexus_autoloader` setup (standalone from `itsPLK`'s `ps5_autoloader`).
- **Lightweight schema &amp; icon cache.** Serves compact `payloads_v2.json` and pruned `icons.json` (`~80 KB`) optimized for PS5 memory limits.

---

## Setup Instructions

### Starter Bundle (`ps5-nexus-mirrors-pack-v1.0.1.zip`)

1. Download [`ps5-nexus-mirrors-pack-v1.0.1.zip`](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5-nexus-mirrors-pack-v1.0.1.zip) from the [`ps5-nexus-mirrors-v1.0.1` pre-release](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/tag/ps5-nexus-mirrors-v1.0.1).
2. Extract `nexus_autoloader/` to the root of a USB drive (`/mnt/usb0/nexus_autoloader/`) or internal storage (`/data/nexus_autoloader/`).
3. Edit `autoload.txt` to select which payloads launch automatically on jailbreak.

### Available Essential Payloads

<!-- PAYLOADS_START -->
| Payload | Version | Description | Last Updated | Source | Download |
| --- | --- | --- | --- | --- | --- |
| **ps5upload** | `v13.1.38` | Fast, reliable transfers from your computer to your PS5 (requires PC app) | `2026-12-14` | [Source](https://github.com/phantomptr/ps5upload/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5upload_v13.1.38.elf) |
| **onionHEN** | `v1.0.0-beta8` | A homebrew enabler and Toolbox for jailbroken PS5 consoles, built on etaHEN | `2026-12-14` | [Source](https://github.com/aydencharles/onionHEN/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/onionHEN_v1.0.0-beta8.elf) |
| **ps5-web-file-manager** | `v1.16` | A file manager for PS5 with a web UI | `2026-12-09` | [Source](https://github.com/owendswang/ps5-web-file-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5-web-file-manager_v1.16.elf) |
| **kstuff-ng** | `v1.04` | Next-generation kstuff with FPKG support (FW 1.00-13.60) | `2026-12-04` | [Source](https://github.com/EchoStretch/kstuff-ng/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/kstuff-ng_v1.04.elf) |
| **garlic-savemgr** | `v2.0.4` | PS5 save decrypt/encrypt/browse with embedded web UI. | `2026-12-04` | [Source](https://github.com/earthonion/garlic-savemgr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/garlic-savemgr_v2.0.4.elf) |
| **ps5debug-NG** | `1.3.3` | PS5 debugger payload - userland TCP wire-protocol server hosted inside SceShellCore. | `2026-11-29` | [Source](https://github.com/Pharaoh2k/ps5debug-NG/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5debug-NG_1.3.3.elf) |
| **elfldr** | `v0.28` | An ELF loader for jailbroken PS5s that accepts payloads on port 9021 | `2026-11-19` | [Source](https://github.com/ps5-payload-dev/elfldr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/elfldr_v0.28.elf) |
| **ftpsrv** | `v0.22` | A simple FTP server that accepts connections on port 2121 | `2026-11-08` | [Source](https://github.com/ps5-payload-dev/ftpsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ftpsrv_v0.22.elf) |
| **ShadowMountPlus** | `1.7beta12` | A fully automated, background 'Auto-Mounter' payload for Jailbroken PlayStation 5 consoles. | `2026-11-08` | [Source](https://github.com/drakmor/ShadowMountPlus/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ShadowMountPlus_1.7beta12.elf) |
| **PKG-Manager** | `v1.5.1` | Browse and install PKGs from USB, disc, or SMB shares directly on your PS5 | `2026-10-10` | [Source](https://github.com/itsPLK/ps5-pkg-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/PKG-Manager_v1.5.1.elf) |
| **ps5-app-dumper** | `v2.10` | A small utility to dump PS5 application files from the console's pfsmnt to a connected USB storage device. | `2026-10-03` | [Source](https://github.com/EchoStretch/ps5-app-dumper/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5-app-dumper_v2.10.elf) |
| **kstuff-lite** | `v1.11` | Lite version of kstuff | `2026-09-20` | [Source](https://github.com/EchoStretch/kstuff-lite/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/kstuff-lite_v1.11.elf) |
| **websrv** | `v0.34` | A simple web server that accepts connections on port 8080 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/websrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/websrv_v0.34.elf) |
| **klogsrv** | `v0.9` | A simple socket server that redirects /dev/klog to sockets connected on port 3232 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/klogsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/klogsrv_v0.9.elf) |
| **etaHEN** | `2.5B` | AIO HEN payload | `2025-12-25` | [Source](https://github.com/etaHEN/etaHEN/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/etaHEN_2.5B.bin) |
<!-- PAYLOADS_END -->

---

## PS5 Nexus Ecosystem

| Project | Role | Supported FW | Palette | Latest Release |
| :--- | :--- | :--- | :--- | :--- |
| **[PS5-Nexus](https://github.com/Edigax/PS5-Nexus)** | Central hub &amp; setup guides | `3.00 – 13.60` | `#041016` / `#00A4FF` | [Repo](https://github.com/Edigax/PS5-Nexus) |
| **[PS5-Nexus-WebKit](https://github.com/Edigax/PS5-Nexus-WebKit)** | Offline WebKit tile installer + Wobkot Relapse &amp; PC setup host | `3.00 – 13.60` | `#041016` / `#155DFC` | [Releases](https://github.com/Edigax/PS5-Nexus-WebKit/releases/latest) |
| **[PS5-Nexus-Y2JB](https://github.com/Edigax/PS5-Nexus-Y2JB)** | Offline YouTube (`ps5-nexus-y2jb-v1.0.0.dat` &amp; `.zip`) entrypoint | `4.03 – 13.60` | `#041016` / `#FB2C36` | [Releases](https://github.com/Edigax/PS5-Nexus-Y2JB/releases/latest) |
| **[PS5-Nexus-Loader](https://github.com/Edigax/PS5-Nexus-Loader)** | Unified native ELF loader + embedded Manager fallback | `All` | `#041016` / `#BBF451` | [Releases](https://github.com/Edigax/PS5-Nexus-Loader/releases/latest) |
| **[PS5-Nexus-Manager](https://github.com/Edigax/PS5-Nexus-Manager)** | Indigo web UI payload manager wired to `PS5-Nexus-Mirrors` | `All` | `#041016` / `#7C86FF` | [Releases](https://github.com/Edigax/PS5-Nexus-Manager/releases/latest) |

---

## For Developers

```bash
python3 -m unittest discover -s tests -v
python3 update_payloads.py --dry-run
```

Catalog schema files:
- `payloads_v2.json` &mdash; Primary catalog feed (`name: "PS5 Nexus Mirrors"`, `icons_url: "icons.json"`).
- `payloads.json` &mdash; Legacy array format.
- `icons.json` &mdash; Content-addressed icon cache.

---

## Credits

- **[Edigax](https://github.com/Edigax)** &mdash; **PS5 Nexus Mirrors** curation, bundle packaging &amp; Cyan UI identity
- **[itsPLK](https://github.com/itsPLK)** &mdash; Payload mirror tooling architecture
- **Payload Authors** &mdash; Open-source developers behind `etaHEN`, `kstuff-ng`, `kstuff-lite`, `onionHEN`, `ShadowMountPlus`, `PKG-Manager`, `ps5-app-dumper`, `elfldr`, `ftpsrv`, `websrv`, `ps5upload`, `ps5-web-file-manager`, `garlic-savemgr`, `ps5debug-NG`, and `klogsrv`

---

## Disclaimer

This project is provided as-is for research and educational use only. Use at your own risk.

## License

Licensed under the repository open-source license terms. Please open an issue in [Issues](https://github.com/Edigax/PS5-Nexus-Mirrors/issues/new) for broken links or payload suggestions.

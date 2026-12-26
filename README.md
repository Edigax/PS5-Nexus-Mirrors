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
  <a href="https://edigax.github.io/PS5-Nexus-Mirrors/"><img src="https://img.shields.io/badge/Custom_Pack_Builder-Open_Web_App-53EAFD?style=flat-square" alt="Custom Pack Builder" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest"><img src="https://img.shields.io/badge/Release-v1.0.0-3B82F6?style=flat-square" alt="Latest Release" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Mirrors/actions"><img src="https://img.shields.io/github/actions/workflow/status/Edigax/PS5-Nexus-Mirrors/update_mirror.yml?style=flat-square" alt="Mirror Sync" /></a>
</p>

<p align="center">
  <b>Catalog Preview</b><br>
  <img src="./.github/media/preview.png" width="760" alt="PS5 Nexus Mirrors Preview" />
</p>

## Why PS5 Nexus Mirrors?

**PS5 Nexus Mirrors** keeps all essential PS5 homebrew payloads in one offline-ready download archive so your console never needs internet access:

- **100% offline console workflow.** Download ready-made packs or individual payloads on your PC/phone, keep your PS5 completely offline to block Sony firmware updates, and transfer files via USB or FTP.
- **Standalone download catalog (no Manager cloud sync).** Completely independent from [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager), which stays strictly offline without any remote mirror or source fetching.
- **Cumulative, conflict-free packs.** Higher packs repeat the clean Base foundation without loading competing HENs or port-conflicting daemons, so every **Autoloader Zip** works safely out of the box.
- **Custom Pack Builder ([edigax.github.io/PS5-Nexus-Mirrors](https://edigax.github.io/PS5-Nexus-Mirrors/)).** Pick any combination of the 39 mirrored payloads, customize `autoload.txt` order/delays, check conflicts live, and build a custom standalone or autoloader `.zip` right in your browser.

---

## Setup Instructions

### Offline Payload Packs (Standalone + Autoloader Zips)

Every tier ships as **two zips**:
- **Standalone Zip (`ps5-nexus-<pack>.zip`)**: Raw `.elf` / `.bin` files only &mdash; copy to `/data/nexusmgr/` or USB without touching any existing `autoload.txt`.
- **Autoloader Zip (`ps5-nexus-<pack>-autoloader.zip`)**: Ready-to-boot `nexus_autoloader/` folder with pre-ordered, conflict-free `autoload.txt` &mdash; extract straight onto USB (`/mnt/usb0/`) or `/data/`.

<!-- PACKS_START -->
| Tier | Pack | Payloads | Autoloaded | Standalone Zip | Autoloader Zip |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Pack 1** | **Base Pack**<br><sub>Bare-minimum core (kstuff-ng + ShadowMountPlus, which already includes BackPork) to run PS5 games offline.</sub> | `2` | `kstuff-ng`, `ShadowMountPlus` | [ps5-nexus-base.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-base.zip) | [ps5-nexus-base-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-base-autoloader.zip) |
| **Pack 2** | **Essentials Pack**<br><sub>Base Pack + FTP, web file manager, save manager, and PKG installer.</sub> | `7` | `kstuff-ng`, `ShadowMountPlus`, `ftpsrv`, `websrv` | [ps5-nexus-essentials.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-essentials.zip) | [ps5-nexus-essentials-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-essentials-autoloader.zip) |
| **Pack 3** | **Gamer Pack**<br><sub>Essentials + PS4 USB mounting, cheats, patches, FPS overlay, save backup, and dumpers.</sub> | `15` | `kstuff-ng`, `ShadowMountPlus`, `ftpsrv`, `websrv`, `ps4mount`, `NeoEnabler`, `ps-patch-system`, `CheatRunner`, `PrefBar` | [ps5-nexus-gamer.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-gamer.zip) | [ps5-nexus-gamer-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-gamer-autoloader.zip) |
| **Pack 4** | **Creator Pack**<br><sub>Gamer + animated UI customization, storage analyzer, SMB/fast upload, and Remote Play.</sub> | `23` | `kstuff-ng`, `ShadowMountPlus`, `ftpsrv`, `websrv`, `ps4mount`, `NeoEnabler`, `ps-patch-system`, `CheatRunner`, `PrefBar`, `LiveShell`, `ps5-smbd`, `ps5upload`, `orbit-play-ps5` | [ps5-nexus-creator.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-creator.zip) | [ps5-nexus-creator-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-creator-autoloader.zip) |
| **Pack 5** | **Developer Pack**<br><sub>Creator + ELF loader, debugger, kernel logs, shell, telemetry, and OS bootloaders.</sub> | `34` | `kstuff-ng`, `ShadowMountPlus`, `ftpsrv`, `websrv`, `ps4mount`, `NeoEnabler`, `ps-patch-system`, `CheatRunner`, `PrefBar`, `LiveShell`, `ps5-smbd`, `ps5upload`, `orbit-play-ps5`, `elfldr`, `ps5debug-NG`, `klogsrv`, `shsrv`, `ps5-exporter`, `ps5-homeassistant`, `nanoDNS` | [ps5-nexus-developer.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-developer.zip) | [ps5-nexus-developer-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-developer-autoloader.zip) |
| **Alternative Core** | **HEN Pack**<br><sub>Standalone etaHEN + ShadowMountPlus (with alternate HENs commented out).</sub> | `5` | `etaHEN`, `ShadowMountPlus` | [ps5-nexus-hen.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-hen.zip) | [ps5-nexus-hen-autoloader.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-hen-autoloader.zip) |
| **Complete Archive** | **All Payloads Archive**<br><sub>Every curated offline payload in one standalone archive (manual selection, no autoload.txt).</sub> | `39` | *(Manual launch only)* | [ps5-nexus-all.zip](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-nexus-all.zip) | &mdash; |
<!-- PACKS_END -->

Or open the [**Custom Pack &amp; Autoloader Builder**](https://edigax.github.io/PS5-Nexus-Mirrors/) to generate a custom `.zip` in your browser.

---

## How to Use

- Download any **Autoloader Zip**, **Standalone Zip**, or individual `.elf` / `.bin` payload below on your PC or phone.
- Transfer payloads to your jailbroken PS5 over USB or local Wi-Fi **without connecting your PS5 to the internet**.

### All Mirrored Payloads (39 Curated Payloads)

<!-- PAYLOADS_START -->
| Payload | Version | Description | Last Updated | Source | Download |
| --- | --- | --- | --- | --- | --- |
| **zftpd** | `v1.9.0-beta` | Zero-copy FTP/HTTP Server | `2026-12-26` | [Source](https://github.com/seregonwar/zftpd/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/zftpd_v1.9.0-beta.elf) |
| **PSWloader** | `v1.4.22` | Boots a custom UEFI to run Windows 11 natively on PS5 | `2026-12-26` | [Source](https://github.com/mr-Native/PSWloader/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/PSWloader_v1.4.22.elf) |
| **ps5upload** | `v14.0.10` | Fast, reliable transfers from your computer to your PS5 (requires PC app) | `2026-12-26` | [Source](https://github.com/phantomptr/ps5upload/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5upload_v14.0.10.elf) |
| **PrefBar** | `v0.4.2` | On-screen performance overlay: FPS, CPU/GPU, temperatures, fan, memory | `2026-12-26` | [Source](https://github.com/X1NONs/PrefBar/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/PrefBar_v0.4.2.elf) |
| **WelcomeHubActivator** | `v1.4.0` | A PS5 ELF payload that enables the Welcome Hub. | `2026-12-26` | [Source](https://github.com/ghost1372/WelcomeHubActivator/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/WelcomeHubActivator_v1.4.0.elf) |
| **BFpilot** | `v0.5.2` | Lightweight PS5 file manager, browser based | `2026-12-26` | [Source](https://github.com/ItsBlurf/BFpilot/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/BFpilot_v0.5.2.elf) |
| **garlic-savemgr** | `v2.0.8-sdk-src` | PS5 save decrypt/encrypt/browse with embedded web UI. | `2026-12-25` | [Source](https://github.com/earthonion/garlic-savemgr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/garlic-savemgr_v2.0.8-sdk-src.elf) |
| **ps5debug-NG** | `1.3.4` | PS5 debugger payload - userland TCP wire-protocol server hosted inside SceShellCore. | `2026-12-25` | [Source](https://github.com/Pharaoh2k/ps5debug-NG/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5debug-NG_1.3.4.elf) |
| **nanoDNS** | `0.4a` | Local DNS proxy server | `2026-12-24` | [Source](https://github.com/drakmor/nanoDNS/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/nanoDNS_0.4a.elf) |
| **ps5-dump-forge** | `v0.7.2` | A toolkit for working with PS5 game dumps | `2026-12-23` | [Source](https://github.com/quer3q/ps5-dump-forge/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-dump-forge_v0.7.2.elf) |
| **ShadowMountPlus** | `1.17beta13b` | A fully automated, background 'Auto-Mounter' payload for Jailbroken PlayStation 5 consoles. | `2026-12-23` | [Source](https://github.com/drakmor/ShadowMountPlus/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ShadowMountPlus_1.17beta13b.elf) |
| **ps5-web-file-manager** | `v1.18` | A file manager for PS5 with a web UI | `2026-12-22` | [Source](https://github.com/owendswang/ps5-web-file-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-web-file-manager_v1.18.elf) |
| **ftpsrv-drakmor** | `1.16.1-ng` | drakmor's fork of ftpsrv | `2026-12-22` | [Source](https://github.com/drakmor/ftpsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ftpsrv-drakmor_1.16.1-ng.elf) |
| **onionHEN** | `v1.0.0-beta10` | A homebrew enabler and Toolbox for jailbroken PS5 consoles, built on etaHEN | `2026-12-21` | [Source](https://github.com/aydencharles/onionHEN/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/onionHEN_v1.0.0-beta10.elf) |
| **kstuff-ng** | `v1.05` | Next-generation kstuff with FPKG support (FW 1.00-13.60) | `2026-12-16` | [Source](https://github.com/EchoStretch/kstuff-ng/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/kstuff-ng_v1.05.elf) |
| **ftpsrv** | `v0.23` | A simple FTP server that accepts connections on port 2121 | `2026-12-16` | [Source](https://github.com/ps5-payload-dev/ftpsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ftpsrv_v0.23.elf) |
| **ps5-exporter** | `v0.3.2` | Prometheus exporter for a jailbroken PS5 | `2026-12-09` | [Source](https://github.com/Marice/ps5-exporter/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-exporter_v0.3.2.elf) |
| **NeoEnabler** | `v0.8.0` | Allows PS4 games with no PS4 Support to receive patches via illusionyy's ps-patch-system that can unlock higher resolutions | `2026-12-08` | [Source](https://github.com/gasb07/NeoEnabler/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/NeoEnabler_v0.8.0.elf) |
| **ps-patch-system** | `48007192576` | App patching system | `2026-12-08` | [Source](https://github.com/illusionyy/ps-patch-system/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps-patch-system_48007192576.elf) |
| **Disk Space Analyzer** | `v1.6.2` | Storage usage by folder, game and file; delete, move, export report | `2026-12-04` | [Source](https://github.com/igorwojda/ps5-disk-space-analyzer/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-disk-space-analyzer_v1.6.2.elf) |
| **PS5Save** | `v4` | USB save backup utility for jailbroken PS5’s | `2026-11-29` | [Source](https://github.com/heni0xyz/PS5Save/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/PS5Save_v4.elf) |
| **elfldr** | `v0.28` | An ELF loader for jailbroken PS5s that accepts payloads on port 9021 | `2026-11-19` | [Source](https://github.com/ps5-payload-dev/elfldr/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/elfldr_v0.28.elf) |
| **orbit-play-ps5** | `v0.8.1` | Remote Play helper for jailbroken PS5s (requires PC app) | `2026-11-14` | [Source](https://github.com/saawant12/orbit-play-ps5/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/orbit-play-ps5_v0.8.1.elf) |
| **ps4mount** | `v0.8.0` | Play PS4 fake PKGs on a jailbroken PS5 straight from a USB drive, without installing them. | `2026-11-13` | [Source](https://github.com/gasb07/ps4mount/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps4mount_v0.8.0.elf) |
| **LiveShell** | `v1.7.0` | Animated backgrounds for PS5 home screen. | `2026-11-10` | [Source](https://github.com/ZiZc3/LiveShell/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/LiveShell_v1.7.0.elf) |
| **ps5-web-browser-fullscreen** | `v0.1b` | Make PS5 web browser opens in fullscreen mode | `2026-11-10` | [Source](https://github.com/owendswang/ps5-web-browser-fullscreen/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-web-browser-fullscreen_v0.1b.elf) |
| **CheatRunner** | `v0.18.1` | Web-based game cheat trainer | `2026-11-03` | [Source](https://github.com/notmaj0r/CheatRunner/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/CheatRunner_v0.18.1.elf) |
| **ps5-smbd** | `v0.3.0` | SMB (Windows file sharing) server for /data and /mnt; login ps5/ps5 | `2026-10-31` | [Source](https://github.com/Marice/ps5-smbd/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-smbd_v0.3.0.elf) |
| **ps5-homeassistant** | `v0.3.0` | Makes your PS5 a Home Assistant device over MQTT: sensors, notifications, controls | `2026-10-23` | [Source](https://github.com/Marice/ps5-homeassistant/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-homeassistant_v0.3.0.elf) |
| **PKG-Manager** | `v1.5.1` | Browse and install PKGs from USB, disc, or SMB shares directly on your PS5 | `2026-10-10` | [Source](https://github.com/itsPLK/ps5-pkg-manager/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/PKG-Manager_v1.5.1.elf) |
| **ps5-app-dumper** | `v2.10` | A small utility to dump PS5 application files from the console's pfsmnt to a connected USB storage device. | `2026-10-03` | [Source](https://github.com/EchoStretch/ps5-app-dumper/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-app-dumper_v2.10.elf) |
| **kstuff-lite** | `v1.11` | Lite version of kstuff | `2026-09-20` | [Source](https://github.com/EchoStretch/kstuff-lite/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/kstuff-lite_v1.11.elf) |
| **ps5-linux-loader** | `v2.5` | Linux payload implementing HV exploits to run a custom bootloader | `2026-09-05` | [Source](https://github.com/ps5-linux/ps5-linux-loader/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/ps5-linux-loader_v2.5.elf) |
| **websrv** | `v0.34` | A simple web server that accepts connections on port 8080 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/websrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/websrv_v0.34.elf) |
| **klogsrv** | `v0.9` | A simple socket server that redirects /dev/klog to sockets connected on port 3232 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/klogsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/klogsrv_v0.9.elf) |
| **shsrv** | `v0.20` | A simple telnet-like shell server for jailbroken PS5s that accepts connections on port 2323 | `2026-08-02` | [Source](https://github.com/ps5-payload-dev/shsrv/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/shsrv_v0.20.elf) |
| **Lapy-JB-Daemon** | `v1.2` | Standalone homebrew jailbreak daemon for PS5. Mimics etaHEN's jailbreak-on-demand API. | `2026-06-01` | [Source](https://github.com/itsPLK/PS5-Lapy-JB-Daemon/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/Lapy-JB-Daemon_v1.2.elf) |
| **BackPork** | `0.1` | Lets you sideload system libraries into PS5 games | `2026-04-30` | [Source](https://github.com/BestPig/BackPork/releases) | [Download](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0/BackPork_0.1.elf) |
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
- `packs.json` &mdash; Cumulative pack definitions &amp; conflict-group rules shared by CI and the [GitHub Pages Custom Pack Builder](https://edigax.github.io/PS5-Nexus-Mirrors/).

---

## Credits

Code references and foundational tooling used by this project:

- **[itsPLK](https://github.com/itsPLK)** &mdash; [ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror) catalog sync &amp; mirror workflow architecture
- **Payload Maintainers** &mdash; Open-source developers behind all 39 mirrored PS5 homebrew payloads
- **[Edigax](https://github.com/Edigax)** &mdash; **PS5 Nexus Mirrors** cumulative pack curation, Custom Pack Builder &amp; release integration

---

## Support My Work

If this project helped you or saved you time, you can support ongoing development and hardware testing:

| 🇮🇳 India | 🌍 International |
| :---: | :---: |
| <a href="https://buymeachai.ezee.li/Edigax"><img src="https://buymeachai.ezee.li/assets/images/buymeachai-button.png" height="44" alt="Buy Me A Chai (India)" /></a> | <a href="https://buymeacoffee.com/amithedigax"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" height="44" alt="Buy Me A Coffee (International)" /></a> |
| **[Buy Me A Chai](https://buymeachai.ezee.li/Edigax)** &mdash; For Indian users | **[Buy Me A Coffee](https://buymeacoffee.com/amithedigax)** &mdash; For International users |

---

## Disclaimer

This project is provided as-is for research and educational use only. Use at your own risk.

## License

Licensed under the repository open-source license terms. Please open an issue in [Issues](https://github.com/Edigax/PS5-Nexus-Mirrors/issues/new) for broken links or payload suggestions.

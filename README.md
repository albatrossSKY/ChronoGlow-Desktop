<div align="center">

# ✨ ChronoGlow Desktop

### *Ambient Glassmorphic Progress Bars directly on your Windows Desktop*

[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://microsoft.com)
[![Release](https://img.shields.io/badge/Download-ChronoGlow.exe-brightgreen?style=for-the-badge&logo=github)](https://github.com/albatrossSKY/ChronoGlow-Desktop/releases/latest)
[![GUI](https://img.shields.io/badge/GUI-PyQt6%20Glassmorphism-7B2CBF?style=for-the-badge)](https://www.qt.io/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#license)
[![Status](https://img.shields.io/badge/Status-v1.0.0%20Active-success?style=for-the-badge)](#)

<br/>

![ChronoGlow Desktop Screenshot](screenshot.png)

</div>

---

## 🌟 Overview

**ChronoGlow Desktop** is a portable, zero-installation native Windows desktop widget that renders sleek, ambient glassmorphic progress bars floating directly on your desktop background environment.

It provides real-time time horizon visual tracking for your **Year**, **Month**, **Workday / Shift**, **Quarter**, or **Custom Target Goal** with sub-second accuracy, animated sparkle tip highlights, and customizable neon gradient themes.

---

## 🚀 Key Features

- 🎯 **1 or 2 User-Configured Counters**: Choose **1 or 2** active progress bars at a time to maintain a clean, minimalist desktop aesthetic.
- 📐 **Horizontal & Vertical Bar Modes**: Switch any progress bar between horizontal or vertical orientation.
- 💎 **100% Borderless Glass Cards**: Cards render borderlessly with translucent glass blur, letting your wallpaper shine through.
- 📌 **Always-On-Top / Desktop Stacking**: Toggle between floating on top of all windows or resting on the desktop wallpaper.
- ⏰ **Smart Shift Schedule**: Custom shift start/end times (e.g., `9:00 AM - 5:00 PM`), automatic weekend rest mode, and live workday countdowns.
- 🎨 **Aesthetic Presets**: *Sunset Mountain*, *Cyberpunk Neon*, *Aurora Glass*, and *Deep Cosmic*.
- 🖼️ **File Explorer & System Tray Icons**: Embedded multi-resolution `.ico` icon suite (16x16 to 256x256 RGBA) directly inside the `.exe` binary.
- 🎯 **Drag & Auto-Centering**: Drag the widget anywhere with your mouse; automatically centers on screen upon initial launch.

---

## 🛠️ Quick Start

1. Download **[`ChronoGlow.exe`](https://github.com/albatrossSKY/ChronoGlow-Desktop/releases/download/v1.0.0/ChronoGlow.exe)** from the [Releases](https://github.com/albatrossSKY/ChronoGlow-Desktop/releases) page.
2. On first launch, the **Widget Settings** window pops up automatically so you can pick your preferred 1 or 2 progress bars.
3. Left-click and drag the widget anywhere on your desktop.
4. **Right-Click** anywhere on the widget (or click the System Tray icon next to the Windows clock) to open Settings, Lock Position, or Exit.

---

## ⚙️ Configuration & Options

| Setting | Description |
| :--- | :--- |
| **Bar 1 & Bar 2** | Choose between *Year*, *Month*, *Workday*, *Quarter*, *Goal*, or *None*. |
| **Orientation** | Toggle each slot between *Horizontal* or *Vertical*. |
| **Theme Presets** | *Sunset Mountain*, *Cyberpunk Neon*, *Aurora Glass*, or *Deep Cosmic*. |
| **Decimal Accuracy** | Format numbers with 0, 1, 2, or 3 decimal places (e.g. `55.8%` vs `55.824%`). |
| **Borderless Cards** | Remove outer card outlines for seamless wallpaper floating. |
| **Workday Schedule** | Configure your custom shift start/end hours and weekend rest toggles. |

---

## 📁 File Structure

```
visual_progress_bar_desktop/
├── dist/
│   └── ChronoGlow.exe       # Portable Standalone Windows Executable
├── main.py                  # Main PyQt6 Application Script
├── create_icon.py           # Multi-Resolution .ico Generator Script
├── app_icon.ico             # Windows Application Icon (256x256 RGBA)
├── screenshot.png           # Desktop Widget Screenshot
└── README.md                # Project Documentation & Badges
```

---

## 📜 License

Distributed under the **MIT License**. Free for personal and commercial use.

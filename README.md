<div align="center">
  <img src="./assets/header.svg" alt="Vyko. Vicente Pilonetto, technical support and software developer at De Paris Sistemas, Computer Science student at IFC, Arch Linux user" width="100%" />

  <p>
    <a href="https://vicente-pilonetto.github.io/Vicente-Pilonetto/"><b>Website</b></a> ·
    <a href="https://www.linkedin.com/in/vicente-dagostin-pilonetto-95a16a336/">LinkedIn</a> ·
    <a href="https://github.com/Vicente-PIlonetto">GitHub</a> ·
    <a href="https://github.com/Vicente-PIlonetto?tab=repositories">Repositories</a>
  </p>
</div>

<img src="./assets/section-about.svg" alt="01 / About me" width="100%" />

<img src="https://github.com/Vicente-PIlonetto.png?size=320" alt="Photo of Vicente Pilonetto" width="148" align="right" />

I'm Vicente Pilonetto, a Computer Science student and software developer from Brazil, with professional experience in technical support.

My day-to-day work is troubleshooting business software, tracking down database inconsistencies, reading logs and helping customers remotely until the problem is actually solved.

I also build applications and internal tools for the problems I run into at work. Outside of that, my interests go from Android development and automation to operating systems and low-level programming.

I believe people who are willing to reinvent themselves are the ones who keep evolving.

| Area | Details |
| --- | --- |
| **Role** | Technical support / software developer |
| **Work** | De Paris Sistemas (GDOOR support) |
| **Education** | Computer Science, Instituto Federal Catarinense (enrolled) |
| **Languages** | Kotlin · C · C++ · Python · Rust · SQL |
| **Databases** | Firebird · SQLite · PostgreSQL |
| **Spoken** | Portuguese (native) · English (fluent) |
| **Method** | reproduce → read the logs → find the cause → fix → automate |

<img src="./assets/section-experience.svg" alt="02 / Experience" width="100%" />

**Technical Support · De Paris Sistemas** · *current*\
Support for GDOOR business management software.

- Remote assistance for customers, from first contact to resolution.
- Windows troubleshooting on customer machines.
- Firebird database diagnostics: SQL queries in IBExpert, Firebird trace sessions and log analysis to find where data went wrong.
- Support for Brazilian electronic invoicing and the business software around it.
- Diagnostic and automation tools for cases that keep coming back.

**Technical Support · Zucchetti** · *previous, one year*\
Support for Mossoft software.

- Remote customer assistance and software troubleshooting.
- Guiding customers through issues until they were resolved.

**Education**\
Computer Science, undergraduate (currently enrolled) · Instituto Federal Catarinense (IFC), Concórdia campus.

**Languages**\
Portuguese (native) · English (fluent)

<img src="./assets/section-work.svg" alt="03 / Projects" width="100%" />

<a href="https://github.com/Vicente-PIlonetto/VytraUI"><img src="./assets/project-vytra.svg" alt="Vytra UI: TypeScript, React, CSS, Python, Qt. In development." width="100%" /></a>

**Vytra UI**: my own design system, and the look of this page. Metro geometry, frosted glass and soft depth, with Dark, Light, OLED and automatic themes.

One token file generates everything: a pure CSS package, React components in TypeScript with a theme provider, and a Python package that themes Qt apps (PySide6/PyQt) and serves the same CSS to Flask, Django or FastAPI. The Qt stylesheet is checked against PySide6 in all themes.

[Repository](https://github.com/Vicente-PIlonetto/VytraUI)

<a href="https://github.com/Vicente-PIlonetto/Listonatha"><img src="./assets/project-listonatha.svg" alt="Listonatha: Kotlin, Jetpack Compose, GraphQL. Released." width="100%" /></a>

**Listonatha**: an Android client for [AniList](https://anilist.co), the anime and manga tracking site. Logging an episode on the website takes several taps on a phone; here it is one tap, and it still works offline.

Kotlin and Jetpack Compose, Apollo GraphQL, Room as the local cache, and an ordered offline change queue sent by WorkManager. The API client reads AniList's rate-limit headers and spaces requests itself. OAuth token encrypted with AES-GCM in the Android Keystore. 184 unit tests, 9 interface languages.

[Repository](https://github.com/Vicente-PIlonetto/Listonatha) · [Latest release](https://github.com/Vicente-PIlonetto/Listonatha/releases/latest)

<a href="https://github.com/Vicente-PIlonetto/Guiapp"><img src="./assets/project-guiapp.svg" alt="GUIapp: Python, FastAPI, C, React. In development." width="100%" /></a>

**GUIapp**: the project closest to my support work. Small C programs written for recurring support cases (NF-e XML tax totals, NFS-e log triage, generating the SQL that re-syncs an authorized invoice with the local database) run behind one web interface: upload a file, get a report.

FastAPI backend with a module registry and job runners that call the compiled C tools in isolated per-job folders. Firebird repair (`gfix` + `gbak`) always works on a copy and keeps a backup of the original. React/Vite frontend, a terminal menu for the server, and a PyInstaller build for Windows.

[Repository](https://github.com/Vicente-PIlonetto/Guiapp)

<a href="https://github.com/Vicente-PIlonetto/harpia-linux"><img src="./assets/project-harpia.svg" alt="Harpia Linux: Bash, Linux From Scratch, systemd. In development." width="100%" /></a>

**Harpia Linux**: an experimental Linux distribution built from source on Linux From Scratch (13.1, systemd). The goals are transparency, modularity and easy recovery when something breaks.

The build is split into numbered Bash modules that are validated one at a time in a VM; modules 01–100 are validated and 101–124 are written and waiting. Destructive steps need an explicit flag, sources are pinned by SHA-256, and CI runs `bash -n` and ShellCheck on every script. Planned: UKI + systemd-boot, Btrfs snapshots and rollback. Not bootable yet.

[Repository](https://github.com/Vicente-PIlonetto/harpia-linux)

<a href="https://github.com/Vicente-PIlonetto/Hlidskjalf"><img src="./assets/project-hlidskjalf.svg" alt="Hliðskjálf: Rust, QUIC, Windows, Wayland. Early release." width="100%" /></a>

**Hliðskjálf**: one mouse and keyboard for a Windows PC and a Linux machine running Wayland. Move the cursor past a chosen screen edge and you are controlling the other computer.

A Rust workspace of 11 crates. Peers talk over QUIC with mutual TLS and pinned self-signed certificates, and pairing is approved by ID on the controlled machine. The input daemon runs apart from the UI, so a UI crash cannot leave you without a local mouse; a 300 ms heartbeat hands control back if the link drops. Clippy runs with `-D warnings` in CI.

[Repository](https://github.com/Vicente-PIlonetto/Hlidskjalf) · [Releases](https://github.com/Vicente-PIlonetto/Hlidskjalf/releases)

<a href="https://github.com/Vicente-PIlonetto/SessaoMovies"><img src="./assets/project-sessao.svg" alt="Sessão: Kotlin, Jetpack Compose, REST. Released." width="100%" /></a>

**Sessão**: a movie and TV watchlist for Android: which episode you stopped at, when the next one airs, and where it streams in Brazil.

Local-first: no server and no account; the list lives in Room on the phone. Data comes from the TMDB API, optional sync with Trakt (device-code OAuth), and Letterboxd import through the public RSS feed and the official export file, since Letterboxd has no public API. A tag-triggered GitHub Actions workflow runs the unit tests and publishes the APK.

[Repository](https://github.com/Vicente-PIlonetto/SessaoMovies) · [Latest release](https://github.com/Vicente-PIlonetto/SessaoMovies/releases/latest)

<a href="https://github.com/Vicente-PIlonetto/VychatSmall"><img src="./assets/project-vychat.svg" alt="VyChat: Node.js, Socket.IO, WebRTC, React. Prototype." width="100%" /></a>

**VyChat**: a self-hosted chat for small teams that runs on one machine, with no third-party service.

Node.js/Express with Socket.IO for real-time messages, SQLite, JWT sessions with bcrypt-hashed passwords, file attachments, voice calls over WebRTC with Socket.IO signaling, an admin panel, and an installable PWA. Ships with systemd units and a Tailscale Funnel script. It started as a [FastAPI + WebSockets course project](https://github.com/Vicente-PIlonetto/Vicente-PIlonetto-Vychats-trabalho-finall-POO-II) for Object-Oriented Programming II.

[Repository](https://github.com/Vicente-PIlonetto/VychatSmall)

<sub>Only public repositories are listed. "In development" and "prototype" mean the project is not finished.</sub>

<img src="./assets/section-stack.svg" alt="04 / Stack" width="100%" />

<img src="./assets/stack.svg" alt="Languages: Kotlin, C and C++, Python, Rust, SQL, JavaScript, TypeScript, Bash. Frameworks: Jetpack Compose, Room and WorkManager, Apollo GraphQL, FastAPI, React and Vite, Qt6 and PySide6, Godot 4. System: Arch Linux, Windows, Firebird and IBExpert, SQLite and PostgreSQL, Docker and Podman, Proxmox VE, Git, CMake and GCC." width="100%" />

<img src="./assets/section-focus.svg" alt="05 / Focus" width="100%" />

<img src="./assets/focus.svg" alt="Current interests: diagnostic and automation tools for support work, offline-first Android apps, databases, Linux internals, networked tools and low-level programming." width="100%" />

<img src="./assets/section-connect.svg" alt="06 / Connect" width="100%" />

<img src="./assets/footer.svg" alt="Contact details, also listed as links below." width="100%" />

<div align="center">

[Website](https://vicente-pilonetto.github.io/Vicente-Pilonetto/) · [LinkedIn](https://www.linkedin.com/in/vicente-dagostin-pilonetto-95a16a336/) · [GitHub](https://github.com/Vicente-PIlonetto) · [All repositories](https://github.com/Vicente-PIlonetto?tab=repositories)

<sub>Designed with <a href="https://github.com/Vicente-PIlonetto/VytraUI">Vytra UI</a> · Vyko</sub>

</div>

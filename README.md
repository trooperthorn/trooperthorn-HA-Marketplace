# trooperthorn-HA-Marketplace

One place to install every TrooperThorn Home Assistant app, integration and dashboard card.

## Apps: add once, get all of them

[![Add this app repository to your Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Ftrooperthorn%2Ftrooperthorn-HA-Marketplace)

Or: **Settings > Apps > App store > ⋮ > Repositories**, add `https://github.com/trooperthorn/trooperthorn-HA-Marketplace`.
Every app below then shows up in the App store.

Already running one of these apps from its own repository? Read [MIGRATION.md](MIGRATION.md) first:
the hub copy is a different app to the Supervisor, with its own settings folder.

<!-- apps:start -->
| App | Description | Version | Source |
| --- | --- | --- | --- |
| chrony (local NTP with logging) | Local NTP server that logs its sync status and its clients, and can force NTP on chosen interfaces to itself. | 2026.12.12.2 | [ha_app_chrony](https://github.com/trooperthorn/ha_app_chrony) |
| Config Sync (Forgejo) | Two-way git synchronization of the Home Assistant configuration directory with a Forgejo (or any git) repository. Runs on the Home Assistant host, so no workstation, scheduled task, or inbound SSH is involved: host changes are committed and pushed, repository changes are pulled into /config. | 2026.12.20.2 | [ha_app_config_sync](https://github.com/trooperthorn/ha_app_config_sync) |
| NuGlance | Self-hosted dashboard (Glance fork) with dynamic widgets, run as a Home Assistant add-on | 2026.12.14.2 | [ha_app_nuglance](https://github.com/trooperthorn/ha_app_nuglance) |
| Grafana (hardened) | Grafana OSS behind Home Assistant Ingress with per-user roles, the SolarWinds SWIS data source built in, a recorded local-only terminal, and a custom AppArmor profile | 2026.09.17.5 | [ha_app_grafana](https://github.com/trooperthorn/ha_app_grafana) |
| HAOS Wayland Kiosk | Wayland-native kiosk dashboard using Cage and Chromium | 2026.12.14.1 | [ha_app_kiosk](https://github.com/trooperthorn/ha_app_kiosk) |
| Music Assistant (Library Manager) | Music Assistant server with the trooperthorn library-manager frontend (desktop source tree, browser strip, dense track grid, queue and selected-item panes). Tracks the upstream server release. | 2026.12.14.1 | [ha_app_music_assistant](https://github.com/trooperthorn/ha_app_music_assistant) |
| Local Aircraft (tar1090) | Local aircraft map with one bandwidth-controlled remote receiver feed | 0.1.0-beta.2 (default branch, no release yet) | [ha_app_tar1090](https://github.com/trooperthorn/ha_app_tar1090) |
| Technitium DNS Server | Full-featured, privacy-focused authoritative and recursive DNS server | 2026.12.20.1 | [ha_app_technitium_dns](https://github.com/trooperthorn/ha_app_technitium_dns) |
| VIOFO Workbench | Local dashcam library, camera controls, editing, and diagnostics | 0.1.5 (default branch, no release yet) | [ha_app_viofo](https://github.com/trooperthorn/ha_app_viofo) |
| Whisper Vulkan | Local speech recognition with whisper.cpp and AMD Vulkan | 0.1.0 (default branch, no release yet) | [ha_app_whisper_vulkan](https://github.com/trooperthorn/ha_app_whisper_vulkan) |
| HA SOC Probe | Optional host-level companion for the HA SOC integration. Reports the real listening TCP ports, can expose opt-in SNMPv3 AuthPriv telemetry, and can read and (opt-in, per proposed change) write the host's firewall rules on HA SOC's behalf. These are things a Python integration structurally cannot do from inside its own container, even on Home Assistant OS. | 2026.12.21.1 | [ha_Int_soc](https://github.com/trooperthorn/ha_Int_soc) |
| HA SOC Terminal | A recorded bash terminal for the HA SOC integration that executes only on this Home Assistant server. No SSH client, no host shell, no shared sessions; every session is written to a transcript. Design and limits are in docs/TERMINAL-DESIGN.md of the HA SOC repository. | 2026.12.21.1 | [ha_Int_soc](https://github.com/trooperthorn/ha_Int_soc) |
| SearXNG | SearXNG is a metasearch engine. | 2026.12.21.1 | [ha_app_searxng](https://github.com/trooperthorn/ha_app_searxng) |
<!-- apps:end -->

Each app folder here is an exact copy of the app folder in its source repository at that
repository's latest release. Changes go to the source repository, never here; the hourly
[sync workflow](.github/workflows/sync-apps.yml) merges a source's new release here on its own,
after checking every folder against its source, usually within an hour of the release.

## Integrations and dashboard cards: one click each

The Marketplace (built into Home Assistant 2026.11 and later; HACS before that) installs one
integration or card per repository, so these cannot be bundled into this repository. Each
button below opens that repository in your Marketplace and offers to add it.

<!-- marketplace:start -->
| Name | Type | Add | Source |
| --- | --- | --- | --- |
| Airthings BLE | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_airthings&category=integration) | [ha_int_airthings](https://github.com/trooperthorn/ha_int_airthings) |
| BLE Sensors | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_BTSensors&category=integration) | [ha_int_BTSensors](https://github.com/trooperthorn/ha_int_BTSensors) |
| Bond Pro | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_bond&category=integration) | [ha_int_bond](https://github.com/trooperthorn/ha_int_bond) |
| Catholic Calendar | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_catholic_calendar&category=integration) | [ha_int_catholic_calendar](https://github.com/trooperthorn/ha_int_catholic_calendar) |
| Dashboard Editor | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_dashboard_editor&category=integration) | [ha_int_dashboard_editor](https://github.com/trooperthorn/ha_int_dashboard_editor) |
| Emporia Vue for EV and Solar | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_emporia&category=integration) | [ha_int_emporia](https://github.com/trooperthorn/ha_int_emporia) |
| Event Scout | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_event_scout&category=integration) | [ha_int_event_scout](https://github.com/trooperthorn/ha_int_event_scout) |
| Google Cast (delivery health fork) | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_Gcast&category=integration) | [ha_int_Gcast](https://github.com/trooperthorn/ha_int_Gcast) |
| HA SOC | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_Int_soc&category=integration) | [ha_Int_soc](https://github.com/trooperthorn/ha_Int_soc) |
| Kidde HomeSafe | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_kidde&category=integration) | [ha_int_kidde](https://github.com/trooperthorn/ha_int_kidde) |
| LG ThinQ Extended | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_LGthinQ&category=integration) | [ha_int_LGthinQ](https://github.com/trooperthorn/ha_int_LGthinQ) |
| Local MDM | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_mdm&category=integration) | [ha_int_mdm](https://github.com/trooperthorn/ha_int_mdm) |
| Monoprice 6-Zone Amplifier (RS-232) | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_monoprice_6chan&category=integration) | [ha_int_monoprice_6chan](https://github.com/trooperthorn/ha_int_monoprice_6chan) |
| Mopeka Pro | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_mopeka&category=integration) | [ha_int_mopeka](https://github.com/trooperthorn/ha_int_mopeka) |
| Music Assistant (Platinum rework) | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_music_assistant&category=integration) | [ha_int_music_assistant](https://github.com/trooperthorn/ha_int_music_assistant) |
| Phyn Smart Water Assistant | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_phyn&category=integration) | [ha_int_phyn](https://github.com/trooperthorn/ha_int_phyn) |
| RS232 - Davis Vantage | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_davis&category=integration) | [ha_int_davis](https://github.com/trooperthorn/ha_int_davis) |
| RS232 - Elk-M1 Control | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_elkm1&category=integration) | [ha_int_elkm1](https://github.com/trooperthorn/ha_int_elkm1) |
| Sleep Number (SleepIQ) Local-First | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_SleepNumb&category=integration) | [ha_int_SleepNumb](https://github.com/trooperthorn/ha_int_SleepNumb) |
| Smartcar | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_smartcar&category=integration) | [ha_int_smartcar](https://github.com/trooperthorn/ha_int_smartcar) |
| SolarEdge Monitoring API v2 | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_solaredge&category=integration) | [ha_int_solaredge](https://github.com/trooperthorn/ha_int_solaredge) |
| SolarWinds Observability (SWIS) | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_SWIS&category=integration) | [ha_int_SWIS](https://github.com/trooperthorn/ha_int_SWIS) |
| Ventilation Assistant | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_ventilation&category=integration) | [ha_int_ventilation](https://github.com/trooperthorn/ha_int_ventilation) |
| Yamaha (YNCA) | Integration | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_int_yamaha_ynca&category=integration) | [ha_int_yamaha_ynca](https://github.com/trooperthorn/ha_int_yamaha_ynca) |
| Bubble Card (trooperthorn build) | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_bubble&category=plugin) | [ha_card_bubble](https://github.com/trooperthorn/ha_card_bubble) |
| card-mod | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card-mod&category=plugin) | [ha_card-mod](https://github.com/trooperthorn/ha_card-mod) |
| Config Template Card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_config-template&category=plugin) | [ha_card_config-template](https://github.com/trooperthorn/ha_card_config-template) |
| HTML Jinja2 Template card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_HTML-Jinja2-Template&category=plugin) | [ha_card_HTML-Jinja2-Template](https://github.com/trooperthorn/ha_card_HTML-Jinja2-Template) |
| Keypad Card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_keypad&category=plugin) | [ha_card_keypad](https://github.com/trooperthorn/ha_card_keypad) |
| Music Flow Card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_music&category=plugin) | [ha_card_music](https://github.com/trooperthorn/ha_card_music) |
| WeatherWise Card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_weatherwise&category=plugin) | [ha_card_weatherwise](https://github.com/trooperthorn/ha_card_weatherwise) |
| Wind Rose Card | Dashboard card | [![Add](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=trooperthorn&repository=ha_card_windrose&category=plugin) | [ha_card_windrose](https://github.com/trooperthorn/ha_card_windrose) |
<!-- marketplace:end -->

Not listed: `ha_int_MyQ` (no `hacs.json`, so the Marketplace cannot install it).

## Maintaining this repository

```powershell
python scripts/sync_apps.py sync     # pull every app at its source's latest release, regenerate this README
python scripts/sync_apps.py check    # verify every app folder matches its pinned commit
python scripts/sync_apps.py readme   # regenerate the two tables above
```

Add an app or a Marketplace repository by editing `sources.json`, then run `sync`.

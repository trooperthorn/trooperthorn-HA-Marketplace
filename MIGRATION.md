# Moving an installed app to this repository

The Supervisor names an installed app `<repository hash>_<slug>`, where the hash is the first
8 hex digits of the SHA-1 of the repository URL. The same app from this repository is therefore a
**different app** to the Supervisor. It does not inherit the old one's options, its
`/addon_configs/<id>` folder, its `/data`, its internal hostname (`<id>` with `_` as `-`), or
its ingress URL. Installing both at once runs two copies.

| Slug | Old repository | Old ID | New ID |
| --- | --- | --- | --- |
| chrony | https://github.com/trooperthorn/ha_app_chrony | `64d0a946_chrony` | `61388add_chrony` |
| config_sync | https://github.com/trooperthorn/ha_app_config_sync | `7064ba90_config_sync` | `61388add_config_sync` |
| dynglance | https://github.com/trooperthorn/ha_app_dynglance | `71f7cda1_dynglance` | `61388add_dynglance` |
| grafana | https://github.com/trooperthorn/ha_app_grafana | `814681ae_grafana` | `61388add_grafana` |
| app_kiosk | https://github.com/trooperthorn/ha_app_kiosk | `b2ecadf4_app_kiosk` | `61388add_app_kiosk` |
| music_assistant_lm | https://github.com/trooperthorn/ha_app_music_assistant | `89d05e4f_music_assistant_lm` | `61388add_music_assistant_lm` |
| tar1090 | https://github.com/trooperthorn/ha_app_tar1090 | `fd92597f_tar1090` | `61388add_tar1090` |
| technitium_dns | https://github.com/trooperthorn/ha_app_technitium_dns | `df356322_technitium_dns` | `61388add_technitium_dns` |
| viofo_workbench | https://github.com/trooperthorn/ha_app_viofo | `b3028a13_viofo_workbench` | `61388add_viofo_workbench` |
| whisper_vulkan | https://github.com/trooperthorn/ha_app_whisper_vulkan | `e486d045_whisper_vulkan` | `61388add_whisper_vulkan` |
| ha_soc_probe | https://github.com/trooperthorn/ha_Int_soc | `9ddefa12_ha_soc_probe` | `61388add_ha_soc_probe` |
| ha_soc_terminal | https://github.com/trooperthorn/ha_Int_soc | `9ddefa12_ha_soc_terminal` | `61388add_ha_soc_terminal` |

The old IDs assume the repository was added with exactly that URL (no `.git`, no trailing slash).
Confirm yours with `ha apps` (or `ha addons`) in the SSH terminal before you start.

chrony replaces the stock Community app (`a0d7b954_chrony`, from `https://github.com/hassio-addons/repository`) as well. Both bind UDP 123 on the host, so stop the stock app before starting this one, and read the app's DOCS.md for its rollback.

## Per app, one at a time

1. **Back up.** Settings > System > Backups > Create backup > partial, with the old app selected.
   Also note the app's Configuration tab (YAML view) and Network tab.
2. **Copy its config folder** (if it has one) from the host: `/addon_configs/<old id>/`, to
   somewhere outside it, for example `/share/migrate/<slug>/`.
3. **Stop the old app.** Do not uninstall it yet; it is your rollback.
4. **Install the new app** from this repository. Paste the noted Configuration and Network values.
5. **Restore its config folder:** copy `/share/migrate/<slug>/` into `/addon_configs/<new id>/`.
   Data the app keeps in `/data` does not move by copying; use the app's own export or import
   where it has one, otherwise it starts empty.
6. **Update references:** automations, scripts and dashboards that name the old ID (for example
   `hassio.addon_start` / `addon_stdin`, or a URL with the old hostname or ingress path).
7. **Start and check** the new app. When it works, uninstall the old one and remove the old
   repository URL under Settings > Apps > App store > ⋮ > Repositories once nothing uses it.

**Rollback:** stop the new app, start the old one. If you already uninstalled the old one,
restore the partial backup from step 1.

## Apps that need extra care

- **technitium_dns:** if it serves house DNS, the switch is a DNS outage. Point the router or
  DHCP at a fallback resolver first, back up the Technitium settings from its web UI's Settings page,
  import them in the new app, check it answers, then point clients back.
- **app_kiosk:** a display that loads the old ingress URL needs the new one.
- **ha_soc_probe, ha_soc_terminal:** the HA SOC integration finds them by app name and slug suffix,
  so it follows the new IDs on its own. Do not run the old and new copy at the same time.

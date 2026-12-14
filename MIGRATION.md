# Moving an installed app to this repository

The Supervisor names an installed app `<repository hash>_<slug>`, where the hash is the first
8 hex digits of the SHA-1 of the repository URL. The same app from this repository is therefore a
**different app** to the Supervisor. It does not inherit the old one's options, its
`/addon_configs/<id>` folder, its `/data`, its internal hostname (`<id>` with `_` as `-`), or
its ingress URL. Installing both at once runs two copies.

| Slug | Old repository | Old ID | New ID |
| --- | --- | --- | --- |
| chrony | https://github.com/trooperthorn/ha_app_chrony | `64d0a946_chrony` | `dbe02451_chrony` |
| config_sync | https://github.com/trooperthorn/ha_app_config_sync | `7064ba90_config_sync` | `dbe02451_config_sync` |
| nuglance | https://github.com/trooperthorn/ha_app_dynglance | `71f7cda1_dynglance` | `dbe02451_nuglance` |
| grafana | https://github.com/trooperthorn/ha_app_grafana | `814681ae_grafana` | `dbe02451_grafana` |
| app_kiosk | https://github.com/trooperthorn/ha_app_kiosk | `b2ecadf4_app_kiosk` | `dbe02451_app_kiosk` |
| music_assistant_lm | https://github.com/trooperthorn/ha_app_music_assistant | `89d05e4f_music_assistant_lm` | `dbe02451_music_assistant_lm` |
| tar1090 | https://github.com/trooperthorn/ha_app_tar1090 | `fd92597f_tar1090` | `dbe02451_tar1090` |
| technitium_dns | https://github.com/trooperthorn/ha_app_technitium_dns | `df356322_technitium_dns` | `dbe02451_technitium_dns` |
| viofo_workbench | https://github.com/trooperthorn/ha_app_viofo | `b3028a13_viofo_workbench` | `dbe02451_viofo_workbench` |
| whisper_vulkan | https://github.com/trooperthorn/ha_app_whisper_vulkan | `e486d045_whisper_vulkan` | `dbe02451_whisper_vulkan` |
| ha_soc_probe | https://github.com/trooperthorn/ha_Int_soc | `9ddefa12_ha_soc_probe` | `dbe02451_ha_soc_probe` |
| ha_soc_terminal | https://github.com/trooperthorn/ha_Int_soc | `9ddefa12_ha_soc_terminal` | `dbe02451_ha_soc_terminal` |
| searxng | https://github.com/DDanii/HA-Add-ons-by-DDanii | `57fef649_searxng` | `dbe02451_searxng` |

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

- **technitium_dns:** use [the order below](#technitium_dns-install-before-you-stop-the-old-one),
  not the general steps above.
- **nuglance:** DynGlance was renamed to NuGlance and its slug changed, so the DynGlance that this
  repository used to list (`dbe02451_dynglance`) is a different app too, and no longer gets updates.
  Move it with the general steps, from `/addon_configs/dbe02451_dynglance/`, and rename
  `dynglance.yml` to `nuglance.yml` in the new folder. The app's docs have the details under
  "Moving from DynGlance".
- **app_kiosk:** a display that loads the old ingress URL needs the new one.
- **searxng:** replaces DDanii's app, whose author deprecated it. Copy `settings.yml` (and a changed
  `custom.sh`) from `/addon_configs/57fef649_searxng/` to `/addon_configs/dbe02451_searxng/`. The hub copy
  does not map host port 8080 by default; map it again in the Network tab if you used it.
- **ha_soc_probe, ha_soc_terminal:** the HA SOC integration finds them by app name and slug suffix,
  so it follows the new IDs on its own. Do not run the old and new copy at the same time.

## technitium_dns: install before you stop the old one

When Technitium is the DNS server for the Home Assistant host itself, the general order above
fails. Installing the app builds its image on the host, and the build downloads the Technitium
base image from Docker Hub. With the old Technitium stopped or removed, the host cannot look up
`registry-1.docker.io`, and the install fails with `lookup registry-1.docker.io: no such host`
in the Supervisor log. Installing does not start the app, so the new copy can be installed while
the old one still holds port 53.

1. **Back up.** In the old Technitium's web console, Settings > Backup Settings: download the
   backup file (zones, settings, block lists, users). Also make a partial Home Assistant backup
   with the old app selected.
2. **Install the new app** from this repository while the old one keeps running. Paste the old
   app's Configuration and Network values, but do not start it yet.
3. **Stop the old app.** DNS is down from here until step 4 finishes, so keep this short; to
   avoid the outage, point the router or DHCP at a fallback resolver first.
4. **Start the new app.** It starts with an empty configuration.
5. **Restore the settings:** in the new app's web console, Settings > Restore Settings, upload
   the file from step 1.
6. **Check it answers:** `nslookup home-assistant.io <host address>` from a LAN client, then
   point clients back if you used a fallback resolver.
7. **Uninstall the old app** only after the new one has answered for a while, then remove the
   old repository URL.

**Rollback:** stop the new app, start the old one. If the old one is already uninstalled,
point the router or DHCP at another resolver first, then restore the partial backup from step 1:
the restore may have to rebuild the app, and that needs DNS too.

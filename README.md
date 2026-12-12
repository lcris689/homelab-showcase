# Homelab Showcase

A sanitized, public explanation of Cristobal Lizarraga's private homelab architecture, security decisions, and verified milestones.

## Publication boundary

This repository is intentionally **documentation only**. It contains no operational configuration and provides no route into the private homelab.

Excluded from this public repository:

- credentials, keys, tokens, and API secrets;
- private or public network addresses;
- internal hostnames, ports, and service URLs;
- device identifiers, serial numbers, and MAC addresses;
- operator commands, deployment files, logs, and screenshots;
- media-library details and private monitoring data.

The operational repository remains private. The two repositories do not share Git history.

## Public architecture summary

The documented system uses a dedicated small-form-factor compute host, Proxmox virtualization, a Debian application guest, Docker Compose workloads, LAN-only household services, selective outbound VPN routing, and a separately staged NAS.

Claims are limited to verified milestones. NAS migration and restore testing remain explicitly in progress.

## Validate the public boundary

Run:

```bash
python scripts/check_public_boundary.py
```

The check rejects common private-address patterns, internal hostnames, loopback references, credential-like assignments, private-key markers, and accidental operational URL schemes in public content.

## Local preview

```bash
python -m http.server 4173
```

Then open the local preview in a browser.

## Deployment

GitHub Actions publishes the static site to GitHub Pages after every push to `main`. The workflow has read-only repository contents access and Pages deployment permissions only.

## License status

The repository is publicly viewable for portfolio review. No reuse license has been granted yet.

# TLS and Internal PKI – companion repository

Files for the course **TLS and Internal PKI** (German: *TLS und interne PKI*) by ITDrills.

The course is free to read on itdrills.com (English) and itdrills.de (German):

- Course (English): https://itdrills.com/books/interne-pki
- Course (German): https://itdrills.de/buecher/interne-pki

You build your own certificate authority on two Ubuntu 24.04 VMs: a root CA with OpenSSL, step-ca as the
intermediate that issues certificates, ACME with certbot, mutual TLS, revocation with CRL and OCSP, cert-manager and
trust-manager in a small k3s cluster, SSH certificates, and finally a competition with six broken connections.

## The lab

| VM | Role | Address in the course |
|---|---|---|
| `ca1` | client first, certificate authority (step-ca) from Day 7 on | `172.16.0.138` |
| `web1` | nginx, HAProxy, k3s; also keeps the encrypted root key | `172.16.0.22` |

Names such as `portal.internal`, `api.internal`, `app.internal` and `ca.internal` are entered in `/etc/hosts`.
Replace the addresses with your own.

## Files

One folder per day. If a file changes during a day, the versions are numbered in the order in which they appear in the
chapter. Days without a folder need no files.

| Folder | Topic | Files and where they go |
|---|---|---|
| `tag00` | Preparation | `ssh-config` → `~/.ssh/config`; `hosts.debian.tmpl` → `/etc/cloud/templates/` (keeps the names after a reboot) |
| `tag04` | TLS with nginx | `index.html` → `/var/www/portal/`; `portal-1.conf` to `portal-5.conf` → `/etc/nginx/sites-available/portal` |
| `tag05` | TLS with HAProxy | `haproxy-1.cfg` to `haproxy-6.cfg` → `/etc/haproxy/haproxy.cfg`; `index.html`: page of the impostor backend |
| `tag06` | Your own CA | `root.cnf`, `passamt.ext` → `~/ministerium` on web1; `portal.ext` → `~/passamt` on ca1 |
| `tag07` | step-ca | `ca.json` → `/etc/step-ca/config/`; `step-ca.service` → `/etc/systemd/system/`; `abfrage.py`: a client with its own CA list |
| `tag08` | ACME | `portal.conf` → `/etc/nginx/sites-available/portal`; `certbot.timer-override.conf` → `/etc/systemd/system/certbot.timer.d/override.conf` |
| `tag09` | Mutual TLS | `api-1.conf` to `api-3.conf` → `/etc/nginx/sites-available/api` |
| `tag10` | Revocation | `leaf.tpl`: step-ca template with the CRL address; `sperr.cnf` → `~/ministerium`; `api.conf` → `/etc/nginx/sites-available/api` |
| `tag11` | cert-manager | `k3s-config.yaml` → `/etc/rancher/k3s/config.yaml`; `traefik-config.yaml` → `/var/lib/rancher/k3s/server/manifests/`; `app.conf` → `/etc/nginx/sites-available/app`; the other files are Kubernetes manifests |
| `tag12` | SSH certificates | `passamt.conf` → `/etc/ssh/sshd_config.d/` |
| `tag13` | Operations | `portal-1.conf`, `portal-2.conf`: the diagnosis task and its solution |
| `tag14` | Competition | `runde1.conf` to `runde4.conf`, `runde5.yaml`, `runde6.conf`: **one planted fault each – do not read them before you play** |

`tag11/issuer.yaml` contains a placeholder for `caBundle`; Day 11 shows how to produce your own line.

The course explains every file step by step; the files are there to compare, not as a ready-made setup. Names and
comments are in German, as in the course.

**No keys, certificates or passwords are included.** You create all of them yourself. Never commit a private key.

## Versions (checked 2026-12-27)

Ubuntu 24.04.5 · OpenSSL 3.0.13 · curl 8.5.0 · nginx 1.24.0 · HAProxy 2.8.30 · step CLI 0.31.1 · step-ca 0.31.0 ·
certbot 2.9.0 · k3s v1.37.4+k3s1 · Helm 4.3.3 · cert-manager v1.22.0 · trust-manager v0.26.0

## License

MIT, except `tag00/hosts.debian.tmpl`: it is a modified copy of the cloud-init template `hosts.debian.tmpl` and keeps
cloud-init's dual license (Apache-2.0 or GPL-3.0).

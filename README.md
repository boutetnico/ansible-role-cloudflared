[![tests](https://github.com/boutetnico/ansible-role-cloudflared/workflows/Test%20ansible%20role/badge.svg)](https://github.com/boutetnico/ansible-role-cloudflared/actions?query=workflow%3A%22Test+ansible+role%22)
[![Ansible Galaxy](https://img.shields.io/badge/galaxy-boutetnico.cloudflared-blue.svg)](https://galaxy.ansible.com/boutetnico/cloudflared)

ansible-role-cloudflared
========================

This role installs [cloudflared](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/) and runs a remotely-managed Cloudflare Tunnel as a systemd service.

Requirements
------------

Ansible 2.15 or newer.

Supported Platforms
-------------------

- [Debian - 12 (Bookworm)](https://wiki.debian.org/DebianBookworm)
- [Debian - 13 (Trixie)](https://wiki.debian.org/DebianTrixie)
- [Ubuntu - 22.04 (Jammy Jellyfish)](http://releases.ubuntu.com/22.04/)
- [Ubuntu - 24.04 (Noble Numbat)](http://releases.ubuntu.com/24.04/)

Role Variables
--------------

| Variable                  | Required | Default                                          | Choices | Comments                                                           |
|---------------------------|----------|--------------------------------------------------|---------|--------------------------------------------------------------------|
| cloudflared_dependencies  | true     |                                                  | list    | See `defaults/main.yml`.                                           |
| cloudflared_apt_signed_by | true     | `https://pkg.cloudflare.com/cloudflare-main.gpg` | string  | APT repository key.                                                |
| cloudflared_apt_uris      | true     | `https://pkg.cloudflare.com/cloudflared`         | string  | APT repository.                                                    |
| cloudflared_package_state | true     | `present`                                        | string  | Use `latest` to upgrade.                                           |
| cloudflared_tunnel_token  | true     |                                                  | string  | Token of an existing tunnel. Keep it in Ansible Vault.             |
| cloudflared_environment   | false    | `{}`                                             | dict    | Extra `TUNNEL_*` variables, e.g. `TUNNEL_LOGLEVEL: warn`.          |
| cloudflared_ipv4_only     | false    | `false`                                          | bool    | Deny IPv6 sockets, so traffic always leaves from the IPv4 address. |

Dependencies
------------

None

Example Playbook
----------------

    - hosts: all
      roles:
        - role: ansible-role-cloudflared
          cloudflared_tunnel_token: "{{ vault_cloudflared_tunnel_token }}"

Testing
-------

    molecule test

License
-------

MIT

Author Information
------------------

[@boutetnico](https://github.com/boutetnico)

import pytest


@pytest.mark.parametrize("name", ["ca-certificates", "cloudflared", "python3-debian"])
def test_packages_are_installed(host, name):
    assert host.package(name).is_installed


@pytest.mark.parametrize(
    "path,mode",
    [
        ("/etc/cloudflared", 0o700),
        ("/etc/cloudflared/cloudflared.env", 0o600),
        ("/etc/systemd/system/cloudflared.service", 0o644),
    ],
)
def test_files_permissions(host, path, mode):
    file = host.file(path)
    assert file.exists
    assert file.user == "root"
    assert file.group == "root"
    assert file.mode == mode


def test_environment_file(host):
    env = host.file("/etc/cloudflared/cloudflared.env")
    assert env.contains("^TUNNEL_TOKEN=.")
    assert env.contains("^TUNNEL_EDGE=127.0.0.1:7844$")


def test_token_is_not_in_the_unit_or_process_list(host):
    token = host.run(
        "sed -n 's/^TUNNEL_TOKEN=//p' /etc/cloudflared/cloudflared.env"
    ).stdout.strip()
    assert token
    assert token not in host.run("systemctl cat cloudflared").stdout
    assert token not in host.run("cat /proc/[0-9]*/cmdline | tr '\\0' ' '").stdout


def test_service_is_running_and_stable(host):
    service = host.service("cloudflared")
    assert service.is_enabled
    assert service.is_running
    restarts = host.run("systemctl show -p NRestarts --value cloudflared")
    assert restarts.stdout.strip() == "0"


def test_service_does_not_run_as_root(host):
    pid = host.run("systemctl show -p MainPID --value cloudflared").stdout.strip()
    assert host.run(f"stat -c %U /proc/{pid}").stdout.strip() == "cloudflared"


def test_ipv4_only(host):
    families = host.run(
        "systemctl show -p RestrictAddressFamilies --value cloudflared"
    ).stdout
    assert "AF_INET " in families + " "
    assert "AF_INET6" not in families
    pid = host.run("systemctl show -p MainPID --value cloudflared").stdout.strip()
    assert pid != "0"
    assert host.run(f"ss -Htunlap -4 | grep -F 'pid={pid},'").rc == 0
    assert host.run(f"ss -Htunlap -6 | grep -F 'pid={pid},'").rc == 1


@pytest.mark.parametrize(
    "path",
    [
        "/etc/apt/sources.list.d/cloudflared.list",
        "/etc/systemd/system/cloudflared-update.service",
        "/etc/systemd/system/cloudflared-update.timer",
    ],
)
def test_manual_install_leftovers_are_removed(host, path):
    assert not host.file(path).exists


def test_self_update_timer_is_stopped(host):
    assert not host.service("cloudflared-update.timer").is_running

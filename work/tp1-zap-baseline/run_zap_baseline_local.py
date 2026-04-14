import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def http_get(url: str, timeout_s: int = 30) -> str:
    req = Request(url, method="GET")
    try:
        with urlopen(req, timeout=timeout_s) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except HTTPError as e:
        try:
            return e.read().decode("utf-8", errors="replace")
        except Exception:
            return ""


def zap_json(base: str, component: str, kind: str, name: str, params: dict | None = None) -> dict:
    q = ""
    if params:
        q = "?" + urlencode(params)
    url = f"{base}/JSON/{component}/{kind}/{name}/{q}"
    return json.loads(http_get(url))


def zap_other(base: str, component: str, kind: str, name: str, params: dict | None = None) -> str:
    q = ""
    if params:
        q = "?" + urlencode(params)
    url = f"{base}/OTHER/{component}/{kind}/{name}/{q}"
    return http_get(url)


def wait_for_zap(base: str, timeout_s: int = 180) -> str:
    last_err = None
    for _ in range(timeout_s):
        try:
            data = zap_json(base, "core", "view", "version")
            if "version" in data:
                return str(data["version"])
        except Exception as e:
            last_err = e
        time.sleep(1)
    raise RuntimeError(f"ZAP API not reachable after {timeout_s}s: {last_err}")


def wait_for_spider_done(base: str, scan_id: str, timeout_s: int = 300) -> None:
    for _ in range(timeout_s):
        status = zap_json(base, "spider", "view", "status", {"scanId": scan_id}).get("status", "0")
        try:
            if int(status) >= 100:
                return
        except Exception:
            pass
        time.sleep(2)
    raise RuntimeError("Spider did not finish in time")


def wait_for_passive_scan(base: str, timeout_s: int = 300) -> None:
    for _ in range(timeout_s):
        remaining = zap_json(base, "pscan", "view", "recordsToScan").get("recordsToScan", "0")
        try:
            if int(remaining) <= 0:
                return
        except Exception:
            return
        time.sleep(2)
    raise RuntimeError("Passive scan did not finish in time")


def main() -> int:
    base = Path(os.environ.get("BASE_DIR", Path(__file__).resolve().parents[2]))
    target = os.environ.get("TARGET_URL", "http://127.0.0.1:5000")
    zap_port = int(os.environ.get("ZAP_PORT", "8090"))
    zap_base = f"http://127.0.0.1:{zap_port}"

    tools_dir = base / "tools"
    zap_home = tools_dir / "zap" / "ZAP_2.17.0"
    jdk_dir = tools_dir / "jdk17" / "jdk-17.0.18+8"

    if not zap_home.exists():
        raise FileNotFoundError(f"Missing ZAP directory: {zap_home}")
    if not jdk_dir.exists():
        raise FileNotFoundError(f"Missing JDK directory: {jdk_dir}")

    java = jdk_dir / "bin" / "java.exe"
    zap_jar = zap_home / "zap-2.17.0.jar"
    if not java.exists():
        raise FileNotFoundError(f"Missing java.exe: {java}")
    if not zap_jar.exists():
        raise FileNotFoundError(f"Missing zap jar: {zap_jar}")

    preuves_dir = base / "preuves" / "zap"
    preuves_dir.mkdir(parents=True, exist_ok=True)
    zap_data = base / "work" / "tp1-zap-baseline" / ".zap-data"
    zap_data.mkdir(parents=True, exist_ok=True)
    zap_stdout = preuves_dir / "zap_daemon_out.txt"

    cmd = [
        str(java),
        "-Xmx1g",
        "-jar",
        str(zap_jar),
        "-daemon",
        "-port",
        str(zap_port),
        "-host",
        "127.0.0.1",
        "-dir",
        str(zap_data),
        "-config",
        "api.disablekey=true",
        "-config",
        "api.addrs.addr.name=.*",
        "-config",
        "api.addrs.addr.regex=true",
    ]

    with zap_stdout.open("w", encoding="utf-8") as out:
        proc = subprocess.Popen(cmd, stdout=out, stderr=out)

    try:
        version = wait_for_zap(zap_base)

        http_get(target)
        scan_id = str(zap_json(zap_base, "spider", "action", "scan", {"url": target}).get("scan", "0"))
        wait_for_spider_done(zap_base, scan_id)
        wait_for_passive_scan(zap_base)

        (preuves_dir / "zap_version.txt").write_text(version, encoding="utf-8")
        (preuves_dir / "baseline_report.html").write_text(
            zap_other(zap_base, "core", "other", "htmlreport"),
            encoding="utf-8",
        )
        (preuves_dir / "baseline_report.md").write_text(
            zap_other(zap_base, "core", "other", "mdreport"),
            encoding="utf-8",
        )

        alerts_payload = zap_json(zap_base, "core", "view", "alerts", {"baseurl": target})
        (preuves_dir / "alerts.json").write_text(json.dumps(alerts_payload, indent=2), encoding="utf-8")

        max_risk = 0
        for a in alerts_payload.get("alerts", []):
            try:
                max_risk = max(max_risk, int(a.get("risk", 0)))
            except Exception:
                pass
        return 1 if max_risk >= 2 else 0
    finally:
        try:
            proc.terminate()
            proc.wait(timeout=30)
        except Exception:
            pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

import json
import time
import paramiko

def _run_shell_cmd(shell, cmd, wait_time=0.8):
    """Sends a command to Cowrie's interactive shell and captures the terminal response."""
    shell.send(cmd + "\n")
    time.sleep(wait_time)
    output = ""
    while shell.recv_ready():
        output += shell.recv(4096).decode("utf-8", errors="ignore")
    return output

def run_static_validation(spec_path="config/honeypot_specs.json"):
    with open(spec_path, "r") as f:
        specs = json.load(f)

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    issues = []
    missing_bins = []
    score = 0
    total_checks = 3

    try:
        client.connect(
            specs["ssh_host"],
            port=specs["ssh_port"],
            username=specs["ssh_user"],
            password=specs.get("ssh_pass", ""),
            timeout=5,
            look_for_keys=False,
            allow_agent=False
        )

        shell = client.invoke_shell(term='xterm', width=80, height=24)
        time.sleep(1)  # Allow banner and prompt to load
        if shell.recv_ready():
            shell.recv(4096)  # Flush initial MOTD/prompt

        # Check 1: Hostname Check
        out_hostname = _run_shell_cmd(shell, "hostname")
        if any(bad in out_hostname.lower() for bad in specs["forbidden_hostnames"]):
            issues.append("Default Cowrie hostname ('svr04') detected in session")
        else:
            score += 1

        # Check 2: Binary Audit
        for binary in specs["required_binaries"]:
            out_bin = _run_shell_cmd(shell, f"which {binary}")
            out_lower = out_bin.lower()
            if "not found" in out_lower or "no " in out_lower or not out_bin.strip():
                # Direct call fallback
                out_direct = _run_shell_cmd(shell, binary)
                if "command not found" in out_direct.lower():
                    missing_bins.append(binary)

        if missing_bins:
            issues.append(f"Missing standard binaries on live target: {', '.join(missing_bins)}")
        else:
            score += 1

        # Check 3: CPU Info Signature Check
        out_cpu = _run_shell_cmd(shell, "cat /proc/cpuinfo", wait_time=1.0)
        if "core(tm)2 duo" in out_cpu.lower() or "e8200" in out_cpu.lower() or not out_cpu.strip():
            issues.append("Default Cowrie /proc/cpuinfo signature (Core2 Duo E8200) detected")
        else:
            score += 1

        shell.close()
        client.close()

    except Exception as e:
        issues.append(f"SSH Connection to Live Cowrie Failed: {str(e)}")
        return {
            "target": specs["target_name"],
            "realism_score_pct": 0.0,
            "issues_found": issues,
            "missing_binaries": specs["required_binaries"]
        }

    realism_percentage = round((score / total_checks) * 100, 1)

    return {
        "target": specs["target_name"],
        "realism_score_pct": realism_percentage,
        "issues_found": issues,
        "missing_binaries": missing_bins
    }
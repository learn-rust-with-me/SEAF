# T001 — Host readiness and approval record (draft)

Status: **PENDING_HOST_AND_OWNER_EVIDENCE**. The GitHub runner is not the user's deployment host. Do not infer readiness from CI or the following inventory.

## Read-only inventory

Bootstrap now includes a candidate Rust diagnostic command (CI verification pending on its source commit):

```sh
cargo run -p seaf-cli --locked --offline -- host-inventory
```

It reports OS/architecture, available process parallelism (not physical core count), total RAM KiB reported by Linux, root cgroup controller presence and whether the KVM path exists. It reads only fixed locations with bounded input, does not launch subprocesses, does not install anything, does not send information externally, and never prints hostnames, user names, raw paths or environment variables. It always reports `readiness=UNVERIFIED`, `autonomous_execution=false`, `disk_quota=UNVERIFIED` and `cgroup_enforcement=UNVERIFIED`. Missing/unsupported information is `unknown`. No actual KVM access, cgroup delegation or quota enforcement is established. On non-Linux, Linux-specific values are unknown. Extra arguments are rejected. The shell inventory below is still needed for free disk/filesystem and other host evidence. Use only after local toolchain installation and code review by the administrator; do not run on an unapproved host.

Run on the intended Linux host, as the intended non-privileged service account, from the authorized working directory. These commands do not install software, change OS settings, access secrets, or start workloads.

```sh
uname -srmo
printf 'online_cpus='; getconf _NPROCESSORS_ONLN
awk '/^MemTotal:/ {print "ram_total_kib=" $2}' /proc/meminfo
printf 'cgroup_fs='; stat -fc %T /sys/fs/cgroup
if [ -r /sys/fs/cgroup/cgroup.controllers ]; then
  printf 'cgroup_controllers='; cat /sys/fs/cgroup/cgroup.controllers
else
  printf 'cgroup_controllers=UNAVAILABLE\n'
fi
df -Pk . | awk 'NR==2 {print "workdir_available_kib=" $4}'
printf 'workdir_filesystem='; findmnt -n -o FSTYPE --target .
if [ -c /dev/kvm ] && [ -r /dev/kvm ] && [ -w /dev/kvm ]; then
  printf 'kvm_device=present_and_accessible_to_current_user\n'
else
  printf 'kvm_device=unavailable_or_inaccessible\n'
fi
```

Share only these selected outputs; do not send hostname, IPs, serial numbers, user identities, credentials, environment dumps or unrelated configuration. If a command is absent, report UNKNOWN rather than installing or elevating privileges automatically. Device access is not evidence of a working or securely configured microVM. Root cgroup controllers are not proof of delegated control or enforcement for the SEAF service.

## Proposed reference envelope (not an observed configuration)
| Field | Proposed |
|---|---|
| OS | Linux CPU-only |
| Host memory | 16 GiB assumption, verify |
| Managed worker CPU ceiling | 2 logical CPU equivalents |
| Managed worker RAM | 4 GiB |
| Managed worker disk | 20 GiB |
| Wall time / daily CPU | 30 min/job / 4 CPU-core-hours/day |
| Concurrency | 1 worker |
| Cloud API budget | 0 until explicitly granted |

Budget includes managed descendants and related local model workload; reserve host headroom. Inventory must identify available controllers, filesystem and storage; US1/US2 later require delegated CPU, memory, process, time and disk enforcement plus kill/recovery drills. If controls cannot be enforced, remain BLOCKED. No automatic host, kernel, firmware, account or permission change.

## Owner acceptance (not filled by AI)
| Item | Required evidence | Status |
|---|---|---|
| Constitution and MVP scope | Explicit owner approval, reviewed revision | Pending |
| Target host | Sanitized inventory and authorized service identity/role confirmation | Pending |
| Resource envelope | Explicit approved limits, reserve for primary workloads | Pending |
| Provider/data policy | Allowed providers/data boundaries; zero API budget until approval | Pending |
| T002 Specify | Reviewed pinned CLI setup and analyze results | Pending |
| T005 GitHub governance | Independently verified main ruleset, named checks, applicable reviews and separated owner/development credentials | Pending |

The solo owner can provide administrative decisions personally; AI cannot fill those decisions. Selecting a governance model is not evidence of host readiness or approval of resource defaults. This checklist is not a signed approval or an implementation of any security mechanism. Update T001/T002/T005 only after their actual evidence is recorded. Bootstrap CI was verified on efe72ea via run 48244643313; no deployment or autonomous execution has been authorized.

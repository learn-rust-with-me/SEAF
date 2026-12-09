use std::process::{Command, Output};

fn run(args: &[&str]) -> Output {
    Command::new(env!("CARGO_BIN_EXE_seaf"))
        .args(args)
        .output()
        .expect("run seaf bootstrap")
}

#[test]
fn help_is_read_only() {
    let result = run(&["--help"]);
    assert!(result.status.success());
    assert!(String::from_utf8_lossy(&result.stdout).contains("disabled"));
}

#[test]
fn no_arguments_show_help() {
    let result = run(&[]);
    assert!(result.status.success());
    assert!(String::from_utf8_lossy(&result.stdout).contains("Usage:"));
}

#[test]
fn version_reports_package_version() {
    let result = run(&["--version"]);
    assert!(result.status.success());
    assert_eq!(
        String::from_utf8_lossy(&result.stdout).trim(),
        concat!("seaf ", env!("CARGO_PKG_VERSION"))
    );
}

#[test]
fn status_explicitly_reports_execution_disabled() {
    let result = run(&["status"]);
    assert!(result.status.success());
    let text = String::from_utf8_lossy(&result.stdout);
    assert!(text.contains("state=BLOCKED"));
    assert!(text.contains("autonomous_execution=false"));
}

#[test]
fn commands_and_extra_arguments_are_denied() {
    for args in [
        &["run"][..],
        &["self-evolve"][..],
        &["job", "submit"][..],
        &["release"][..],
        &["status", "--enable"][..],
        &["host-inventory", "--enable"][..],
        &["host-inventory", "/etc/passwd"][..],
    ] {
        let result = run(args);
        assert_eq!(result.status.code(), Some(78));
        assert!(String::from_utf8_lossy(&result.stderr).contains("BLOCKED"));
    }
}

#[test]
fn host_inventory_never_asserts_readiness_or_execution() {
    let result = run(&["host-inventory"]);
    assert!(result.status.success());
    let text = String::from_utf8_lossy(&result.stdout);
    assert!(text.lines().any(|line| line == "readiness=UNVERIFIED"));
    assert!(
        text.lines()
            .any(|line| line == "autonomous_execution=false")
    );
    assert!(text.lines().any(|line| line == "disk_quota=UNVERIFIED"));
    assert!(
        text.lines()
            .any(|line| line == "cgroup_enforcement=UNVERIFIED")
    );
    assert!(text.lines().any(|line| line.starts_with("os=")));
    assert!(
        text.lines()
            .any(|line| line.starts_with("available_parallelism="))
    );
    assert!(text.lines().all(|line| {
        let Some((key, _)) = line.split_once('=') else {
            return false;
        };
        matches!(
            key,
            "readiness"
                | "autonomous_execution"
                | "os"
                | "arch"
                | "available_parallelism"
                | "ram_total_kib"
                | "cgroup_cpu"
                | "cgroup_memory"
                | "cgroup_io"
                | "cgroup_pids"
                | "kvm_path_present"
                | "disk_quota"
                | "cgroup_enforcement"
        )
    }));
}

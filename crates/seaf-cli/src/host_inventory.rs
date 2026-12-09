//! Read-only T001 inventory. This is not a resource governor or authorization gate.
use std::{
    fs::{self, File},
    io::{ErrorKind, Read},
    thread,
};

const READ_LIMIT: u64 = 64 * 1024;
const CONTROLLERS: [&str; 4] = ["cpu", "memory", "io", "pids"];

fn read_bounded(path: &str) -> Option<String> {
    let mut bytes = Vec::new();
    File::open(path)
        .ok()?
        .take(READ_LIMIT + 1)
        .read_to_end(&mut bytes)
        .ok()?;
    if bytes.len() as u64 > READ_LIMIT {
        return None;
    }
    String::from_utf8(bytes).ok()
}

fn parse_mem_total(input: &str) -> Option<u64> {
    let mut lines = input
        .lines()
        .filter_map(|line| line.strip_prefix("MemTotal:"));
    let mut fields = lines.next()?.split_ascii_whitespace();
    let number = fields.next()?;
    if number.is_empty() || !number.bytes().all(|byte| byte.is_ascii_digit()) {
        return None;
    }
    let value = number.parse::<u64>().ok()?;
    if value == 0
        || value.checked_mul(1024).is_none()
        || fields.next() != Some("kB")
        || fields.next().is_some()
        || lines.next().is_some()
    {
        return None;
    }
    Some(value)
}

fn parse_controllers(input: &str) -> Option<[bool; 4]> {
    let mut present = [false; 4];
    for token in input.split_ascii_whitespace() {
        if token.len() > 32
            || !token
                .bytes()
                .all(|byte| byte.is_ascii_lowercase() || byte.is_ascii_digit() || byte == b'_')
        {
            return None;
        }
        if let Some(index) = CONTROLLERS.iter().position(|name| *name == token) {
            if present[index] {
                return None;
            }
            present[index] = true;
        }
    }
    Some(present)
}

fn presence(value: Option<bool>) -> &'static str {
    match value {
        Some(true) => "present",
        Some(false) => "absent",
        None => "unknown",
    }
}

fn number(value: Option<u64>) -> String {
    value.map_or_else(|| "unknown".to_owned(), |value| value.to_string())
}

fn kvm_path_present() -> Option<bool> {
    match fs::metadata("/dev/kvm") {
        Ok(_) => Some(true),
        Err(error) if error.kind() == ErrorKind::NotFound => Some(false),
        Err(_) => None,
    }
}

pub(crate) fn print_report() {
    let linux = std::env::consts::OS == "linux";
    let memory = if linux {
        read_bounded("/proc/meminfo").and_then(|input| parse_mem_total(&input))
    } else {
        None
    };
    let controllers = if linux {
        read_bounded("/sys/fs/cgroup/cgroup.controllers")
            .and_then(|input| parse_controllers(&input))
    } else {
        None
    };
    let parallelism = thread::available_parallelism()
        .ok()
        .and_then(|value| u64::try_from(value.get()).ok());
    println!("readiness=UNVERIFIED");
    println!("autonomous_execution=false");
    println!("os={}", std::env::consts::OS);
    println!("arch={}", std::env::consts::ARCH);
    println!("available_parallelism={}", number(parallelism));
    println!("ram_total_kib={}", number(memory));
    for (index, name) in CONTROLLERS.iter().enumerate() {
        println!(
            "cgroup_{name}={}",
            presence(controllers.map(|values| values[index]))
        );
    }
    println!(
        "kvm_path_present={}",
        presence(if linux { kvm_path_present() } else { None })
    );
    println!("disk_quota=UNVERIFIED");
    println!("cgroup_enforcement=UNVERIFIED");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn memory_parser_reads_only_total() {
        assert_eq!(
            parse_mem_total("MemFree: 42 kB\nMemTotal: 16777216 kB\n"),
            Some(16_777_216)
        );
    }

    #[test]
    fn memory_parser_rejects_missing_zero_or_bad_unit() {
        for input in [
            "MemFree: 4 kB",
            "MemTotal: 0 kB",
            "MemTotal: 4 MB",
            "MemTotal: -1 kB",
            "MemTotal: +1 kB",
            "MemTotal: 4 kB extra",
        ] {
            assert_eq!(parse_mem_total(input), None);
        }
    }

    #[test]
    fn memory_parser_rejects_duplicate_and_overflow() {
        assert_eq!(parse_mem_total("MemTotal: 1 kB\nMemTotal: 2 kB"), None);
        assert_eq!(parse_mem_total("MemTotal: 18446744073709551615 kB"), None);
        assert_eq!(parse_mem_total("MemTotal: 18446744073709551616 kB"), None);
    }

    #[test]
    fn controller_parser_reports_only_fixed_names() {
        assert_eq!(
            parse_controllers("cpuset cpu io memory hugetlb pids\n"),
            Some([true, true, true, true])
        );
        assert_eq!(
            parse_controllers("cpu pids"),
            Some([true, false, false, true])
        );
    }

    #[test]
    fn controller_parser_handles_empty_or_unknown_names() {
        assert_eq!(parse_controllers(""), Some([false; 4]));
        assert_eq!(parse_controllers("future_controller"), Some([false; 4]));
    }

    #[test]
    fn controller_parser_rejects_bad_or_duplicate_tokens() {
        assert_eq!(parse_controllers("cpu cpu"), None);
        assert_eq!(parse_controllers("cpu ../path"), None);
        assert_eq!(parse_controllers("CPU"), None);
        assert_eq!(parse_controllers(&"a".repeat(33)), None);
    }

    #[test]
    fn unknown_values_remain_unknown() {
        assert_eq!(presence(None), "unknown");
        assert_eq!(presence(Some(false)), "absent");
        assert_eq!(presence(Some(true)), "present");
        assert_eq!(number(None), "unknown");
        assert_eq!(number(Some(4)), "4");
    }
}

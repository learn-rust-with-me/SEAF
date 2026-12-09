//! Read-only bootstrap CLI; does not authorize or run any job.
#![forbid(unsafe_code)]

mod host_inventory;

use std::{ffi::OsStr, process::ExitCode};

fn help() {
    println!("SEAF bootstrap");
    println!("Usage: seaf [status | host-inventory | --version | --help]");
    println!("Job execution, provider access and release are disabled.");
}

fn blocked() -> ExitCode {
    eprintln!("BLOCKED: unsupported command; bootstrap only");
    ExitCode::from(78)
}

fn main() -> ExitCode {
    let mut args = std::env::args_os().skip(1);
    let command = args.next();
    if args.next().is_some() {
        return blocked();
    }
    match command.as_deref().and_then(OsStr::to_str) {
        None if command.is_none() => {
            help();
            ExitCode::SUCCESS
        }
        Some("--help" | "-h") => {
            help();
            ExitCode::SUCCESS
        }
        Some("--version" | "-V") => {
            println!("seaf {}", env!("CARGO_PKG_VERSION"));
            ExitCode::SUCCESS
        }
        Some("host-inventory") => {
            host_inventory::print_report();
            ExitCode::SUCCESS
        }
        Some("status") => {
            println!("state=BLOCKED");
            println!("autonomous_execution=false");
            println!("reason=BOOTSTRAP_ONLY");
            ExitCode::SUCCESS
        }
        _ => blocked(),
    }
}

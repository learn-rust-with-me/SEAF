//! Bootstrap placeholder. No authority, network or execution capability.
#![forbid(unsafe_code)]

use std::process::ExitCode;

fn main() -> ExitCode {
    eprintln!("BLOCKED: seaf-verifier is not implemented; bootstrap only");
    ExitCode::from(78)
}

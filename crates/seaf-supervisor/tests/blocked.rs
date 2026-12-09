use std::process::Command;

#[test]
fn supervisor_cannot_start_at_bootstrap() {
    let result = Command::new(env!("CARGO_BIN_EXE_seaf-supervisor"))
        .output()
        .expect("run bootstrap executable");
    assert_eq!(result.status.code(), Some(78));
    assert!(String::from_utf8_lossy(&result.stderr).contains("BLOCKED"));
}

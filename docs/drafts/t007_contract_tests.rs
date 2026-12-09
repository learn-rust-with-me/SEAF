// T007 draft, deliberately outside Cargo test discovery.
// Proposed API only. No operational authority, no observed RED/GREEN.
// Move into crates/seaf-contracts/tests only after applicable acceptance.
use seaf_contracts::{JobId, JobKind, Sha256Digest, SchemaVersion, validate_text, validate_payload, validate_expiry, parse_quantity};

#[test]
fn cv01_canonical_shape() {
    assert!(SchemaVersion::try_from(1_u32).is_ok());
    assert!(JobId::parse("00000000-0000-4000-8000-000000000001").is_ok());
    assert!(JobKind::parse("app").is_ok());
}
#[test]
fn cv02_unknown_schema() {
    for n in [0, 2, u32::MAX] {
        assert!(SchemaVersion::try_from(n).is_err());
    }
}
#[test]
fn cv03_unknown_kind() {
    for value in ["", "APP", "unknown"] {
        assert!(JobKind::parse(value).is_err());
    }
}
#[test]
fn cv04_invalid_uuid() {
    for value in ["", "../outside", "00000000-0000-4000-8000-00000000000G",
        "00000000-0000-1000-8000-000000000001", "00000000-0000-4000-7000-000000000001"] {
        assert!(JobId::parse(value).is_err());
    }
}
#[test]
fn cv05_byte_boundaries() {
    assert!(validate_text(&vec![b'a'; 256]).is_ok());
    assert!(validate_text(&vec![b'a'; 257]).is_err());
    assert!(validate_text(&[0xff]).is_err());
    assert!(validate_payload(&vec![0; 65536]).is_ok());
    assert!(validate_payload(&vec![0; 65537]).is_err());
}
#[test]
fn cv06_digest_shape() {
    assert!(Sha256Digest::parse("sha256", &"a".repeat(64)).is_ok());
    assert!(Sha256Digest::parse("sha1", &"a".repeat(40)).is_err());
    for value in ["a".repeat(63), "A".repeat(64), "g".repeat(64)] {
        assert!(Sha256Digest::parse("sha256", &value).is_err());
    }
}
#[test]
fn cv07_exclusive_expiry() {
    assert!(validate_expiry(1000, 999).is_err());
    assert!(validate_expiry(1000, 1000).is_err());
    assert!(validate_expiry(1000, 1001).is_ok());
}
#[test]
fn cv08_quantity_range() {
    assert!(parse_quantity("-1").is_err());
    assert!(parse_quantity("18446744073709551616").is_err());
    assert_eq!(parse_quantity("18446744073709551615").unwrap(), u64::MAX);
}

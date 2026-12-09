"""Read-only prototype for externally signed SEAF review receipts.

NOT an operational permission grant or trusted gate while checked into a candidate
branch. Owner must review/pin and run outside candidate write access. No secrets,
network, code execution from candidate, merge or deployment is supported.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

REPO = 'learn-rust-with-me/SEAF'
CHECKS = frozenset({
    'Specification integrity', 'Rust locked build and tests',
    'Dependency security', 'Secret scanning',
})
SIGNABLE = frozenset({
    'schema_version', 'repository', 'pr_number', 'head_sha', 'base_sha',
    'policy_sha256', 'evaluator_sha256', 'fixtures_sha256', 'evidence_sha256',
    'checks', 'issued_at', 'expires_at', 'decision',
})
POLICY_FIELDS = frozenset({
    'schema_version', 'repository', 'public_key_ed25519_hex',
    'policy_sha256', 'evaluator_sha256', 'fixtures_sha256',
    'max_receipt_age_seconds',
})
HEX40 = re.compile(r'[0-9a-f]{40}\Z')
HEX64 = re.compile(r'[0-9a-f]{64}\Z')
HEX128 = re.compile(r'[0-9a-f]{128}\Z')
MAX_BYTES = 65536


def canonical(statement):
    return json.dumps(statement, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True, allow_nan=False).encode('ascii')


def verify_receipt(policy, receipt, evidence_bytes, expected_head, expected_base, now):
    """Check signature + exact contextual bindings; return fail-closed issues."""
    errors = []
    def require(condition, reason):
        if not condition:
            errors.append(reason)

    if not isinstance(policy, dict) or set(policy) != POLICY_FIELDS:
        return ['INVALID_TRUSTED_POLICY']
    if not isinstance(receipt, dict) or set(receipt) != {'statement', 'signature_ed25519_hex'}:
        return ['INVALID_RECEIPT']
    s = receipt['statement']
    if not isinstance(s, dict) or set(s) != SIGNABLE:
        return ['INVALID_STATEMENT']
    require(policy['schema_version'] == 1, 'UNSUPPORTED_TRUSTED_POLICY_VERSION')
    require(s['schema_version'] == 1, 'UNSUPPORTED_STATEMENT_VERSION')
    require(policy['repository'] == REPO and s['repository'] == REPO, 'REPOSITORY_MISMATCH')
    require(type(s['pr_number']) is int and s['pr_number'] == 1, 'PR_MISMATCH')
    for field, value in [('head_sha', expected_head), ('base_sha', expected_base)]:
        require(isinstance(s[field], str) and bool(HEX40.fullmatch(s[field])) and s[field] == value,
                field.upper() + '_MISMATCH')
    for field in ('policy_sha256', 'evaluator_sha256', 'fixtures_sha256'):
        require(isinstance(policy[field], str) and bool(HEX64.fullmatch(policy[field])) and
                s[field] == policy[field], field.upper() + '_MISMATCH')
    digest = hashlib.sha256(evidence_bytes).hexdigest()
    require(isinstance(s['evidence_sha256'], str) and s['evidence_sha256'] == digest,
            'EVIDENCE_DIGEST_MISMATCH')
    checks = s['checks']
    valid_checks = isinstance(checks, list) and len(checks) == len(CHECKS) and all(
        isinstance(check, dict) and set(check) == {'name','status','conclusion','integration_id'} and
        check.get('name') in CHECKS and check.get('status') == 'completed' and
        check.get('conclusion') == 'success' and
        type(check.get('integration_id')) is int and check['integration_id'] == 15368
        for check in checks)
    require(valid_checks and {c['name'] for c in checks} == CHECKS, 'CHECK_BUNDLE_INVALID')
    require(s['decision'] == 'EVIDENCE_REVIEW_ACCEPTED', 'DECISION_NOT_ACCEPTED')
    max_age = policy['max_receipt_age_seconds']
    require(type(max_age) is int and 0 < max_age <= 86400, 'MAX_AGE_INVALID')
    issued, expiry = s['issued_at'], s['expires_at']
    require(type(now) is int and type(issued) is int and type(expiry) is int and
            issued <= now < expiry and issued < expiry and expiry - issued <= max_age,
            'RECEIPT_STALE_OR_FUTURE')
    try:
        key_hex = policy['public_key_ed25519_hex']
        signature_hex = receipt['signature_ed25519_hex']
        if not isinstance(key_hex, str) or not HEX64.fullmatch(key_hex):
            raise ValueError('bad public key encoding')
        if not isinstance(signature_hex, str) or not HEX128.fullmatch(signature_hex):
            raise ValueError('bad signature encoding')
        key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(key_hex))
        key.verify(bytes.fromhex(signature_hex), canonical(s))
    except (ValueError, TypeError, InvalidSignature):
        errors.append('SIGNATURE_INVALID')
    return sorted(set(errors))


def read_json_file(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError('missing/symlink file')
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError('oversized JSON')
    def distinct(items):
        obj = {}
        for k, v in items:
            if k in obj:
                raise ValueError('duplicate JSON key')
            obj[k] = v
        return obj
    return json.loads(data.decode('utf-8'), object_pairs_hook=distinct)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('trusted-dir', 'candidate-dir', 'head', 'base'):
        parser.add_argument('--' + name, required=True)
    args = parser.parse_args()
    try:
        candidate = Path(args.candidate_dir).resolve(strict=True)
        trusted = Path(args.trusted_dir).resolve(strict=True)
        if trusted.is_relative_to(candidate) or trusted == candidate:
            raise ValueError('trusted files inside candidate checkout')
        if not trusted.is_dir() or not HEX40.fullmatch(args.head) or not HEX40.fullmatch(args.base):
            raise ValueError('invalid paths/digests')
        policy = read_json_file(trusted / 'trusted-policy.json')
        receipt = read_json_file(trusted / 'review-receipt.json')
        evidence_file = trusted / 'review-evidence.json'
        if evidence_file.is_symlink() or not evidence_file.is_file():
            raise ValueError('missing/symlink evidence')
        evidence = evidence_file.read_bytes()
        if len(evidence) > MAX_BYTES:
            raise ValueError('oversized evidence')
        issues = verify_receipt(policy, receipt, evidence, args.head, args.base, int(time.time()))
    except (OSError, TypeError, ValueError, KeyError, UnicodeError, json.JSONDecodeError):
        print('BLOCKED: UNTRUSTED_OR_INVALID_INPUT')
        return 2
    for issue in issues:
        print('BLOCKED:', issue)
    if issues:
        return 1
    print('SIGNED_RECEIPT_INTEGRITY_VALID_NOT_MERGE_AUTHORIZATION')
    print('OWNER_MUST_VERIFY_EXTERNAL_TRUST_AND_ACTUAL_ENFORCEMENT')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

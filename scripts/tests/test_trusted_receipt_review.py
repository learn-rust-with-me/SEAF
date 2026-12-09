import copy
import hashlib
import sys
import unittest
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trusted_receipt_review import (canonical, verify_receipt, REPO, CHECKS)

HEAD = '1'*40
BASE = '2'*40
NOW = 1796800000
EVIDENCE = b'{"independently_reviewed":true}'


def setup():
    key = Ed25519PrivateKey.generate()
    public = key.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw).hex()
    trusted = {
        'schema_version':1, 'repository': REPO,
        'public_key_ed25519_hex':public,
        'policy_sha256':'a'*64, 'evaluator_sha256':'b'*64,
        'fixtures_sha256':'c'*64, 'max_receipt_age_seconds':3600,
    }
    statement = {
        'schema_version':1, 'repository':REPO, 'pr_number':1,
        'head_sha':HEAD, 'base_sha':BASE,
        'policy_sha256':'a'*64, 'evaluator_sha256':'b'*64,
        'fixtures_sha256':'c'*64, 'evidence_sha256':hashlib.sha256(EVIDENCE).hexdigest(),
        'checks':[{'name':name,'status':'completed','conclusion':'success','integration_id':15368}
                  for name in sorted(CHECKS)],
        'issued_at':NOW-60, 'expires_at':NOW+300,
        'decision':'EVIDENCE_REVIEW_ACCEPTED',
    }
    return key, trusted, statement


def signature(key, statement):
    return {'statement':copy.deepcopy(statement),
            'signature_ed25519_hex':key.sign(canonical(statement)).hex()}


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.key, self.policy, self.statement = setup()
        self.receipt = signature(self.key, self.statement)
    def audit(self):
        return verify_receipt(self.policy,self.receipt,EVIDENCE,HEAD,BASE,NOW)
    def test_valid_ephemeral_signed_fixture(self):
        self.assertEqual(self.audit(),[])
    def test_unsigned_candidate_can_not_forge(self):
        self.receipt['signature_ed25519_hex']='00'*64
        self.assertIn('SIGNATURE_INVALID',self.audit())
    def test_changed_head(self):
        self.receipt['statement']['head_sha']='3'*40
        self.assertIn('HEAD_SHA_MISMATCH',self.audit())
        self.assertIn('SIGNATURE_INVALID',self.audit())
    def test_changed_base(self):
        self.receipt['statement']['base_sha']='3'*40
        self.assertIn('BASE_SHA_MISMATCH',self.audit())
    def test_changed_policy_digest(self):
        self.policy['policy_sha256']='f'*64
        self.assertIn('POLICY_SHA256_MISMATCH',self.audit())
    def test_changed_evaluator_digest(self):
        self.policy['evaluator_sha256']='f'*64
        self.assertIn('EVALUATOR_SHA256_MISMATCH',self.audit())
    def test_changed_fixtures_digest(self):
        self.policy['fixtures_sha256']='f'*64
        self.assertIn('FIXTURES_SHA256_MISMATCH',self.audit())
    def test_changed_evidence_bytes(self):
        self.assertIn('EVIDENCE_DIGEST_MISMATCH',verify_receipt(
            self.policy,self.receipt,EVIDENCE+b'!',HEAD,BASE,NOW))
    def test_forged_extra_approval_field(self):
        self.receipt['statement']['authorized_to_merge']=True
        self.assertEqual(self.audit(),['INVALID_STATEMENT'])
    def test_wrong_integration_id(self):
        self.receipt['statement']['checks'][0]['integration_id']=7
        self.assertIn('CHECK_BUNDLE_INVALID',self.audit())
    def test_missing_check(self):
        self.receipt['statement']['checks'].pop()
        self.assertIn('CHECK_BUNDLE_INVALID',self.audit())
    def test_duplicate_check(self):
        self.receipt['statement']['checks'][0]['name']=self.receipt['statement']['checks'][1]['name']
        self.assertIn('CHECK_BUNDLE_INVALID',self.audit())
    def test_failed_check(self):
        self.receipt['statement']['checks'][0]['conclusion']='failure'
        self.assertIn('CHECK_BUNDLE_INVALID',self.audit())
    def test_expired_receipt(self):
        self.assertIn('RECEIPT_STALE_OR_FUTURE',verify_receipt(
            self.policy,self.receipt,EVIDENCE,HEAD,BASE,NOW+3600))
    def test_receipt_issued_in_future(self):
        self.assertIn('RECEIPT_STALE_OR_FUTURE',verify_receipt(
            self.policy,self.receipt,EVIDENCE,HEAD,BASE,NOW-900))
    def test_max_age_exceeded(self):
        self.policy['max_receipt_age_seconds']=10
        self.assertIn('RECEIPT_STALE_OR_FUTURE',self.audit())
    def test_unknown_repository(self):
        self.policy['repository']='attacker/repo'
        self.assertIn('REPOSITORY_MISMATCH',self.audit())
    def test_unknown_decision(self):
        self.receipt['statement']['decision']='MERGE_NOW'
        self.assertIn('DECISION_NOT_ACCEPTED',self.audit())
    def test_unexpected_policy_fields(self):
        self.policy['trusted']=True
        self.assertEqual(self.audit(),['INVALID_TRUSTED_POLICY'])
    def test_fake_public_key(self):
        other=Ed25519PrivateKey.generate().public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
        self.policy['public_key_ed25519_hex']=other
        self.assertIn('SIGNATURE_INVALID',self.audit())


if __name__=='__main__':
    unittest.main()

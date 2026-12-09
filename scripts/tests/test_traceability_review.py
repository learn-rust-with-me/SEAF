import copy
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from traceability_review import inspect, _take_ids


def example():
    spec = '\n'.join(
        [f'### User Story {i} - Example\n**Independent Test**: Example\n**Acceptance Scenarios**: Example'
         for i in range(1, 9)] +
        [f'- **FR-{i:03d}**: MUST reject any unauthorized write or action.' for i in range(1, 21)] +
        [f'- **SC-{i:03d}**: Verify safe and repeatable property with evidence.' for i in range(1, 11)])
    tasks = '\n'.join([f'- [{"x" if i == 3 else " "}] T{i:03d} [US{i-14}] task' if 15 <= i <= 22
                       else f'- [{"x" if i == 3 else " "}] T{i:03d} task' for i in range(1, 59)])
    rows = []
    for i in range(1, 9):
        rows.append(f'| US{i} | FR-001-020 | SC-001-010 | T{i+14:03d} |')
    rows.append('| Shared | FR-001-020 | SC-001-010 | T001-058 |')
    tasks += '\n## Traceability\n' + '\n'.join(rows) + '\n## Implementation Strategy\n'
    matrix = '\n'.join(f'| CV-{i:02d} | input | reject | T007/T008 |' for i in range(1, 26))
    fixtures = {'cases': [{'id':f'CV-{i:02d}', 'task_refs':['T007','T008'], 'vectors':[{'input':{},'expect':'reject'}]} for i in range(1, 15)]}
    evidence = 'T003 https://github.com/learn-rust-with-me/SEAF/actions/runs/1234'
    return [spec,tasks,matrix,fixtures,evidence]


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = example()

    def check(self):
        return inspect(*self.data)

    def test_synthetic_valid(self):
        self.assertEqual(self.check(), [])

    def test_expand_shorthand(self):
        self.assertEqual(_take_ids('FR-001-004,019-020','FR'),
                         ['FR-001','FR-002','FR-003','FR-004','FR-019','FR-020'])
        self.assertEqual(_take_ids('T011-013,T056','T'), ['T011','T012','T013','T056'])

    def test_missing_requirement_definition(self):
        self.data[0] = self.data[0].replace('- **FR-004**: MUST reject any unauthorized write or action.', '')
        self.assertIn('SPEC_IDENTIFIERS_FR', self.check())

    def test_story_missing_acceptance(self):
        self.data[0] = self.data[0].replace('**Independent Test**: Example', '', 1)
        self.assertIn('STORY_ACCEPTANCE_MISSING: US1', self.check())

    def test_duplicate_task(self):
        self.data[1] += '\n- [ ] T003 bad duplicate'
        self.assertIn('TASK_IDENTIFIERS', self.check())

    def test_missing_story_row(self):
        self.data[1] = self.data[1].replace('| US1 | FR-001-020 | SC-001-010 | T015 |', '')
        self.assertIn('TRACEABILITY_ROWS', self.check())

    def test_missing_fixture_id(self):
        self.data[3]['cases'].pop(3)
        self.assertIn('FIXTURE_ID_COVERAGE', self.check())

    def test_empty_fixture_vectors(self):
        self.data[3]['cases'][0]['vectors'] = []
        self.assertIn('FIXTURE_VECTORS: CV-01', self.check())

    def test_wrong_task_mapping(self):
        self.data[3]['cases'][0]['task_refs']=['T099']
        self.assertIn('FIXTURE_TASK_MAPPING: CV-01', self.check())

    def test_missing_evidence_reference(self):
        self.data[4] = 'https://github.com/learn-rust-with-me/SEAF/actions/runs/1234'
        self.assertIn('MISSING_EVIDENCE_POINTER: T003', self.check())

    def test_missing_ci_link(self):
        self.data[4] = 'T003 documented, CI maybe'
        self.assertIn('MISSING_CI_EVIDENCE_LINK', self.check())

    def test_invalid_requirement_mapping(self):
        self.data[1] = self.data[1].replace('FR-001-020','FR-001-099',1)
        self.assertIn('UNKNOWN_TRACEABILITY_REFERENCE: US1 FR', self.check())

    def test_missing_matrix_row(self):
        self.data[2] = self.data[2].replace('| CV-07 | input | reject | T007/T008 |','')
        self.assertIn('VALIDATION_MATRIX_IDS', self.check())

    def test_unknown_matrix_task(self):
        self.data[2] = self.data[2].replace('| CV-01 | input | reject | T007/T008 |','| CV-01 | input | reject | T099 |')
        self.assertIn('VALIDATION_MATRIX_MAPPING: CV-01', self.check())

    def test_unknown_task_story_label(self):
        self.data[1] = self.data[1].replace('T015 [US1] task','T015 [US2] task')
        self.assertIn('STORY_TASK_MISMATCH: US2', self.check())


    def test_canonical_field_exact_citation(self):
        self.data[1] = self.data[1].replace('T008 task', 'T008 validate Approval.expiry')
        model = '| Approval.expiry | UTC Unix seconds exclusive | T008/T029 |'
        self.assertEqual(inspect(*self.data, data_model=model), [])

    def test_canonical_field_without_implementing_citation(self):
        model = '| Approval.expiry | UTC Unix seconds exclusive | T008/T029 |'
        self.assertIn('CANONICAL_FIELD_NOT_CITED_BY_IMPLEMENTING_TASK: Approval.expiry',
                      inspect(*self.data, data_model=model))

    def test_canonical_field_unknown_task(self):
        model = '| Approval.expiry | UTC Unix seconds exclusive | T099 |'
        self.assertIn('INVALID_CANONICAL_FIELD_TASKS: Approval.expiry',
                      inspect(*self.data, data_model=model))

    def test_duplicate_canonical_field(self):
        self.data[1] = self.data[1].replace('T008 task', 'T008 validate Approval.expiry')
        model = '| Approval.expiry | UTC Unix seconds exclusive | T008 |\n' * 2
        self.assertIn('DUPLICATE_CANONICAL_FIELD: Approval.expiry',
                      inspect(*self.data, data_model=model))

    def test_missing_canonical_field_table(self):
        self.assertIn('CANONICAL_FIELD_TABLE_MISSING',
                      inspect(*self.data, data_model='# No typed fields'))


if __name__ == '__main__':
    unittest.main()

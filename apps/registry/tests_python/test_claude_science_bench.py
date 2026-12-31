"""The Claude Science bench: pinned verifier, honest receipts, nothing written on wrong bytes."""
import hashlib, importlib.util, json, re, tempfile, unittest
from pathlib import Path
from test_research_package import fixture, m

PUBLIC = Path(__file__).parents[1] / 'public'
spec = importlib.util.spec_from_file_location('bench', PUBLIC / 'claude_science_bench.py')
bench = importlib.util.module_from_spec(spec); spec.loader.exec_module(bench)
VERIFIER = (PUBLIC / 'research_package.py').read_bytes()
RELEASE = 'rel_00000000-0000-4000-8000-000000000000'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def site(bundle, verifier=VERIFIER):
    raw = m.canonical({**bundle, 'release_id': bundle.get('named', RELEASE)}).encode()
    files = {'/research_package.py': verifier, f'/api/releases/{RELEASE}/bundle': raw}
    return raw, files.__getitem__


class BenchTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / 'lab'

    def open(self, bundle, **changes):
        raw, get = site(bundle)
        return bench.open_release(RELEASE, changes.get('sha', digest(raw)), self.out, get=changes.get('get', get))

    def test_verified_release_matches_the_lab_verifier_exactly(self):
        bundle = fixture(); raw, _ = site(bundle)
        receipt = self.open(bundle)
        self.assertEqual((receipt['status'], receipt['analyzed_runs']), ('verified', 24))
        self.assertTrue(receipt['permitted_use'].startswith('exploratory'))
        self.assertEqual(json.loads((self.out / 'package/analysis.json').read_text()), m.analyze(json.loads(raw)))
        self.assertEqual(json.loads((self.out / 'receipt.json').read_text()), receipt)

    def test_smoke_is_technical_only(self):
        self.assertTrue(self.open(fixture('smoke'))['permitted_use'].startswith('technical-only'))

    def test_all_failed_runs_leave_nothing_to_estimate(self):
        bundle = fixture()
        for run in bundle['runs']: run.update(status='failed', result=None, error='fixture failure')
        receipt = self.open(bundle)
        self.assertEqual(receipt['status_counts'], {'failed': 24})
        self.assertTrue(receipt['permitted_use'].startswith('execution-record-only'))

    def test_wrong_bytes_write_nothing(self):
        raw, _ = site(fixture()); _, altered = site(fixture(), VERIFIER + b'\n')
        for changes in ({'sha': 'f' * 64}, {'get': altered}):
            with self.assertRaises(ValueError): self.open(fixture(), **changes)
            self.assertFalse(self.out.exists())
        for release, sha in (('../secrets', digest(raw)), (RELEASE, 'short')):
            with self.assertRaises(ValueError): bench.open_release(release, sha, self.out, get=self.fail)

    def test_refused_evidence_is_recorded(self):
        tampered = fixture(); tampered['artifacts'][0]['content']['model'] = 'changed'
        receipt = self.open(tampered)
        self.assertEqual(receipt['status'], 'refused'); self.assertIn('Artifact checksum mismatch', receipt['error'])
        self.assertTrue((self.out / 'receipt.json').exists()); self.assertFalse((self.out / 'package').exists())

    def test_a_bundle_for_another_release_is_refused(self):
        self.assertEqual(self.open({**fixture(), 'named': 'rel_other'})['status'], 'refused')

    def test_never_overwrites(self):
        self.open(fixture())
        with self.assertRaises(ValueError): self.open(fixture())


class PublishedHashTests(unittest.TestCase):
    def test_bench_pins_the_published_verifier(self):
        self.assertEqual(bench.VERIFIER_SHA256, digest(VERIFIER))

    def test_analysis_desk_pins_the_published_bench(self):
        pinned = re.search(r"BENCH_SHA256='([a-f0-9]{64})'", (PUBLIC / 'prepare.js').read_text())
        self.assertEqual(pinned and pinned[1], digest((PUBLIC / 'claude_science_bench.py').read_bytes()))

    def test_bench_is_in_the_upload_allowlist(self):
        self.assertIn('!/claude_science_bench.py', (PUBLIC / '.assetsignore').read_text().splitlines())


if __name__ == '__main__':
    unittest.main()

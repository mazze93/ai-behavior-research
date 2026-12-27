#!/usr/bin/env python3
"""Open one published release for analysis in Claude Science. Python 3.10+, standard library only.

Adds no statistics. It downloads a public release and the lab's own verifier
(research_package.py), refuses either if its SHA-256 is wrong, runs the verifier
and writes a receipt that says what the result may be used for.

Side effects: two HTTPS reads from ORIGIN; one new directory, never overwritten.

    python3 claude_science_bench.py RELEASE_ID RELEASE_SHA256 --out NEW_DIRECTORY
"""
import argparse
import hashlib
import importlib.util
import json
import platform
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# ---- Constants --------------------------------------------------------------

BENCH_VERSION = 'claude-science-bench-v1'
ORIGIN = 'https://research.mazzeleczzare.com'
# The verifier is executed, so its bytes are pinned. A test fails if this drifts.
VERIFIER_SHA256 = '6f0c495711c2cc81a3b78e91a4ac12807b474a4e4898642d5c9c8c50bbf5eabe'
MAX_BYTES = 20_000_000
RELEASE_ID = re.compile(r'rel_[a-f0-9-]+')
SHA256 = re.compile(r'[a-f0-9]{64}')
ATTRIBUTION = ('Model-assisted analysis. Not an independent human rating, peer review or replication. '
               'Name the model and the human author separately.')

# ---- Checks -----------------------------------------------------------------

def require(ok, message):
    if not ok:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def permitted_use(phase, analyzed):
    """The strongest use the recorded evidence supports, in words."""
    if analyzed == 0:
        return 'execution-record-only: no analyzed run, so there is no value to estimate or plot'
    if phase == 'smoke':
        return 'technical-only: shows that the pipeline ran; not a research finding'
    return 'exploratory: post-hoc and descriptive; needs author review before any claim'

# ---- Network ----------------------------------------------------------------

def fetch(path):
    """Read one public file from ORIGIN. Refuses a redirect to another origin."""
    request = urllib.request.Request(ORIGIN + path, headers={'User-Agent': BENCH_VERSION})
    with urllib.request.urlopen(request, timeout=60) as response:
        require(response.geturl().startswith(ORIGIN + '/'), 'Redirected away from the research site')
        data = response.read(MAX_BYTES + 1)
    require(len(data) <= MAX_BYTES, 'Download exceeds 20 MB')
    return data

# ---- Bench ------------------------------------------------------------------

def load_verifier(path):
    spec = importlib.util.spec_from_file_location('lab_research_package', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def open_release(release_id, release_sha256, out, get=fetch):
    """Verify a release and build its package under `out`. Returns the receipt.

    Wrong bytes raise ValueError and write nothing. Evidence that the verifier
    refuses is a result, so it is kept: the receipt says `refused` and why.
    """
    require(RELEASE_ID.fullmatch(release_id), 'Invalid release ID')
    require(SHA256.fullmatch(release_sha256), 'Invalid release SHA-256')
    out = Path(out)
    require(not out.exists(), f'{out} already exists; choose a new directory')
    verifier = get('/research_package.py')
    require(sha(verifier) == VERIFIER_SHA256, 'Verifier differs from the version this bench pins')
    bundle = get(f'/api/releases/{release_id}/bundle')
    require(sha(bundle) == release_sha256, 'Release checksum mismatch')

    out.mkdir(parents=True)
    script = out / 'research_package.py'
    script.write_bytes(verifier)
    receipt = {
        'bench_version': BENCH_VERSION, 'release_id': release_id,
        'release_url': f'{ORIGIN}/releases/{release_id}', 'release_sha256': release_sha256,
        'verifier_sha256': VERIFIER_SHA256, 'python': platform.python_version(),
        'created_at': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'attribution': ATTRIBUTION,
    }
    try:
        report = load_verifier(script).build_package(bundle, release_sha256, out / 'package')
        require(report['release_id'] == release_id, 'Bundle names a different release')
    except (ValueError, KeyError, TypeError) as error:
        receipt.update(status='refused', error=f'{type(error).__name__}: {error}',
                       permitted_use='none: the verifier refused this evidence')
    else:
        receipt.update(status='verified', **{key: report[key] for key in (
            'analysis_version', 'phase', 'planned_runs', 'recorded_runs', 'analyzed_runs',
            'excluded_runs', 'missing_run_records', 'status_counts', 'limitations')},
            permitted_use=permitted_use(report['phase'], report['analyzed_runs']))
    (out / 'receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return receipt

# ---- Command line -----------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('release_id')
    parser.add_argument('release_sha256', help='SHA-256 from the public release listing')
    parser.add_argument('--out', type=Path, required=True, help='New directory (never overwritten)')
    args = parser.parse_args()
    try:
        receipt = open_release(args.release_id, args.release_sha256, args.out)
    except (ValueError, OSError) as error:
        parser.exit(1, f'Nothing opened: {error}\n')
    print(json.dumps(receipt, ensure_ascii=False, indent=2))
    if receipt['status'] != 'verified':
        parser.exit(1, 'The verifier refused this evidence. The receipt records why.\n')

if __name__ == '__main__':
    main()

"""Check recorded image inputs; optionally recreate missing periocular crops.

Frozen manifests, existing images and existing crops are never overwritten.
Run from any directory with --data-root pointing to the parent of data/ and work/.
"""
from pathlib import Path, PurePosixPath, PureWindowsPath
import argparse
import csv
import hashlib
import json
import sys

RELEASE = Path(__file__).resolve().parents[1]


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local(root, value):
    path = PurePosixPath(value.replace('\\', '/'))
    if path.is_absolute() or PureWindowsPath(value).drive or '..' in path.parts:
        raise ValueError('Expected a relative input path: ' + value)
    if not path.parts or path.parts[0] not in {'data', 'work'}:
        raise ValueError('Expected a path below data/ or work/: ' + value)
    target = (root / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError('Input path leaves dataset root: ' + value)
    return target


def collect():
    items = {}
    for row in rows(RELEASE / 'manifests/cpu_followup/training_manifest.csv'):
        items[row['face_path'], row['peri_path']] = [row['sha256'], None]
    ledger = RELEASE / 'results/cpu_clean/evaluation/seed42_gated_fusion/image_provenance.csv'
    for row in rows(ledger):
        key = row['face_path'], row['peri_path']
        previous = items.get(key)
        if previous and previous[0] != row['face_sha256']:
            raise ValueError('Conflicting source hashes: ' + row['face_path'])
        items[key] = [row['face_sha256'], row['peri_sha256']]
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-root', required=True, type=Path)
    parser.add_argument('--create-crops', action='store_true')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    root = args.data_root.resolve()
    mesh = None
    if args.create_crops:
        sys.path.insert(0, str(RELEASE / 'code'))
        from generate_periocular_mediapipe import make_crop
        import cv2
        import mediapipe as mp
        mesh = mp.solutions.face_mesh.FaceMesh(
            static_image_mode=True, max_num_faces=1, refine_landmarks=True,
            min_detection_confidence=0.5)
    report = {'inputs': 0, 'created_crops': 0, 'checked_source_hashes': 0,
              'checked_crop_hashes': 0, 'missing': [], 'mismatches': [],
              'crop_failures': [], 'crop_hash_unavailable': 0}
    try:
        for (face, peri), (face_hash, peri_hash) in collect().items():
            report['inputs'] += 1
            source, crop = local(root, face), local(root, peri)
            if not source.is_file():
                report['missing'].append(face)
                continue
            report['checked_source_hashes'] += 1
            if sha(source) != face_hash:
                report['mismatches'].append(face)
                continue
            if not crop.exists() and mesh is not None:
                image = cv2.imread(str(source))
                reason = 'source_unreadable'
                generated = None
                if image is not None:
                    detection = mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
                    reason = 'no_face_landmarks'
                    if detection.multi_face_landmarks:
                        generated, reason, _ = make_crop(
                            image, detection.multi_face_landmarks[0], 0.20, 224)
                if generated is None:
                    report['crop_failures'].append({'path': face, 'reason': reason})
                else:
                    crop.parent.mkdir(parents=True, exist_ok=True)
                    if not cv2.imwrite(str(crop), generated):
                        report['crop_failures'].append({'path': peri, 'reason': 'write_failed'})
                    else:
                        report['created_crops'] += 1
            if not crop.is_file():
                report['missing'].append(peri)
            elif peri_hash:
                report['checked_crop_hashes'] += 1
                if sha(crop) != peri_hash:
                    report['mismatches'].append(peri)
            else:
                report['crop_hash_unavailable'] += 1
    finally:
        if mesh is not None:
            mesh.close()
    report['passed'] = not any(report[x] for x in ['missing', 'mismatches', 'crop_failures'])
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: len(v) if isinstance(v, list) else v for k,v in report.items()}, indent=2))
    if not report['passed']:
        raise SystemExit('Input check failed; see missing paths or mismatches in the report.')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Explicit regular-file moves with no-replace rename and a local recovery journal."""
import argparse
import contextlib
import ctypes
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import tempfile
import unicodedata
import uuid

VERSION = '1.1.0'
PROTECTED = {'.git', '.pickupskill', 'node_modules', 'venv', '.venv', '0delete',
             'review-empty-folders', 'build', 'dist', 'autosave', 'td_runtime_lib'}
MARKERS = {'.git', 'package.json', 'pyproject.toml', 'Cargo.toml', 'go.mod',
           'requirements.txt', 'project.godot'}
RUNTIME_EXT = {'.toe', '.tox', '.blend', '.aep', '.prproj', '.psd', '.psb', '.xcodeproj'}
PAIRS = {'.mp4', '.mov', '.m4v', '.srt', '.vtt', '.txt', '.md', '.png', '.jpg', '.jpeg'}


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def key(value):
    return unicodedata.normalize('NFC', str(value)).casefold()


def exists(path):
    return os.path.lexists(path)


def guard_root(root):
    if not root.is_absolute() or root.resolve() != root or not root.is_dir():
        raise ValueError('Root must be an existing canonical directory, without symlinks')
    if any(part.startswith('.') or 'AI不要移动' in part or key(part) in {key(x) for x in PROTECTED}
           or Path(part).suffix.lower() in {'.app', '.bundle', '.xcodeproj', '.photoslibrary'}
           for part in root.parts[1:]):
        raise ValueError('Protected root')
    if any(exists(root / marker) for marker in MARKERS):
        raise ValueError('Project root: use a separate loose-file directory')


def checked(root, rel, protected=()):
    if not isinstance(rel, str) or not rel or '\\' in rel:
        raise ValueError('Expected a relative POSIX path')
    p = PurePosixPath(rel)
    if p.is_absolute() or '..' in p.parts or str(p) != rel:
        raise ValueError('Non-canonical or escaping path')
    cur = root
    for part in p.parts:
        if (part.startswith('.') or 'AI不要移动' in part or
                key(part) in {key(x) for x in PROTECTED | set(protected)}):
            raise ValueError('Protected path: ' + rel)
        if exists(cur) and (not cur.is_dir() or cur.is_symlink()):
            raise ValueError('Unsafe parent: ' + rel)
        if any(exists(cur / marker) for marker in MARKERS):
            raise ValueError('Project package: ' + rel)
        cur = cur / part
        if cur.suffix.lower() in {'.app', '.bundle', '.xcodeproj', '.photoslibrary'}:
            raise ValueError('Application/project bundle: ' + rel)
        if cur.is_symlink():
            raise ValueError('Symlink: ' + rel)
    if cur.suffix.lower() in RUNTIME_EXT:
        raise ValueError('Runtime/source asset requires manual dependency review: ' + rel)
    return cur


def fingerprint(path):
    before = path.lstat()
    if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
        raise ValueError('Only ordinary files with one hard link are supported')
    with path.open('rb') as stream:
        opened = os.fstat(stream.fileno())
        if (before.st_dev, before.st_ino) != (opened.st_dev, opened.st_ino):
            raise ValueError('File changed while opening')
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    after = path.lstat()
    if (before.st_size, before.st_mtime_ns, before.st_ino, before.st_dev) != (after.st_size, after.st_mtime_ns, after.st_ino, after.st_dev):
        raise ValueError('File changed while reading')
    return dict(size=after.st_size, mtime_ns=after.st_mtime_ns,
                inode=after.st_ino, device=after.st_dev, sha256=digest.hexdigest())


def match(path, expected):
    return exists(path) and fingerprint(path) == expected


def collision(path):
    return exists(path) or (path.parent.exists() and any(key(p.name) == key(path.name) for p in path.parent.iterdir()))


def rename_exclusive(src, dst):
    """No fallback to replacing rename or copy/delete across filesystems."""
    libc = ctypes.CDLL(None, use_errno=True)
    if sys.platform == 'darwin':
        fn = libc.renamex_np
        fn.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint]
        args = [os.fsencode(src), os.fsencode(dst), 4]  # RENAME_EXCL
    elif sys.platform == 'linux' and hasattr(libc, 'renameat2'):
        fn = libc.renameat2
        fn.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
        args = [-100, os.fsencode(src), -100, os.fsencode(dst), 1]  # RENAME_NOREPLACE
    else:
        raise ValueError('Exclusive rename unavailable; no files moved by this operation')
    fn.restype = ctypes.c_int
    if fn(*args) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))


def write_json(path, data, exclusive=False):
    if path.is_symlink():
        raise ValueError('Symlink record path')
    if exclusive:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
    else:
        fd, tmp = tempfile.mkstemp(prefix='record-', dir=path.parent)
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)  # Replace only this tool's journal, never a user asset.


def records(root):
    p = root / '.pickupskill'
    if p.is_symlink() or (exists(p) and not p.is_dir()):
        raise ValueError('Unsafe record directory')
    p.mkdir(mode=0o700, exist_ok=True)
    return p


@contextlib.contextmanager
def lock(root):
    p = records(root) / 'lock'
    fd = os.open(p, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'a') as f:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def validate_ops(root, ops, protected):
    if not isinstance(ops, list) or not ops:
        raise ValueError('Moves must be a nonempty list')
    sources, targets = {}, set()
    for op in ops:
        src = checked(root, op['src'], protected)
        dst = checked(root, op['dst'], protected)
        sk, dk = key(op['src']), key(op['dst'])
        if sk in sources or dk in targets or sk == dk:
            raise ValueError('Duplicate path or case-only rename')
        if src.suffix != dst.suffix:
            raise ValueError('Preserve the file extension')
        sources[sk] = op
        targets.add(dk)
    if set(sources) & targets:
        raise ValueError('Move chains and cycles are not supported')
    for target in targets:
        if any(other.startswith(target + '/') for other in targets):
            raise ValueError('File/directory target conflict')
    return sources


def create_plan(root, moves, protected=()):
    guard_root(root)
    if any(key(part) in {key(x) for x in protected} for part in root.parts):
        raise ValueError('Protected root')
    validate_ops(root, moves, protected)
    source_map = {m['src']: m for m in moves}
    ops = []
    for op in moves:
        src, dst = checked(root, op['src'], protected), checked(root, op['dst'], protected)
        if collision(dst):
            raise ValueError('Destination occupied: ' + op['dst'])
        fp = fingerprint(src)
        # Conservative sibling rule. Classification still belongs to the agent/user.
        if src.suffix.lower() in PAIRS:
            for sibling in src.parent.iterdir():
                if sibling == src or key(sibling.stem) != key(src.stem) or sibling.suffix.lower() not in PAIRS:
                    continue
                rel = sibling.relative_to(root).as_posix()
                pair = source_map.get(rel)
                if not pair or (root / pair['dst']).parent != dst.parent or key(Path(pair['dst']).stem) != key(dst.stem):
                    raise ValueError('Keep same-stem companions together: ' + rel)
        ops.append(dict(src=op['src'], dst=op['dst'], fingerprint=fp))
    data = dict(schema=1, version=VERSION, id=uuid.uuid4().hex, created_at=now(),
                root=str(root), protected=list(protected), operations=ops)
    with lock(root):
        path = records(root) / (data['id'] + '.plan.json')
        write_json(path, data, exclusive=True)
    return path


def load_plan(path):
    if path.is_symlink():
        raise ValueError('Symlink plan')
    data = json.loads(path.read_text())
    root = Path(data['root'])
    guard_root(root)
    if (data.get('schema') != 1 or path.absolute() != root / '.pickupskill' / (data['id'] + '.plan.json')
            or path.parent.is_symlink()):
        raise ValueError('Plan location/schema mismatch')
    if any(key(part) in {key(x) for x in data['protected']} for part in root.parts):
        raise ValueError('Protected root')
    validate_ops(root, data['operations'], data['protected'])
    return root, data


def states(root, plan):
    result = []
    for op in plan['operations']:
        try:
            src = checked(root, op['src'], plan['protected'])
            dst = checked(root, op['dst'], plan['protected'])
            if match(src, op['fingerprint']) and not collision(dst):
                state = 'at_source'
            elif not exists(src) and match(dst, op['fingerprint']):
                state = 'at_destination'
            else:
                state = 'conflict'
        except (OSError, ValueError):
            state = 'conflict'
        result.append(state)
    return result


def run_plan(path, rollback=False, execute=False):
    root, plan = load_plan(path)
    with lock(root):
        journal_path = path.with_name(plan['id'] + '.journal.json')
        if journal_path.is_symlink():
            raise ValueError('Symlink journal')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if exists(journal_path):
            journal = json.loads(journal_path.read_text())
            if journal['plan_sha256'] != digest:
                raise ValueError('Plan changed after execution began')
        else:
            journal = dict(plan_sha256=digest, events=[], rolled_back=False)
        if rollback and not journal['events']:
            raise ValueError('No recorded execution to restore')
        if not rollback and journal['rolled_back']:
            raise ValueError('Restored plan is closed; make a new plan')
        observed = states(root, plan)
        origin_field, destination_field = ('dst', 'src') if rollback else ('src', 'dst')
        source_map = {op[origin_field]: op for op in plan['operations']}
        for i, op in enumerate(plan['operations']):
            if observed[i] != ('at_destination' if rollback else 'at_source'):
                continue
            src = checked(root, op[origin_field], plan['protected'])
            dst = root / op[destination_field]
            if src.suffix.lower() in PAIRS:
                for sibling in src.parent.iterdir():
                    if sibling == src or key(sibling.stem) != key(src.stem) or sibling.suffix.lower() not in PAIRS:
                        continue
                    pair = source_map.get(sibling.relative_to(root).as_posix())
                    if not pair or (root / pair[destination_field]).parent != dst.parent or key(Path(pair[destination_field]).stem) != key(dst.stem):
                        observed[i] = 'conflict'
        if not execute:
            return dict(mode='rollback_preview' if rollback else 'preview', states=states(root, plan), preflight_states=observed)
        # Conflicts are isolated by same-stem source group, so paired assets do not split in preflight.
        bad_groups = {key(Path(op['src']).with_suffix('')) for op, state in zip(plan['operations'], observed) if state == 'conflict'}
        attempted = {e['index'] for e in journal['events'] if e['action'] == 'move' and e['status'] == 'intent'}
        order = range(len(observed)-1, -1, -1) if rollback else range(len(observed))
        results = []
        for i in order:
            op, state = plan['operations'][i], observed[i]
            group = key(Path(op['src']).with_suffix(''))
            desired = 'at_source' if rollback else 'at_destination'
            if state == 'conflict' or group in bad_groups:
                results.append(dict(index=i, status='conflict'))
                continue
            if state == desired:
                # Never infer ownership of a prior move without the journal intent.
                results.append(dict(index=i, status='unchanged' if rollback or i in attempted else 'unrecorded_destination'))
                continue
            if rollback and i not in attempted:
                results.append(dict(index=i, status='unrecorded_destination'))
                continue
            src_rel, dst_rel = (op['dst'], op['src']) if rollback else (op['src'], op['dst'])
            action = 'restore' if rollback else 'move'
            try:
                src, dst = checked(root, src_rel, plan['protected']), checked(root, dst_rel, plan['protected'])
                if not match(src, op['fingerprint']) or collision(dst):
                    raise ValueError('Source changed or destination occupied')
                dst.parent.mkdir(parents=True, exist_ok=True)
                checked(root, dst_rel, plan['protected'])
                if src.stat().st_dev != dst.parent.stat().st_dev:
                    raise ValueError('Cross-device move is not supported')
                journal['events'].append(dict(index=i, action=action, status='intent', at=now()))
                write_json(journal_path, journal)
                rename_exclusive(src, dst)
                if not match(dst, op['fingerprint']):
                    raise ValueError('Post-move fingerprint mismatch; inspect both locations')
                result = dict(index=i, status='restored' if rollback else 'moved')
            except (OSError, ValueError) as e:
                bad_groups.add(group)
                result = dict(index=i, status='failed', error=str(e))
            journal['events'].append(dict(result, action=action, at=now()))
            write_json(journal_path, journal)
            results.append(result)
        if rollback and all(s == 'at_source' for s in states(root, plan)):
            journal['rolled_back'] = True
            write_json(journal_path, journal)
        return dict(mode='rollback' if rollback else 'apply', results=results, states=states(root, plan), preflight_states=observed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('plan')
    p.add_argument('--root', required=True, type=Path)
    p.add_argument('--moves', required=True, type=Path, help='JSON list of src/dst relative paths')
    p.add_argument('--protect', action='append', default=[], help='Additional protected directory basename')
    for name in ('apply', 'rollback', 'status'):
        p = sub.add_parser(name)
        p.add_argument('plan', type=Path)
        if name != 'status':
            p.add_argument('--execute', action='store_true', help='Perform the already authorized moves')
    args = parser.parse_args()
    try:
        if args.command == 'plan':
            result = {'plan': str(create_plan(args.root, json.loads(args.moves.read_text()), args.protect))}
        else:
            result = run_plan(args.plan, rollback=args.command == 'rollback', execute=getattr(args, 'execute', False))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if 'conflict' in result.get('preflight_states', []) or 'conflict' in result.get('states', []) or any(r['status'] in {'failed', 'conflict', 'unrecorded_destination'} for r in result.get('results', [])):
            return 2
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(json.dumps({'error': str(e)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())

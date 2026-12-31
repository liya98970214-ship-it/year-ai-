# Optional recorded moves

The skill works as instructions without Python. The optional helper needs Python 3.9+ and macOS or Linux with an exclusive rename primitive. No pip/npm install, network, background service or third-party package is used. Windows users should use the planning workflow; this helper does not support Windows.

## Prepare an authorized plan

Select ordinary files after classification. Do not use the helper for directories, app/project bundles, runtime assets, symlinks, hard-linked files, cross-device moves or live/syncing folders. It rejects common project markers and same-stem pair splits; these checks do not identify every dependency. Preserve whole packages through a separately reviewed workflow.

Create a local JSON mapping with explicit relative POSIX paths (not shell commands):

```json
[
  {"src": "lesson.mp4", "dst": "video/lesson.mp4"},
  {"src": "lesson.srt", "dst": "video/lesson.srt"}
]
```

Run the script from its installed location. Substitute the actual script, target and map paths:

```sh
python3 safe_moves.py plan --root "$TARGET" --moves "$MOVE_MAP"
```

`TARGET` must be an absolute canonical directory without symlink ancestors. The command reads only selected files and sibling names needed for pairing. It writes a private plan under `TARGET/.pickupskill/` and returns its path. `--protect personal` adds a protected directory basename, and can be repeated. The core protected names cannot be disabled. If there is a conflict, change the proposed map to preserve both copies; no automatic duplicate deletion or guessing.

## Preview, apply, inspect

```sh
python3 safe_moves.py apply "$PLAN"
python3 safe_moves.py apply "$PLAN" --execute
python3 safe_moves.py status "$PLAN"
```

Without `--execute`, apply and rollback only inspect; assets are not moved. The helper may create/open its local lock. A request to organize the folder supplies task authorization; `--execute` marks that the agent has checked it, not a new user confirmation step.

The helper binds the plan to the canonical target, file identity, size, mtime and SHA-256. It refuses stale/changed files, case/Unicode-normalized conflicts, symlinks and occupied destinations. A platform-level exclusive rename refuses an exact destination created during the move. It never falls back to overwrite or copy/delete. Additional parent directories may be created.

Operations are per-file, not a batch transaction. Same-stem groups are checked together before movement; a runtime error or interruption can still leave a partial group. `states` describes physical file identity/location; `preflight_states` additionally includes pairing conflicts, and `results` records attempted/skipped actions. Read all three and the journal before continuing or restoring. Unaffected groups continue; failures return nonzero. A journal intent is saved before each rename, so an interruption after the rename can be recognized on rerun. Reapplying skips already recorded moves. Do not remove or edit the plan or journal.

## Restore with checks

```sh
python3 safe_moves.py rollback "$PLAN"
python3 safe_moves.py rollback "$PLAN" --execute
```

Only recorded moves can be restored. New same-stem companions at the destination block restoration of the affected group. Restoration refuses changed/replaced files and occupied original paths; it never searches for a file moved by the user. Interrupted rollback can be rerun. Once fully restored, a plan is closed; create a new plan for a new task. Newly created empty directories are retained.

## Limits and privacy

This is recovery assistance, not a backup or a guarantee against power loss, malicious concurrent writers, filesystem faults or unknown dependencies. Stop editors/sync writers for the selected objects before execution. The lock coordinates only this helper. Journal replacement is atomic; it does not overwrite user assets. Full disk crash durability is not promised.

Plans contain a local root path, filenames and content hashes. Keep all `.pickupskill/` records local and outside public commits. File permissions are owner-only at creation; they are not encryption. Do not include these records in GitHub issues. Share a synthetic reproduction instead.

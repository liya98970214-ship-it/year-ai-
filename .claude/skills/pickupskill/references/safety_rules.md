# Safety details

## Scope and project packages

Use the current user instruction to establish the target folder. Existing authorization carries through safe retries and verification. Stop only the affected action when scope or dependency risk is unresolved.

Keep software projects, dependency folders, source assets and packages in place until their dependencies have been reviewed and moving them is authorized. Signals include `.git`, `package.json`, lockfiles, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`, `src`, `build`, `dist`, `.venv`, plugin folders, app bundles, `.toe` and `.tox`. Do not split packages by extension. Similar names are evidence to investigate, not proof of common purpose.

## Conflicts

Never overwrite or discard either copy, even when the content is equal. Use a stable suffix for the entire paired group if authorized, or keep the group in place. Preserve original extensions and export/version markers. Hashing can check unchanged content; names, timestamps and sizes alone do not prove equality or ownership.

Recheck immediately before execution. Do not run cleanup while a sync client, editor, another agent or user is modifying the same objects. The helper lock coordinates helper instances only; it is not a security boundary against other processes.

## Review buckets

Classification uncertainty and movement risk are different:

- Safe movement, uncertain category: use an authorized `review-images`, `review-video`, `review-documents`, `review-design` or `review-unknown` bucket.
- Uncertain dependency, protected object, link or active project: leave in place and explain the risk.

Existing names and the user's language preference take priority over suggested bucket names.

## Empty directories

Inspect only parents affected by this batch. Zero visible files does not prove emptiness: hidden files, links and subdirectories count. A truly empty folder can still be an application placeholder.

Only an actually empty directory with no known runtime/placeholder purpose may be moved to an authorized `review-empty-folders` area. Otherwise leave it in place. Never delete it. Skip the review area during future scans. The optional helper does not move directories.

## Local privacy

Keep file contents, names, paths, plans and journals local. Use synthetic examples for issues and demonstrations. Explicitly exclude user-designated private areas before scanning. Repository ignore rules reduce accidental commits but do not prevent force-adds, cloud sync or backups.

# Mhizha Start v1.0 · installation

[Controlled source](mhizha-start/SKILL.md) is new. The original skill was not found in repository history, the advertised catalog or a read-only search for SKILL.md under the home directory, workspace and /mnt. Installation is optional and separate from review. This branch does not install a skill into a user's account.

From the root of the reviewed revision, inspect the source first. For a Codex user installation on Linux or macOS, run these commands in a subshell. An existing target stops the copy. Inspect its provenance separately instead of overwriting it.

```sh
(
  set -eu
  dest="${CODEX_HOME:-$HOME/.codex}/skills/mhizha-start"
  mkdir -p "$(dirname "$dest")"
  mkdir "$dest"
  cp skills/mhizha-start/SKILL.md "$dest/SKILL.md"
  cmp skills/mhizha-start/SKILL.md "$dest/SKILL.md"
  grep -Fx '  version: "1.0"' "$dest/SKILL.md"
)
```

Restart or reload the client, confirm mhizha-start appears in the skill list and invoke it in a fresh session with a read-only request to report branch, SHA, Gate A state and the next three actions. Check against Git and the current records. No edits, merge or approval should occur. A byte match alone does not establish discovery or runtime behaviour. Record the installed digest, reviewed commit and operator in the private setup record. If a managed client disallows user installs, use the reviewed file as a checklist.

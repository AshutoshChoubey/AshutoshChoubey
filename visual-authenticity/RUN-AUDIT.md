# Local Visual Authenticity audit

Run `node visual-authenticity/bin/engine.mjs detect` from the repository root. The default scope is `previews/light.html`, `previews/dark.html`, `previews/inspect.html`. Pass files or directories after detect for a narrower review. Use `VISUAL_AUDIT_OUTPUT=/tmp/review.json` to preserve previous findings. The first run requires access to the pinned platform binary, its local cache or an explicitly configured IMPECCABLE_BIN.

The wrapper treats detector exit 2 as a completed scan with findings. Review the returned JSON, then check the rendered surface, contrast, keyboard handling and narrow screens against the project rules. A successful run does not imply a clean design. See third-party/IMPECCABLE_VERSION.md for the snapshot.

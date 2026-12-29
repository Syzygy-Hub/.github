# Example check

Fails when an Example app no longer shows every public feature, or no longer matches Base.

    engineering/tooling/example-check/check.py --platform <ios|android|rn|flutter> --root <folder with the Syzygy repos>

Exit code: 0 = complete, 1 = something is missing, 2 = the check could not run (never treated as a pass).

| Check | Source |
|---|---|
| Every public name of the five libraries is used in the Example's `showcase` folder, or has a reason | `notShown` in the Example's `showcase-coverage.json`, as `<layer>.<Name>` |
| Every agreed showcase title is there, or has a reason | `titles.json`; reasons as `title:<layer>/<Title>` |
| Files that Example shares with Base are the same, apart from the app's name | `sharedWithBase` in `showcase-coverage.json` |

Names are read from the source code, so a name used only in a comment or a string does not count as shown.

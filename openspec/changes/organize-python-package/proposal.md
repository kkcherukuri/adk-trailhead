## Why

The project currently keeps application code at the repository root, which becomes difficult to navigate as agent, tool, and example modules are added. A conventional package layout keeps tutorial code discoverable without changing tool behavior.

## What Changes

- Move application modules under `src/adk_trailhead/`.
- Place reusable callable tools in `src/adk_trailhead/tools/`.
- Preserve existing tutorial tool behavior through updated test imports.
- Configure tests to load the `src` directory.

## Capabilities

### New Capabilities

- `python-package-layout`: A structured, importable source package for tutorial code.

### Modified Capabilities

None.

## Impact

- Moves `tutorial_tools.py` to the package tools directory.
- Updates test configuration and imports.
- Establishes directories for future agent modules and runnable examples.
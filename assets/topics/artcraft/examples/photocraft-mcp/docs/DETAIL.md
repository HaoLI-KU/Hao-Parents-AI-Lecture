# PhotoCraft live window MCP

This configuration-only bundle connects Harness to the PhotoCraft window that is already open, through `photocraft-cli mcp --bridge 127.0.0.1:7878`.

## How it is used

1. PhotoCraft is started with `--control 7878 --control-token-file ~/Photo-Work/tools/mcp/token`, plus read/write roots for `~/Photo-Work`.
2. Harness installs this folder through its plugin manager.
3. Tools appear as `mcp__photocraft__*`.

## Limits

- The paths assume the course workspace `~/Photo-Work/` and the CLI wrapper at `~/Photo-Work/tools/photocraft`.
- The bridge is a documented but older interface; the default live mode needs PhotoCraft's own "let agents use this app" switch.
- If PhotoCraft is not running, the tools are unavailable; start the app first.

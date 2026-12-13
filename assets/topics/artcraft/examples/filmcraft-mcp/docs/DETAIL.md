# FilmCraft live window MCP

This configuration-only bundle connects Harness to the FilmCraft window already open, through `filmcraft-cli mcp --bridge 127.0.0.1:9886`.

## How it is used

1. FilmCraft is started with `--control 9886 --control-token-file ~/Film-Work/tools/mcp/token`.
2. Harness installs this folder through its plugin manager.
3. Tools appear as `mcp__filmcraft__*`.

## Limits

- The paths assume the course workspace `~/Film-Work/` and the CLI wrapper at `~/Film-Work/tools/filmcraft`.
- The bridge is a documented but older interface; the default live mode needs FilmCraft's own "let AI agents use this window" switch.
- If FilmCraft is not running, the tools are unavailable; start the app first.

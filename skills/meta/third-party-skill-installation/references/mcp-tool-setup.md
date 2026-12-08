# MCP / agent tools that ship a multi-client `setup` command

Pattern: the README says `npx <pkg> setup`; setup adds an MCP server entry to every detected agent and drops a workflow skill into the agents' skill folders.

## Procedure

1. **See what already exists.** Scan this session's tool list for `mcp__<name>__*` tools or `<name>:*` plugin skills, and list the Hermes plugins dir. Run `npm view <pkg> version repository.url` to confirm the npm package belongs to the repo the user linked.
2. **Match the Node engine requirement** (`npm view <pkg> engines`). Several Node versions coexist here (system nodejs-lts, Hermes-bundled tools, mise); choose one that satisfies it.
3. **Use a durable runtime and a global install**: install the required Node through mise, then `npm i -g <pkg>@<ver>` with that Node first in PATH. Why: setup run through `npx` registers the server at an npx cache path npm can prune, and Hermes-bundled Node dirs can vanish on Hermes updates.
4. **Allow needed dependency install scripts**: newer npm blocks them and prints a `--allow-scripts=<dep>` hint. Reinstall with that flag for deps the tool actually uses (e.g. frida).
5. **Dry-run setup** (`<cli> setup --all-detected --dry-run`) and read each planned action: target file, `update` vs `create`, and the registered command path.
6. **Choose clients explicitly** rather than `--all-detected`, e.g. `<cli> setup --yes --client claude_code --client codex --client opencode`.
   - Skip clients whose action is `create`: no config file yet means the app isn't really in use.
   - Skip Hermes when an official Hermes plugin already provides a server with the same name; a second registration clashes. Report the plugin's pinned version instead.
7. **Verify**: read back each client's new entry (absolute node + bin path), run the tool's `doctor`, and smoke-test the server over stdio by piping `initialize`, `notifications/initialized` and `tools/list` JSON-RPC lines into `<node> <bin> mcp`, counting the tools returned.
8. **Report**: version, clients registered and skipped (with why), skill locations, optional engines `doctor` flags as missing (offer them, don't install unasked; check the distro package meets the tool's minimum version before suggesting it), and that clients need a restart.

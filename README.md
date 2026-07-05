# GenLayer Hello Contract

Minimal GenLayer Intelligent Contract project for a builder contribution.

## Contract

- `contracts/hello.py` stores a name.
- `run()` returns the current greeting.
- `set_name(name)` updates the stored name.

## Deploy

Deploy with GenLayer Studio:

1. Open https://studio.genlayer.com/contracts
2. Add or import `contracts/hello.py`
3. Set constructor argument `name`
4. Click `Deploy`

Or deploy with the CLI:

```bash
genlayer deploy --contract contracts/hello.py --args "GenLayer"
```

To deploy through Studio's RPC:

```bash
genlayer deploy --contract contracts/hello.py --rpc https://studio.genlayer.com/api --args "GenLayer"
```

# Setup

The machine works by filling the Java **thread stack**. Two launch settings make the stack small and predictable.

| Where | Value |
|---|---|
| Java arguments | `-Xss320k` |
| Environment variable (Linux) | `GLIBC_TUNABLES` = `glibc.pthread.stack_cache_size=0` |

In Prism Launcher: *Edit instance > Settings*, then turn on *Java arguments* and *Environment variables*.

If you cannot change them, use the [19 x 19 x 19 version](normal-parameters.md).

On a server, these settings belong to the server, not to the player. That includes a local server on your own PC. Put both in the command that starts it, for example:

```bash
GLIBC_TUNABLES=glibc.pthread.stack_cache_size=0 java -Xss320k -Xmx6G -jar server.jar nogui
```

With MCDReforged, this goes in `start_command` in `config.yml`. Without the settings, the first shot after a start can still work and the next ones miss.

## Check that they are active

With the game open, on Linux:

```bash
ps eww -C java | grep -o 'GLIBC_TUNABLES[^ ]*\|-Xss[^ ]*'
```

Both values should appear.

## Why

- **It is not the RAM.** `-Xmx` changes nothing here. The limit is the stack, 1 MB by default.
- **`-Xss320k`** makes the stack fill about three times sooner, so a small machine is enough. At the default size, a 15 x 15 x 15 version failed 6 of 6 shots in the real game.
- **`GLIBC_TUNABLES`** stops Linux from giving the server thread a recycled stack. In a modded game the server thread had a 1016 KB stack although `-Xss320k` was set and most other threads had 308 KB. With the variable set, it had 308 KB and the machine worked. This was only studied on Linux.

The finished CCE shulker does not use the stack, so the settings should only be needed while making it. Removing them afterwards has not been tested with this machine.

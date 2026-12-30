# Setup of the 9 x 9 x 9 machine

Only the `java` machine needs these settings. It works by filling the Java **thread stack**. Two launch settings make the stack small and predictable.

| Where | Value |
|---|---|
| Java arguments | `-Xss320k` |
| Environment variable (Linux) | `GLIBC_TUNABLES` = `glibc.pthread.stack_cache_size=0` |

In Prism Launcher: *Edit instance > Settings*, then turn on *Java arguments* and *Environment variables*.

[The mod](../mod/README.md) also shows both in the chat with `/small-suppressor java`.

If you cannot or do not want to change them, use a [chest machine](chest-machine.md) or the [two-comparator machine](normal-parameters.md).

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

The finished CCE shulker does not use the stack. It was tested on a server without these settings, also after a restart.

## Turn off redstone optimisers

Every machine here needs vanilla redstone dust, where each update calls the next one. Mods that replace the dust with a network solver (Alternate Current, or anything "Alternate Current-style") have no such recursion, so nothing can overflow. The comparator simply pops off when its block is broken, and the log shows no `StackOverflowError`.

Known case: LiteOptimizer 1.2.10 and 1.2.11 for LiteLoader, option `fast_redstone` in `liteconfig/common/liteoptimizer.json`. In singleplayer it also changes the integrated server. With `true` the comparator fell. With `false`, and nothing else changed, two full rounds worked, the second one after `cce:reset` and a restart, and one full round worked on 1.2.11. On a multiplayer server only the mods of the server matter. Check the option after every update of the mod: installing 1.2.12 and 1.2.13 had turned it on again. With it off, 1.2.13 works too.

# Older designs

These work differently from the current machine and need manual re-arming. They are kept for reference. All use the default stack size.

| File in `schematics/older` | Size | Re-arming | Result |
|---|---|---|---|
| `snow_cascade_suppressor_60` | 7 x 3 x 181 | torches, snow and trapdoors | 14 of 16 simulated runs |
| `snow_cascade_suppressor_100` | 7 x 3 x 301 | same, 102 trapdoors by hand | 12 of 12 simulated runs |
| `flat_dust_suppressor_6` | 110 x 4 x 11 | torches and snow | 6 of 6 simulated runs, weak after several shots |
| `flat_dust_suppressor_12` | 206 x 4 x 11 | torches and snow | 8 of 8 simulated runs |
| `flat_dust_lever_12` | 208 x 6 x 11 | one lever, but torches and snow by hand | 30 of 30 simulated runs, 2 of 2 in the real game |
| `end_crystal_tower_portal_y60` | 20 x 28 x 13 | none, one load does everything | 31 of 32 simulated runs, never tested in the real game |
| `compact_suppressor` | 36 x 20 x 22 | 2 snow and 2 torches | worked in the real game, vanilla and modded |

"Simulated" means the decompiled 1.12 block code running in a test program.

## Notes

- **Snow cascade.** Replaced by the folded [large machine](large-machine.md). It is so long that loading the far end unloads the jukebox, and then you get a normal shulker. Opening a trapdoor by hand sends no block updates, so snow and a torch on it stay floating. When one pops, the next one follows.
- **Flat dust.** A shape of 73 dust reaches a depth of about 587. Modules are chained with rails, snow and torches.
- **End crystal tower.** Placing the 4th crystal rebuilds the exit portal and clears a column above it without block updates, which leaves dust budded and comparators floating. It is only for portal blocks at Y 60.
- **Compact.** Paste corner `8 54 -8`, or `1994 60 2172`. The order matters when re-arming: close trapdoors, snow and torches, redstone block, comparator, and open the trapdoors **last**. Opening them earlier failed 18 of 18 simulated tries.

![Compact suppressor](../images/compact_suppressor.png)

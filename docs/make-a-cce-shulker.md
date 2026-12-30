# Make a CCE shulker with the 9 x 9 x 9 machine

This is `java`, the machine that needs two [Java settings](setup.md) on the server. For a normal server, use a [chest machine](chest-machine.md).

![The 9 x 9 x 9 machine](../images/self_reset_overview.png)

![Where everything goes](../images/self_reset_spot.png)

Positions for `schematics/size_9/type5.schematic` pasted at `1997 55 1996`. For any other place, [the position script](use-the-script.md) prints them.

| Part | Position |
|---|---|
| Block 1 (any full block) | 2000 59 2000 |
| Comparator, on block 1, front facing south, away from the jukebox | 2000 60 2000 |
| Lever, on the east side of block 1 | 2001 59 2000 |
| Switch block | 2001 60 2001 |
| Jukebox | 2000 60 1998 |
| Lever that stays ON | 2000 61 1999 |

> **Survival:** use wooden planks for block 1 and the switch block, and break everything **with an empty hand**. A fast tool can crash the server, see [why](copy-a-cce-shulker.md#always-break-by-hand).

> **Already have a CCE shulker?** You do not need this machine again. [Copy it](copy-a-cce-shulker.md) with one comparator.

> **Warning:** never turn off the lever that stays ON while the switch block is missing. The overflow would then happen outside a player action, and that can crash the game.

## Load

1. The switch block must be in place. The schematic includes the first one.
2. Place block 1.
3. Place the lever on the side of block 1 and **turn it on**.
4. **Only then** place the comparator on top while looking south.
5. Wait until the comparator is lit.

> **Warning:** always the lever before the comparator. After a shot, the dust is left half charged. With the lever first, it settles during your click, where an overflow is harmless. With the comparator first, it can settle in the server's own tick, and **that crashed the server** in 1 of 35 tests. An error in the log while you place the switch block or the lever is normal.

Stand on a block while you break things, do not jump or fly. In the air you dig five times slower, and a break that the server finishes late can also crash it.

## Fire

1. Break block 1. The comparator must stay floating.
2. Break the switch block. This charges the dust again.

If the comparator drops, the shot missed. Load again and retry. This is most likely on the first shot after starting the game.

## The recipe

1. Load and fire.
2. Put a disc in the jukebox. The comparator pops. F3 must show `has_record: false`. If it shows `true`, the shot missed: take the disc out, load and fire again, and put it back in.
3. Load and fire again. Do not quit the world between the disc and the next step, see [why](minecraft-code.md#why-this-step-is-needed).
4. Break the jukebox. The comparator pops, and the jukebox data stays behind in the air.
5. Place a shulker box exactly where the jukebox was. Fly a little above, because it cannot be placed while you stand in that spot.

That shulker is the CCE shulker.

## Check it

Put back the switch block, turn off the lever that stayed ON, then place block 1 and the comparator. The log shows a `ClassCastException`. With LiteLoader it can appear as `NoClassDefFoundError: c` instead.

Use the shulker from player actions. In most other parts of a tick, the exception crashes the server.

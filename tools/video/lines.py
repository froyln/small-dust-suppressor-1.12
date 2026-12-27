"""The narration. One entry per caption: (scene, spoken text, caption or None if it is the same)."""
LINES = [
 ('intro', "This small machine makes a C C E shulker in Minecraft one point twelve.", "This small machine makes a CCE shulker in Minecraft 1.12."),
 ('intro', "It works in any dimension, on a normal server, with no changed settings.", None),
 ('intro', "Here is how it works, and why.", None),

 ('build', "There are two sizes. The big one is eleven by eleven by twenty one blocks. The small one is nine by nine by seventeen.", "There are two sizes: 11 × 11 × 21 and 9 × 9 × 17 blocks."),
 ('build', "Inside there are two nets of redstone dust, with a corridor between them.", None),
 ('build', "Each net has its own comparator, and the jukebox sits in the middle.", None),

 ('stack', "When a block changes, the game updates its six neighbours, one by one.", None),
 ('stack', "If a neighbour changes too, it updates its own neighbours first, inside that update.", None),
 ('stack', "So the updates pile up, one inside another. Java keeps them in a small memory, called the stack.", "So updates pile up, one inside another. Java keeps them in a small memory called the stack."),
 ('stack', "When the stack is full, Java throws an error, and every update that was still waiting never happens.", None),
 ('stack', "That is update suppression.", None),

 ('dust', "Redstone dust is very good at filling the stack.", None),
 ('dust', "When it loses power, it does not go straight to zero. It goes down in small steps.", None),
 ('dust', "Every step is one more update, inside the last one.", None),
 ('dust', "This is the real south net, with three hundred and ninety dust. When its power is cut, it nests more than two thousand seven hundred updates.", "This is the real south net: 390 dust. When its power is cut, it nests more than 2,700 updates."),

 ('order', "Now, the trick. Block one holds a lever and a comparator.", "Now, the trick. Block 1 holds a lever and a comparator."),
 ('order', "When you break it, the game updates its neighbours in a fixed order: west, east, down, up, north, south.", None),
 ('order', "East is the lever. It falls, the net loses power, and the stack overflows right there.", None),
 ('order', "Up is the comparator. The game never gets to it, so it stays there, floating.", None),
 ('order', "Then you break the switch block, and the floating comparator powers the net again.", None),
 ('order', "Now the net is ready. The next update to that comparator will fire it.", None),

 ('restart', "Why do we restart the server? Because of how Java works.", None),
 ('restart', "At the start, Java runs the dust code in a slow way, and each update uses a lot of stack.", None),
 ('restart', "After about five thousand calls, it optimises that code, and each update uses much less.", "After about 5,000 calls, it optimises that code, and each update uses much less."),
 ('restart', "Just after a restart, about one thousand updates are normally enough. Later, it can need more than seven thousand.", "Just after a restart, about 1,000 updates are normally enough. Later, it can need more than 7,000."),
 ('restart', "So we shoot just after a restart. That is why the machine can be so small.", None),

 ('g_load', "Let's do it in survival. Both sides are loaded, and both comparators are on. Now restart the server.", None),
 ('g_south', "Break the south block one with an empty hand. The comparator floats.", "Break the south block 1 with an empty hand. The comparator floats."),
 ('g_switch', "Then break the switch block, and restart again.", None),
 ('g_north', "Do the same on the north side. This comparator floats too.", None),
 ('g_nswitch', "Break this switch block, and restart one last time.", None),
 ('g_disc', "Now put the disc in the jukebox. The north comparator falls, and has record is still false.", "Put the disc in the jukebox. The north comparator falls, and has_record is still false."),
 ('g_juke', "Right away, break the jukebox by hand. The south comparator falls.", None),
 ('g_box', "And place the shulker box in the same place.", None),

 ('why', "So, what happened? A jukebox is two things: the block, and its data.", None),
 ('why', "Breaking it removes the block first. Then the stack overflowed, before the game could remove the data.", None),
 ('why', "The new shulker box found that old data, and kept it.", None),
 ('why', "Now a comparator asks for an inventory, but it gets a jukebox.", None),
 ('why', "Java throws a class cast exception. That is the C C E in the name.", "Java throws a ClassCastException. That is the CCE in the name."),
 ('why', "The disc is needed too. With its update suppressed, the old data still thinks it is a jukebox block, so breaking it fires the second net.", None),

 ('demo', "Now the shulker is a suppressor by itself. This comparator reads it.", None),
 ('demo', "Break the block next to the comparator, and the torch on top stays floating.", None),
 ('demo', "With one comparator, this shulker can also make more C C E shulkers. So you need the big machine only once.", "With one comparator, this shulker can also make more CCE shulkers. So you need the big machine only once."),

 ('coords', "One last thing. The position matters.", None),
 ('coords', "The order of the dust updates comes from the coordinates, so the same net is not good everywhere.", None),
 ('coords', "That is why each size has nine versions. A script gives you the closest spot and the right schematic.", "That is why each size has 9 versions. A script gives you the closest spot and the right schematic."),
 ('coords', "In five thousand random positions, it was never more than fifteen blocks away.", "In 5,000 random positions, it was never more than 15 blocks away."),

 ('end', "On a private copy of the server, the new versions worked one hundred and four times out of one hundred and four.", "On a private copy of the server, the new versions worked 104 times out of 104."),
 ('end', "The schematics, the script and all the research are in the repo. Have fun!", None),
]

package dev.froyln.smallsuppressor;

import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.Scanner;

/**
 * The same calculation as tools/find_spot.py, for the two-comparator machines, and everything else that
 * the LiteLoader, Forge and Ornithe versions share. No Minecraft classes here, because their names differ.
 * mod/check_spots.py checks that the mod and the script give the same answers.
 */
public enum SpotFinder
{
    BIG("11x11x21", "size_pair", -4, -6, -12, 11, 11, 21, new int[] {4, 12, 12, 20, 20, 28, 28, 4}),
    SMALL("9x9x17", "size_pair9", -3, -5, -10, 9, 9, 17, new int[] {4, 15, 4, 31, 12, 23, 20, 15, 20, 31, 28, 7});

    /** For every schematic type, pairs of (5 bits above bit 16, lowest 5 bits) where it works. Type 4 depends on the size. */
    private static final int[][] GOOD = {
        {0, 3, 8, 11, 16, 19, 24, 27},
        {1, 4, 9, 12, 17, 20, 25, 28},
        {2, 3, 10, 11, 18, 19, 26, 27},
        {3, 4, 11, 12, 19, 20, 27, 28},
        null,
        {13, 20, 29, 4},
        {6, 12, 14, 20, 22, 28, 30, 4},
        {7, 14, 7, 30, 15, 22, 23, 14, 23, 30, 31, 6},
        {5, 4, 13, 12, 21, 20, 29, 28}
    };
    private static final int REACH = 24;

    public static final String COMMAND = "small-suppressor";
    public static final String USAGE = "/" + COMMAND + " [<x> <y> <z>] [" + BIG.label + "|" + SMALL.label + "]";
    public static final String WRONG = "Wrong command.";
    public static final String NO_PLACE = "No place found. Keep Y between 8 and 240.";
    public static final String NOT_SAVED = "Could not save the schematic: ";
    public static final String NOT_LOADED = "Litematica could not load the schematic.";

    public final String label, folder;
    /** Lowest corner of the schematic, counted from the south comparator. */
    public final int cornerX, cornerY, cornerZ;
    private final int sizeX, sizeY, sizeZ;
    private final int[] type4;

    SpotFinder(String label, String folder, int cornerX, int cornerY, int cornerZ, int sizeX, int sizeY, int sizeZ, int[] type4)
    {
        this.label = label;
        this.folder = folder;
        this.cornerX = cornerX;
        this.cornerY = cornerY;
        this.cornerZ = cornerZ;
        this.sizeX = sizeX;
        this.sizeY = sizeY;
        this.sizeZ = sizeZ;
        this.type4 = type4;
    }

    /** The number Minecraft makes from a position. It decides the order in which redstone dust updates. */
    private static int number(int x, int y, int z)
    {
        return x + 31 * y + 961 * z;
    }

    /** The schematic type that works with the south comparator here, or -1. */
    private int typeAt(int x, int y, int z)
    {
        int first = number(x + this.cornerX - 1, y + this.cornerY - 1, z + this.cornerZ - 1) >> 16;
        int last = number(x + this.cornerX + this.sizeX, y + this.cornerY + this.sizeY, z + this.cornerZ + this.sizeZ) >> 16;

        if (first != last) return -1; // the high bits change inside the machine

        int low = number(x, y, z) & 31;

        for (int type = 0; type < GOOD.length; ++type)
        {
            int[] good = type == 4 ? this.type4 : GOOD[type];

            for (int i = 0; i < good.length; i += 2)
            {
                if (good[i] == (first & 31) && good[i + 1] == low) return type;
            }
        }

        return -1;
    }

    /** {type, x, y, z} of the closest place for the south comparator, or null. Height counts more, as in the script. */
    public int[] find(int x, int y, int z)
    {
        int[] best = null;
        int bestDistance = Integer.MAX_VALUE;

        for (int a = -REACH; a <= REACH; ++a)
        {
            for (int b = -3; b <= 3; ++b)
            {
                int bottom = y + b + this.cornerY;

                if (bottom < 1 || bottom > 255 - this.sizeY) continue;

                for (int c = -REACH; c <= REACH; ++c)
                {
                    int distance = a * a + 4 * b * b + c * c;

                    if (distance >= bestDistance) continue;

                    int type = this.typeAt(x + a, y + b, z + c);

                    if (type >= 0)
                    {
                        best = new int[] {type, x + a, y + b, z + c};
                        bestDistance = distance;
                    }
                }
            }
        }

        return best;
    }

    /** The size for the words after the command, or null when they are wrong. The coordinates and the size are optional. */
    public static SpotFinder fromArguments(String[] args)
    {
        if (args.length == 0 || args.length == 3) return BIG;

        for (SpotFinder size : values())
        {
            if ((args.length == 1 || args.length == 4) && size.label.equalsIgnoreCase(args[args.length - 1])) return size;
        }

        return null;
    }

    /**
     * The words with the coordinates. Without them it is the block where the player stands.
     * This also turns ~ into numbers, because the client itself adds half a block to the player's position there.
     */
    public static String[] coordinates(String[] args, double... player)
    {
        String[] words = args.length < 3 ? new String[] {"~", "~", "~"} : args.clone();

        for (int i = 0; i < 3; ++i)
        {
            if (!words[i].startsWith("~")) continue;

            try
            {
                double offset = words[i].length() == 1 ? 0 : Double.parseDouble(words[i].substring(1));
                words[i] = String.valueOf((long) Math.floor(Math.floor(player[i]) + offset));
            }
            catch (NumberFormatException e)
            {
                // leave the word, so the game shows its own message about a wrong number
            }
        }

        return words;
    }

    /** The chat lines after an error: how to use the command. */
    public static String[] help()
    {
        return new String[] {
            "\u00a7eHow to use it: " + USAGE,
            "/" + COMMAND + "  - the CCE shulker goes where you stand",
            "/" + COMMAND + " 5000 70 5000  - the CCE shulker goes near these coordinates",
            "/" + COMMAND + " 5000 70 5000 " + SMALL.label + "  - the same with the smaller suppressor"
        };
    }

    /** The same as find(), but for the place where the CCE shulker goes. That is the jukebox, between the comparators. */
    public int[] findForShulker(int x, int y, int z)
    {
        return this.find(x, y, z + 2);
    }

    /** Copies the schematic out of the mod, because Litematica loads files and saves their path with the placement. */
    public Path save(Path schematics, int type) throws IOException
    {
        Path file = schematics.resolve(COMMAND).resolve(this.label).resolve("type" + type + ".schematic");
        Files.createDirectories(file.getParent());

        try (InputStream in = SpotFinder.class.getResourceAsStream("/schematics/" + this.folder + "/type" + type + ".schematic"))
        {
            if (in == null) throw new IOException("it is missing in the mod");
            Files.copy(in, file, StandardCopyOption.REPLACE_EXISTING);
        }

        return file;
    }

    /** The name of the placement for a spot from find(). */
    public String nameOf(int[] spot)
    {
        return "Suppressor " + this.label + " at " + text(spot, 0, 0, 0);
    }

    /** The chat lines for a spot from find(). */
    public String[] report(int[] spot)
    {
        return new String[] {
            "\u00a7aSuppressor " + this.label + " (type " + spot[0] + ") is in Litematica.",
            "South comparator: " + text(spot, 0, 0, 0) + ", north comparator: " + text(spot, 0, 0, -4),
            "Jukebox, where the CCE shulker goes: " + text(spot, 0, 0, -2),
            "Lowest corner: " + text(spot, this.cornerX, this.cornerY, this.cornerZ),
            "Missing on each side: a wooden plank under the comparator, the comparator, and a lever on the plank's east side.",
            "\u00a7eDo not move, rotate or mirror it. It only works in this exact place."
        };
    }

    private static String text(int[] spot, int x, int y, int z)
    {
        return (spot[1] + x) + " " + (spot[2] + y) + " " + (spot[3] + z);
    }

    /** For check_spots.py: reads "x y z" lines and prints the answers of both sizes. */
    public static void main(String[] args)
    {
        Scanner in = new Scanner(System.in);

        while (in.hasNextInt())
        {
            int x = in.nextInt(), y = in.nextInt(), z = in.nextInt();

            for (SpotFinder size : values())
            {
                int[] s = size.find(x, y, z);
                System.out.println(s == null ? "none" : s[0] + " " + s[1] + " " + s[2] + " " + s[3]);
            }
        }
    }
}

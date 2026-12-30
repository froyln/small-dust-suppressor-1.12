package dev.froyln.smallsuppressor;

import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.Scanner;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * The same calculation as tools/find_spot.py, for the suppressors that the command offers, and everything else
 * that the LiteLoader, Forge and Ornithe versions share. No Minecraft classes here, because their names differ.
 * mod/check_spots.py checks that the mod and the script give the same answers.
 */
public enum SpotFinder
{
    BIG("11x11x21", "11x11x21", "size_pair", -4, -6, -12, 11, 11, 21, Good.PAIR),
    SMALL("9x9x17", "9x9x17", "size_pair9", -3, -5, -10, 9, 9, 17, Good.PAIR9),
    /** The south half of SMALL, with a chest instead of the jukebox. The CCE shulker is made with a button next to it. */
    CHEST("chest", "9x9x10", "size_chest", -3, -5, -3, 9, 9, 10, Good.PAIR9),
    /** Smaller versions of CHEST with less reserve: a narrow one, and one that is 7 blocks high. */
    CHEST7("chest7", "chest7", "size_chest7", -2, -5, -3, 8, 9, 10, Good.CHEST7),
    FLAT("flat", "flat", "size_flat", -4, -4, -3, 11, 7, 10, Good.FLAT),
    /** The smallest one. Its net also fills the space around the chest, so it is used from the north. */
    MINI("mini", "mini", "size_mini", -2, -5, -3, 7, 9, 9, Good.MINI),
    /** It has one comparator and only works with two Java settings on the server. */
    JAVA("java", "9x9x9", "size_9", -3, -5, -4, 9, 9, 9, Good.SIZE9);

    /** For every schematic type, pairs of (5 bits above bit 16, lowest 5 bits) where it works. */
    private static class Good
    {
        static final int[][] PAIR = {
            {0, 3, 8, 11, 16, 19, 24, 27},
            {1, 4, 9, 12, 17, 20, 25, 28},
            {2, 3, 10, 11, 18, 19, 26, 27},
            {3, 4, 11, 12, 19, 20, 27, 28},
            {4, 12, 12, 20, 20, 28, 28, 4},
            {13, 20, 29, 4},
            {6, 12, 14, 20, 22, 28, 30, 4},
            {7, 14, 7, 30, 15, 22, 23, 14, 23, 30, 31, 6},
            {5, 4, 13, 12, 21, 20, 29, 28}
        };
        static final int[][] PAIR9 = PAIR.clone();
        static final int[][] CHEST7 = {
            {0, 4, 0, 20, 8, 12, 16, 4, 16, 20, 24, 28},
            {1, 0, 9, 8, 17, 16, 25, 24},
            {2, 24, 10, 0, 10, 16, 18, 8, 26, 0, 26, 16},
            {3, 20, 11, 12, 19, 4, 27, 28},
            {4, 31, 12, 7, 20, 15, 28, 23},
            {5, 28, 13, 4, 13, 20, 21, 12, 29, 4, 29, 20},
            {6, 4, 6, 12, 6, 20, 6, 26, 6, 28, 14, 2, 14, 4, 14, 12, 14, 18, 14, 20, 14, 28, 22, 4, 22, 10, 22, 12, 22, 20, 22, 28, 30, 2, 30, 4, 30, 12, 30, 18, 30, 20, 30, 28},
            {7, 30, 15, 6, 23, 14, 31, 22}
        };
        static final int[][] FLAT = {
            {0, 27, 8, 3, 16, 11, 24, 19},
            {1, 27, 9, 3, 17, 11, 25, 19},
            {2, 5, 2, 21, 10, 13, 18, 5, 18, 21, 26, 29},
            {3, 2, 3, 18, 11, 10, 19, 2, 19, 18, 27, 26},
            {4, 31, 12, 7, 20, 15, 28, 23},
            {5, 28, 13, 4, 13, 20, 21, 12, 29, 4, 29, 20},
            {6, 1, 14, 9, 22, 17, 30, 25},
            {7, 28, 15, 4, 23, 12, 31, 20}
        };
        static final int[][] MINI = {
            {0, 27, 8, 3, 8, 19, 16, 11, 24, 3, 24, 19},
            {1, 28, 9, 4, 9, 20, 17, 12, 25, 4, 25, 20},
            {2, 27, 10, 3, 10, 19, 18, 11, 26, 3, 26, 19},
            {3, 2, 11, 10, 19, 18, 27, 26},
            {4, 1, 12, 9, 20, 17, 28, 25},
            {5, 28, 13, 4, 13, 20, 21, 12, 29, 4, 29, 20},
            {6, 7, 6, 23, 14, 15, 22, 7, 22, 23, 30, 31},
            {7, 4, 7, 20, 15, 12, 23, 4, 23, 20, 31, 28}
        };
        static final int[][] SIZE9 = {
            {0, 30, 8, 6, 8, 22, 16, 14, 24, 6, 24, 22},
            {1, 2, 9, 10, 17, 18, 25, 26},
            {2, 23, 10, 15, 18, 7, 26, 31},
            {3, 27, 11, 19, 19, 11, 27, 3},
            {4, 31, 12, 7, 12, 23, 20, 15, 28, 7, 28, 23},
            {5, 28, 13, 20, 21, 12, 29, 4},
            {6, 23, 14, 15, 22, 7, 30, 31},
            {7, 27, 7, 28, 15, 4, 15, 19, 15, 20, 23, 11, 23, 12, 31, 3, 31, 4, 31, 20}
        };

        static
        {
            PAIR9[4] = new int[] {4, 15, 4, 31, 12, 23, 20, 15, 20, 31, 28, 7};
        }
    }

    private static final int REACH = 24;

    public static final String COMMAND = "small-suppressor";
    public static final String WRONG = "Wrong command.";
    public static final String NO_PLACE = "No place found. Keep Y between 8 and 240.";
    public static final String NOT_SAVED = "Could not save the schematic: ";
    public static final String NOT_LOADED = "Litematica could not load the schematic.";

    // Colors of the chat
    private static final Pattern CODES = Pattern.compile("(\u00a7.)+");
    private static final String TITLE = "\u00a76\u00a7l", TEXT = "\u00a77", POSITION = "\u00a7b", SHULKER = "\u00a7d",
            TYPE_THIS = "\u00a7a", WARNING = "\u00a7e", BULLET = "\u00a78 \u00bb ";

    public static final String USAGE = TYPE_THIS + "/" + COMMAND + " " + WARNING + "[" + BIG.word + "|" + SMALL.word + "|" + CHEST.word + "|" + CHEST7.word + "|" + FLAT.word + "|" + MINI.word + "|" + JAVA.word + "] "
            + POSITION + "[<x> <y> <z>]";

    /** What the player types to choose this suppressor. */
    private final String word;
    private final String size, folder;
    /** Lowest corner of the space it needs, counted from the south comparator. */
    private final int cornerX;
    public final int cornerY, cornerZ;
    private final int sizeX, sizeY, sizeZ;
    private final int[][] good;

    SpotFinder(String word, String size, String folder, int cornerX, int cornerY, int cornerZ, int sizeX, int sizeY, int sizeZ, int[][] good)
    {
        this.word = word;
        this.size = size;
        this.folder = folder;
        this.cornerX = cornerX;
        this.cornerY = cornerY;
        this.cornerZ = cornerZ;
        this.sizeX = sizeX;
        this.sizeY = sizeY;
        this.sizeZ = sizeZ;
        this.good = good;
    }

    /** Lowest corner of this schematic, counted from the south comparator. The FLAT ones differ in width. */
    public int cornerX(int type)
    {
        if (this == FLAT) return type == 1 ? -4 : type == 3 ? -2 : -3;
        return this.cornerX;
    }

    /** These break a chest, and the CCE shulker is made with a button next to them. */
    private boolean hasChest()
    {
        return this == CHEST || this == CHEST7 || this == FLAT || this == MINI;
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

        for (int type = 0; type < this.good.length; ++type)
        {
            int[] pairs = this.good[type];

            for (int i = 0; i < pairs.length; i += 2)
            {
                if (pairs[i] == (first & 31) && pairs[i + 1] == low) return type;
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

    /**
     * The suppressor for the words after the command, or null when they are wrong.
     * Its name and the coordinates are optional, and the name can be before or after the coordinates.
     */
    public static SpotFinder fromArguments(String[] args)
    {
        if (args.length == 0) return BIG;
        if (args.length == 3) return named(args[0]) == null && named(args[2]) == null ? BIG : null; // a name leaves too few numbers
        if (args.length != 1 && args.length != 4) return null;

        SpotFinder first = named(args[0]);
        return first != null ? first : named(args[args.length - 1]);
    }

    private static SpotFinder named(String word)
    {
        for (SpotFinder suppressor : values())
        {
            if (suppressor.word.equalsIgnoreCase(word) || suppressor.size.equalsIgnoreCase(word)) return suppressor;
        }

        return null;
    }

    /**
     * The words with the coordinates. Without them it is the block where the player stands.
     * This also turns ~ into numbers, because the client itself adds half a block to the player's position there.
     */
    public static String[] coordinates(String[] args, double... player)
    {
        String[] words = new String[] {"~", "~", "~"};
        if (args.length >= 3) System.arraycopy(args, args.length == 4 && named(args[0]) != null ? 1 : 0, words, 0, 3);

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

    /** The chat lines after an error: how to use the command. The closed chat shows only 10 lines, with the error and the wrapped ones. */
    public static String[] help()
    {
        return paint(
            TITLE + "How to use it: " + USAGE,
            example("", "where you stand"),
            example(" 5000 70 5000", "near these coordinates"),
            example(" " + SMALL.word, "smaller, less reserve"),
            example(" " + CHEST.word, "half as big, only 2 restarts"),
            example(" " + FLAT.word, "7 blocks high, less reserve"),
            example(" " + MINI.word, "smallest, only 2 restarts"),
            example(" " + JAVA.word, "9x9x9, needs Java arguments")
        );
    }

    private static String example(String words, String meaning)
    {
        return BULLET + TYPE_THIS + "/" + COMMAND + words + TEXT + "  " + meaning;
    }

    /** The same as find(), but for the place where the CCE shulker goes. That is the last jukebox. */
    public int[] findForShulker(int x, int y, int z)
    {
        return this.hasChest() ? this.find(x - 1, y - 2, z + 3) : this.find(x, y, z + 2);
    }

    /** Copies the schematic out of the mod, because Litematica loads files and saves their path with the placement. */
    public Path save(Path schematics, int type) throws IOException
    {
        Path file = schematics.resolve(COMMAND).resolve(this.size).resolve("type" + type + ".schematic");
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
        return "Suppressor " + this.size + " at " + text(spot, 0, 0, 0);
    }

    /** The chat lines for a spot from find(). At most 10 with the wrapped ones, because the closed chat shows no more. */
    public String[] report(int[] spot)
    {
        String title = TITLE + "Suppressor " + this.size + TYPE_THIS + " is in Litematica " + TEXT + "(type " + spot[0] + ")";
        String shulker = line("CCE shulker and jukebox", SHULKER + text(spot, 0, 0, -2));
        String south = POSITION + text(spot, 0, 0, 0);
        String add = WARNING + "a wooden plank, the comparator on it, and a lever on the plank's east side";
        String fixed = "\u00a7cDo not move, rotate or mirror it.";

        if (this.hasChest())
        {
            return paint(title, line("CCE shulker and jukebox", SHULKER + text(spot, 1, 2, -3)),
                line("Chest and first shulker", SHULKER + text(spot, 0, 0, -2)),
                line("Button", POSITION + text(spot, 0, 1, -2)),
                line("Comparator", south + (this == MINI ? TEXT + ", switch block " + POSITION + text(spot, 0, 1, 1) + TEXT + ", use it from the north" : "")),
                line("You add in this order", WARNING + "1 wooden plank, 2 lever on its east side, turned ON, 3 comparator on top"),
                line("Restart", WARNING + "after loading, and after the comparator floats"), fixed);
        }

        if (this != JAVA)
        {
            return paint(title, shulker,
                line("Comparators", south + TEXT + " (south) and " + POSITION + text(spot, 0, 0, -4) + TEXT + " (north)"),
                line("You add on each side", add), fixed);
        }

        return paint(title, shulker, line("Comparator", south),
            line("You add in this order", WARNING + "1 wooden plank, 2 lever on its east side, turned ON, 3 comparator on top"), fixed,
            TITLE + "The server (or your instance) must start with:",
            line("Java argument", TYPE_THIS + "-Xss320k"),
            line("Linux variable", TYPE_THIS + "GLIBC_TUNABLES=glibc.pthread.stack_cache_size=0"));
    }

    /** Repeats the color before every word, because the chat forgets it when it wraps a line. */
    private static String[] paint(String... lines)
    {
        for (int i = 0; i < lines.length; ++i)
        {
            StringBuilder painted = new StringBuilder();
            String color = "";

            for (String word : lines[i].split("(?<= )"))
            {
                painted.append(color).append(word);
                Matcher codes = CODES.matcher(word);
                while (codes.find()) color = codes.group();
            }

            lines[i] = painted.toString();
        }

        return lines;
    }

    private static String line(String name, String value)
    {
        return BULLET + TEXT + name + ": " + value;
    }

    private static String text(int[] spot, int x, int y, int z)
    {
        return (spot[1] + x) + " " + (spot[2] + y) + " " + (spot[3] + z);
    }

    /** For check_spots.py: reads "x y z" lines and prints the answers of every size, with the corner. */
    public static void main(String[] args)
    {
        Scanner in = new Scanner(System.in);

        while (in.hasNextInt())
        {
            int x = in.nextInt(), y = in.nextInt(), z = in.nextInt();

            for (SpotFinder size : values())
            {
                int[] s = size.find(x, y, z);
                System.out.println(s == null ? "none" : s[0] + " " + s[1] + " " + s[2] + " " + s[3]
                        + " " + size.cornerX(s[0]) + " " + size.cornerY + " " + size.cornerZ);
            }
        }
    }
}

package dev.froyln.smallsuppressor;

import java.util.Scanner;

/**
 * The same calculation as tools/find_spot.py, for the two-comparator machines.
 * mod/check_spots.py checks that both give the same answers.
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

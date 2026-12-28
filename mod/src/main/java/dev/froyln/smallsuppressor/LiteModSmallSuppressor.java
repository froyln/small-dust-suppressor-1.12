package dev.froyln.smallsuppressor;

import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.Arrays;
import com.mumfrey.liteloader.OutboundChatFilter;
import net.minecraft.client.Minecraft;
import net.minecraft.command.CommandBase;
import net.minecraft.command.CommandException;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.text.ITextComponent;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.util.text.TextComponentTranslation;
import net.minecraft.util.text.TextFormatting;
import fi.dy.masa.litematica.data.DataManager;
import fi.dy.masa.litematica.data.SchematicHolder;
import fi.dy.masa.litematica.schematic.ISchematic;
import fi.dy.masa.litematica.schematic.placement.SchematicPlacement;
import fi.dy.masa.litematica.schematic.placement.SchematicPlacementManager;

/** Adds the client command /small-suppressor, which puts the right schematic in Litematica at the closest place that works. */
public class LiteModSmallSuppressor implements OutboundChatFilter
{
    private static final String COMMAND = "/small-suppressor";
    private static final String USAGE = "Usage: " + COMMAND + " <x> <y> <z> [11x11x21|9x9x17]";

    @Override
    public String getName()
    {
        return "Small Suppressor";
    }

    @Override
    public String getVersion()
    {
        return "@VERSION@";
    }

    @Override
    public void init(File configPath)
    {
    }

    @Override
    public void upgradeSettings(String version, File configPath, File oldConfigPath)
    {
    }

    /** Returning false keeps the message on the client, so the server never sees the command. */
    @Override
    public boolean onSendChatMessage(String message)
    {
        String[] words = message.trim().split("\\s+");

        if (!words[0].equalsIgnoreCase(COMMAND)) return true;

        try
        {
            this.run(Arrays.copyOfRange(words, 1, words.length));
        }
        catch (CommandException e)
        {
            error(new TextComponentTranslation(e.getMessage(), e.getErrorObjects()));
        }
        catch (IOException e)
        {
            error(new TextComponentString("Could not save the schematic: " + e));
        }

        return false;
    }

    private void run(String[] args) throws CommandException, IOException
    {
        SpotFinder size = SpotFinder.BIG;

        if (args.length == 4)
        {
            size = Arrays.stream(SpotFinder.values()).filter(s -> s.label.equalsIgnoreCase(args[3])).findFirst().orElse(null);
        }

        if (args.length < 3 || args.length > 4 || size == null)
        {
            error(new TextComponentString(USAGE));
            return;
        }

        BlockPos wanted = CommandBase.parseBlockPos(Minecraft.getMinecraft().player, args, 0, false); // also reads ~
        int[] spot = size.find(wanted.getX(), wanted.getY(), wanted.getZ());

        if (spot == null)
        {
            error(new TextComponentString("No place found. Keep Y between 8 and 240."));
            return;
        }

        BlockPos south = new BlockPos(spot[1], spot[2], spot[3]);
        BlockPos corner = south.add(size.cornerX, size.cornerY, size.cornerZ);
        ISchematic schematic = SchematicHolder.getInstance().getOrLoad(this.save(size, spot[0]));

        if (schematic == null)
        {
            error(new TextComponentString("Litematica could not load the schematic."));
            return;
        }

        this.place(schematic, corner, "Suppressor " + size.label + " at " + text(south));

        BlockPos north = south.north(4);
        say(TextFormatting.GREEN + "Suppressor " + size.label + " (type " + spot[0] + ") is in Litematica.");
        say("South comparator: " + text(south) + ", north comparator: " + text(north));
        say("Jukebox: " + text(south.north(2)) + ", lowest corner: " + text(corner));
        say("Missing on each side: a wooden plank under the comparator, the comparator, and a lever on the plank's east side.");
        say(TextFormatting.YELLOW + "Do not move, rotate or mirror it. It only works in this exact place.");
    }

    /** Copies the schematic out of the mod, because Litematica loads files and saves their path with the placement. */
    private Path save(SpotFinder size, int type) throws IOException
    {
        Path file = DataManager.getSchematicsBaseDirectory().resolve("small-suppressor").resolve(size.label).resolve("type" + type + ".schematic");
        Files.createDirectories(file.getParent());

        try (InputStream in = LiteModSmallSuppressor.class.getResourceAsStream("/schematics/" + size.folder + "/type" + type + ".schematic"))
        {
            if (in == null) throw new IOException("it is missing in the mod");
            Files.copy(in, file, StandardCopyOption.REPLACE_EXISTING);
        }

        return file;
    }

    private void place(ISchematic schematic, BlockPos corner, String name)
    {
        SchematicPlacementManager manager = DataManager.getSchematicPlacementManager();

        for (SchematicPlacement old : manager.getAllPlacementsOfSchematic(schematic))
        {
            if (old.getName().equals(name)) manager.removeSchematicPlacement(old); // typed again: put it back as it should be
        }

        // The last false matters: with true Litematica moves the origin in front of the player
        SchematicPlacement placement = SchematicPlacement.createFor(schematic, corner, name, true, false);
        manager.addSchematicPlacement(placement, false);
        manager.setSelectedSchematicPlacement(placement);
    }

    private static String text(BlockPos pos)
    {
        return pos.getX() + " " + pos.getY() + " " + pos.getZ();
    }

    private static void error(ITextComponent message)
    {
        message.getStyle().setColor(TextFormatting.RED);
        show(message);
    }

    private static void say(String message)
    {
        show(new TextComponentString(message));
    }

    private static void show(ITextComponent message)
    {
        EntityPlayer player = Minecraft.getMinecraft().player;
        player.sendMessage(message);
    }
}

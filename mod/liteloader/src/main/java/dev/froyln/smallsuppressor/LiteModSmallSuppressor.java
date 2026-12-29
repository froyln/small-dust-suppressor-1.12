package dev.froyln.smallsuppressor;

import java.io.File;
import java.io.IOException;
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

        if (!words[0].equalsIgnoreCase("/" + SpotFinder.COMMAND)) return true;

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
            error(new TextComponentString(SpotFinder.NOT_SAVED + e));
        }

        return false;
    }

    private void run(String[] args) throws CommandException, IOException
    {
        SpotFinder size = SpotFinder.fromArguments(args);
        if (size == null) throw new CommandException(SpotFinder.WRONG);

        EntityPlayer player = Minecraft.getMinecraft().player;
        BlockPos wanted = CommandBase.parseBlockPos(player, SpotFinder.coordinates(args, player.posX, player.posY, player.posZ), 0, false);
        int[] spot = size.findForShulker(wanted.getX(), wanted.getY(), wanted.getZ());
        if (spot == null) throw new CommandException(SpotFinder.NO_PLACE);

        ISchematic schematic = SchematicHolder.getInstance().getOrLoad(size.save(DataManager.getSchematicsBaseDirectory(), spot[0]));
        if (schematic == null) throw new CommandException(SpotFinder.NOT_LOADED);

        SchematicPlacementManager manager = DataManager.getSchematicPlacementManager();
        String name = size.nameOf(spot);

        for (SchematicPlacement old : manager.getAllPlacementsOfSchematic(schematic))
        {
            if (old.getName().equals(name)) manager.removeSchematicPlacement(old); // typed again: put it back as it should be
        }

        BlockPos corner = new BlockPos(spot[1] + size.cornerX(spot[0]), spot[2] + size.cornerY, spot[3] + size.cornerZ);
        // The last false matters: with true Litematica moves the origin in front of the player
        SchematicPlacement placement = SchematicPlacement.createFor(schematic, corner, name, true, false);
        manager.addSchematicPlacement(placement, false);
        manager.setSelectedSchematicPlacement(placement);

        for (String line : size.report(spot)) show(new TextComponentString(line));
    }

    private static void error(ITextComponent message)
    {
        message.getStyle().setColor(TextFormatting.RED);
        show(message);
        for (String line : SpotFinder.help()) show(new TextComponentString(line));
    }

    private static void show(ITextComponent message)
    {
        Minecraft.getMinecraft().player.sendMessage(message);
    }
}

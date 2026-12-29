package dev.froyln.smallsuppressor;

import java.io.IOException;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.command.AbstractCommand;
import net.minecraft.server.command.exception.CommandException;
import net.minecraft.server.command.source.CommandSource;
import net.minecraft.text.Formatting;
import net.minecraft.text.LiteralText;
import net.minecraft.text.Text;
import net.minecraft.text.TranslatableText;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Vec3d;
import net.ornithemc.osl.entrypoints.api.client.ClientModInitializer;
import litematica.data.DataManager;
import litematica.data.SchematicHolder;
import litematica.schematic.ISchematic;
import litematica.schematic.placement.SchematicPlacement;
import litematica.schematic.placement.SchematicPlacementManager;
import litematica.util.LitematicaDirectories;
import malilib.registry.Registry;

/** Adds the client command /small-suppressor, which puts the right schematic in Litematica at the closest place that works. */
public class SmallSuppressorOrnithe extends AbstractCommand implements ClientModInitializer
{
    @Override
    public void initClient()
    {
        Registry.CLIENT_COMMAND_HANDLER.register(this);
    }

    @Override
    public String getName()
    {
        return SpotFinder.COMMAND;
    }

    @Override
    public String getUsage(CommandSource source)
    {
        return SpotFinder.USAGE;
    }

    @Override
    public boolean canUse(MinecraftServer server, CommandSource source)
    {
        return true; // it runs on the client, so no operator rights
    }

    @Override
    public void run(MinecraftServer server, CommandSource source, String[] args)
    {
        try
        {
            run(source, args);
        }
        catch (CommandException e)
        {
            Text message = new TranslatableText(e.getMessage(), e.getArgs());
            message.getStyle().setColor(Formatting.RED);
            source.sendMessage(message);
            for (String line : SpotFinder.help()) source.sendMessage(new LiteralText(line));
        }
    }

    private static void run(CommandSource source, String[] args) throws CommandException
    {
        SpotFinder size = SpotFinder.fromArguments(args);
        if (size == null) throw new CommandException(SpotFinder.WRONG);

        Vec3d player = source.getCommandSourcePos();
        BlockPos wanted = parseBlockPos(source, SpotFinder.coordinates(args, player.x, player.y, player.z), 0, false);
        int[] spot = size.findForShulker(wanted.getX(), wanted.getY(), wanted.getZ());
        if (spot == null) throw new CommandException(SpotFinder.NO_PLACE);

        ISchematic schematic;

        try
        {
            schematic = SchematicHolder.getInstance().getOrLoad(size.save(LitematicaDirectories.getSchematicsBaseDirectory(), spot[0]));
        }
        catch (IOException e)
        {
            throw new CommandException(SpotFinder.NOT_SAVED + e);
        }

        if (schematic == null) throw new CommandException(SpotFinder.NOT_LOADED);

        SchematicPlacementManager manager = DataManager.getSchematicPlacementManager();
        String name = size.nameOf(spot);

        for (SchematicPlacement old : manager.getAllPlacementsOfSchematic(schematic))
        {
            if (old.getName().equals(name)) manager.removeSchematicPlacement(old); // typed again: put it back as it should be
        }

        BlockPos corner = new BlockPos(spot[1] + size.cornerX(spot[0]), spot[2] + size.cornerY, spot[3] + size.cornerZ);
        // The last false matters: with true Litematica moves the origin in front of the player
        SchematicPlacement placement = SchematicPlacement.create(schematic, corner, name, true, false);
        manager.addSchematicPlacement(placement, false);
        manager.setSelectedSchematicPlacement(placement);

        for (String line : size.report(spot)) source.sendMessage(new LiteralText(line));
    }
}

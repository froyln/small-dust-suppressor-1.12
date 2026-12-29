package dev.froyln.smallsuppressor;

import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import net.minecraft.command.CommandBase;
import net.minecraft.command.CommandException;
import net.minecraft.command.ICommandSender;
import net.minecraft.server.MinecraftServer;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Vec3d;
import net.minecraft.util.text.ITextComponent;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.util.text.TextComponentTranslation;
import net.minecraft.util.text.TextFormatting;
import net.minecraftforge.client.ClientCommandHandler;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.event.FMLInitializationEvent;
import fi.dy.masa.litematica.data.DataManager;
import fi.dy.masa.litematica.data.SchematicHolder;
import fi.dy.masa.litematica.schematic.LitematicaSchematic;
import fi.dy.masa.litematica.schematic.placement.SchematicPlacement;
import fi.dy.masa.litematica.schematic.placement.SchematicPlacementManager;
import fi.dy.masa.litematica.util.WorldUtils;

/** Adds the client command /small-suppressor, which puts the right schematic in Litematica at the closest place that works. */
@Mod(modid = "smallsuppressor", name = "Small Suppressor", version = "@VERSION@", clientSideOnly = true,
     acceptedMinecraftVersions = "[1.12.2]", dependencies = "required-after:malilib;required-after:litematica")
public class SmallSuppressorForge extends CommandBase
{
    @Mod.EventHandler
    public void init(FMLInitializationEvent event)
    {
        ClientCommandHandler.instance.registerCommand(this);
    }

    @Override
    public String getName()
    {
        return SpotFinder.COMMAND;
    }

    @Override
    public String getUsage(ICommandSender sender)
    {
        return SpotFinder.USAGE;
    }

    @Override
    public boolean checkPermission(MinecraftServer server, ICommandSender sender)
    {
        return true; // it runs on the client, so no operator rights
    }

    @Override
    public void execute(MinecraftServer server, ICommandSender sender, String[] args)
    {
        try
        {
            run(sender, args);
        }
        catch (CommandException e)
        {
            ITextComponent message = new TextComponentTranslation(e.getMessage(), e.getErrorObjects());
            message.getStyle().setColor(TextFormatting.RED);
            sender.sendMessage(message);
            for (String line : SpotFinder.help()) sender.sendMessage(new TextComponentString(line));
        }
    }

    private static void run(ICommandSender sender, String[] args) throws CommandException
    {
        SpotFinder size = SpotFinder.fromArguments(args);
        if (size == null) throw new CommandException(SpotFinder.WRONG);

        Vec3d player = sender.getPositionVector();
        BlockPos wanted = parseBlockPos(sender, SpotFinder.coordinates(args, player.x, player.y, player.z), 0, false);
        int[] spot = size.findForShulker(wanted.getX(), wanted.getY(), wanted.getZ());
        if (spot == null) throw new CommandException(SpotFinder.NO_PLACE);

        LitematicaSchematic schematic = load(size, spot[0]);
        if (schematic == null) throw new CommandException(SpotFinder.NOT_LOADED);

        SchematicPlacementManager manager = DataManager.getSchematicPlacementManager();
        String name = size.nameOf(spot);

        for (SchematicPlacement old : new ArrayList<>(manager.getAllPlacementsOfSchematic(schematic)))
        {
            if (old.getName().equals(name)) manager.removeSchematicPlacement(old); // typed again: put it back as it should be
        }

        BlockPos corner = new BlockPos(spot[1] + size.cornerX(spot[0]), spot[2] + size.cornerY, spot[3] + size.cornerZ);
        SchematicPlacement placement = SchematicPlacement.createFor(schematic, corner, name, true, true);
        manager.addSchematicPlacement(placement, false);
        manager.setSelectedSchematicPlacement(placement);

        for (String line : size.report(spot)) sender.sendMessage(new TextComponentString(line));
    }

    /** Litematica for Forge only places .litematic files, so let it convert the .schematic first. */
    private static LitematicaSchematic load(SpotFinder size, int type) throws CommandException
    {
        try
        {
            File file = size.save(DataManager.getSchematicsBaseDirectory().toPath(), type).toFile();
            File converted = new File(file.getParentFile(), "type" + type + ".litematic");

            if (!converted.isFile())
            {
                WorldUtils.convertSchematicaSchematicToLitematicaSchematic(
                        file.getParentFile(), file.getName(), file.getParentFile(), converted.getName(), true, false, message -> {});
            }

            return SchematicHolder.getInstance().getOrLoad(converted);
        }
        catch (IOException e)
        {
            throw new CommandException(SpotFinder.NOT_SAVED + e);
        }
    }
}

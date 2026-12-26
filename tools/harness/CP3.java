import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.item.*; import net.minecraft.util.*; import net.minecraft.util.math.*; import net.minecraft.tileentity.*; import java.util.*;
// [CCE shulker][comparator][jukebox]: does one CCE shulker make the next one?
public class CP3 extends S1 {
  static String root(Throwable e){while(e.getCause()!=null)e=e.getCause();return e.getClass().getSimpleName();}
  static void t(String n,Runnable r){String s="ok";try{r.run();}catch(Throwable e){s=root(e);}System.out.println(n+": "+s);}
  public static void main(String[] a){CP3 w=new CP3();
    for(int i=0;i<12;i++)w.put(new BlockPos(i,63,0),Blocks.STONE.getDefaultState());
    BlockPos S=new BlockPos(0,64,0);w.put(S,Blocks.JUKEBOX.getDefaultState());TileEntity j=new BlockJukebox.TileEntityJukebox();w.setTileEntity(S,j);w.put(S,Blocks.PURPLE_SHULKER_BOX.getDefaultState());
    System.out.println("start: "+w.getBlockState(S).getBlock().getLocalizedName()+" with "+(w.getTileEntity(S)==null?"null":w.getTileEntity(S).getClass().getSimpleName()));
    for(int k=0;k<3;k++){BlockPos s=new BlockPos(2*k,64,0),D=s.east(),J=D.east();System.out.println("-- copy "+(k+1));
      IBlockState c=Blocks.UNPOWERED_COMPARATOR.getDefaultState().withProperty(BlockHorizontal.FACING,EnumFacing.WEST);
      t("place comparator",()->w.setBlockState(D,c,11));t("  placed by",()->c.getBlock().onBlockPlacedBy(w,D,c,null,ItemStack.EMPTY));
      t("place jukebox",()->w.setBlockState(J,Blocks.JUKEBOX.getDefaultState(),11));
      System.out.println("  comparator "+(w.getBlockState(D).getBlock()==Blocks.UNPOWERED_COMPARATOR)+" jukebox "+(w.getBlockState(J).getBlock()==Blocks.JUKEBOX)+" tick pending "+w.isBlockTickPending(D,Blocks.UNPOWERED_COMPARATOR));
      t("insert disc",()->((BlockJukebox)Blocks.JUKEBOX).insertRecord(w,J,w.getBlockState(J),new ItemStack(Items.RECORD_13)));
      System.out.println("  has_record "+w.getBlockState(J).getValue(BlockJukebox.HAS_RECORD));
      t("break jukebox",()->w.setBlockState(J,Blocks.AIR.getDefaultState(),3));
      t("place shulker",()->w.setBlockState(J,Blocks.PURPLE_SHULKER_BOX.getDefaultState(),11));
      TileEntity e=w.getTileEntity(J);System.out.println("  result: "+w.getBlockState(J).getBlock().getTranslationKey()+" with "+(e==null?"null":e.getClass().getSimpleName()));}}
}

import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.item.*; import net.minecraft.util.*; import net.minecraft.util.math.*; import net.minecraft.tileentity.*; import java.util.*;
// Shorter recipe: float the comparator, break a dropper instead of a jukebox, no disc. Then a button is the suppressor. args: net stackKB runs X Y Z [container]
public class DP extends RP {
  static DP make(String f,int X,int Y,int Z)throws Exception{RP r=load(f,X,Y,Z);DP w=new DP();w.X=X;w.Y=Y;w.Z=Z;w.du=r.du;for(int x=-12;x<13;x++)for(int y=-12;y<13;y++)for(int z=-12;z<13;z++){IBlockState s=r.getBlockState(r.q(x,y,z));if(s.getBlock()!=Blocks.AIR)w.put(w.q(x,y,z),s);}return w;}
  String te(BlockPos p){TileEntity t=getChunk(p).getTileEntityMap().get(p);return getBlockState(p).getBlock().getTranslationKey()+"+"+(t==null?"none":t.getClass().getSimpleName());}
  IBlockState cmp(EnumFacing f){return Blocks.UNPOWERED_COMPARATOR.getDefaultState().withProperty(BlockHorizontal.FACING,f);}
  public static void main(String[] a)throws Exception{ss=Long.parseLong(a[1])*1024;int n=Integer.parseInt(a[2]),X=Integer.parseInt(a[3]),Y=Integer.parseInt(a[4]),Z=Integer.parseInt(a[5]);Block box=Block.getBlockFromName(a.length>6?a[6]:"dropper");int one=0,full=0;
    IBlockState AIR=Blocks.AIR.getDefaultState(),SH=Blocks.PURPLE_SHULKER_BOX.getDefaultState();
    for(int k=0;k<n;k++){DP w=make(a[0],X,Y,Z);BlockPos J=w.q(0,0,-2);w.setBlockState(J,box.getDefaultState(),3);
      ((IInventory0)(()->{TileEntity t=w.getTileEntity(J);if(t instanceof net.minecraft.inventory.IInventory)((net.minecraft.inventory.IInventory)t).setInventorySlotContents(0,new ItemStack(Items.STICK,5));})).run();
      boolean armed=w.arm();w.act("breakBox",()->w.setBlockState(J,AIR,3));w.log.append("| left: "+w.te(J)+" | ");
      w.act("place shulker",()->w.setBlockState(J,SH,11));w.log.append(w.te(J)+" ");
      // the net is not needed any more: clear the area as a player could, then hold a button on another block so that it checks the shulker first
      for(int x=-12;x<13;x++)for(int y=-12;y<13;y++)for(int z=-12;z<13;z++){BlockPos c=w.q(x,y,z);if(!c.equals(J))w.put(c,AIR);}
      BlockPos b=J.north(),sup=b.west();w.put(sup,ST());
      boolean may=((BlockButton)Blocks.STONE_BUTTON).canPlaceBlockOnSide(w,b,EnumFacing.EAST);IBlockState bs=((BlockButton)Blocks.STONE_BUTTON).getStateForPlacement(w,b,EnumFacing.EAST,0,0,0,0,null);
      w.log.append("button may be placed "+may+" ");w.act("place button",()->w.setBlockState(b,bs,11));w.log.append(w.getBlockState(b).getBlock().getTranslationKey()+" ");
      String r=w.act("update button",()->w.neighborChanged(b,Blocks.STONE,b));boolean g=r.startsWith("ClassCast");if(g)one++;
      if(g){ // use the button to make a jukebox CCE shulker
        BlockPos B2=b.east(),G=B2.up(),JJ=G.east();w.put(JJ.down(),ST());w.log.append("|| ");w.setBlockState(JJ,Blocks.JUKEBOX.getDefaultState(),3);
        for(int s=0;s<2;s++){w.act("B2",()->w.setBlockState(B2,ST(),3));w.act("G",()->w.setBlockState(G,w.cmp(EnumFacing.WEST),3));w.act("break B2",()->w.setBlockState(B2,AIR,3));w.log.append("floats "+w.getBlockState(G).getBlock().getTranslationKey()+" ");
          if(s==0)w.act("disc",()->((BlockJukebox)Blocks.JUKEBOX).insertRecord(w,JJ,w.getBlockState(JJ),new ItemStack(Items.RECORD_13)));else w.act("break JJ",()->w.setBlockState(JJ,AIR,3));w.log.append(w.te(JJ)+" ");}
        w.act("shulker 2",()->w.setBlockState(JJ,SH,11));w.log.append(w.te(JJ)+" ");BlockPos C=JJ.east();w.put(C.down(),ST());w.act("comparator",()->w.setBlockState(C,w.cmp(EnumFacing.WEST),3));String z=w.act("update comparator",()->w.neighborChanged(C,Blocks.STONE,C));if(z.startsWith("ClassCast"))full++;}
      if(k<1||!g)System.out.println(k+" armed "+armed+" "+w.log);}
    System.out.println(a[0].replaceAll(".*/","")+" "+box.getTranslationKey()+": button suppressor "+one+"/"+n+", then full CCE shulker "+full+"/"+n);System.exit(0);}
  interface IInventory0{void run();}
}

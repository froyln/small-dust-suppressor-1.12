import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.item.*; import net.minecraft.util.*; import net.minecraft.util.math.*; import net.minecraft.tileentity.*; import java.util.*;
// full CCE recipe on lever-triggered net, real code. args: file stackKB machines X Y Z
public class RP extends S1 { int X,Y,Z; List<BlockPos> du=new ArrayList<>(); static long ss; StringBuilder log=new StringBuilder();
  BlockPos q(int x,int y,int z){return p(X+x,Y+y,Z+z);}
  static final IBlockState ST(){return Blocks.STONE.getDefaultState();}
  String act(String n,Runnable r)throws Exception{dep=0;mx=0;if(n.startsWith("break")||n.equals("disc"))Thread.sleep(1500);String s=run(r,ss);boolean o=s.startsWith("Stack");if(!s.startsWith("no")&&!o)log.append("["+n+":"+s+"]");log.append(n+(o?"!"+mx:"")+" ");return o?"X":s;}
  boolean C(){return Blocks.UNPOWERED_COMPARATOR.isSameDiode(getBlockState(q(0,0,0)));}
  boolean arm()throws Exception{ // returns true if comparator floats and net charged
    if(getBlockState(q(1,0,1)).getBlock()==Blocks.AIR)act("Q",()->setBlockState(q(1,0,1),ST(),3));act("B",()->setBlockState(q(0,-1,0),ST(),3));
    act("L",()->setBlockState(q(1,-1,0),Blocks.LEVER.getDefaultState().withProperty(BlockLever.FACING,BlockLever.EnumOrientation.EAST),3));
    act("C",()->{setBlockState(q(0,0,0),Blocks.UNPOWERED_COMPARATOR.getDefaultState().withProperty(BlockHorizontal.FACING,EnumFacing.NORTH),3);});
    act("tick",()->{IBlockState s=getBlockState(q(0,0,0));s.getBlock().updateTick(this,q(0,0,0),s,rand);});
    if(getBlockState(q(0,0,1)).getValue(BlockRedstoneWire.POWER)!=15){log.append("a-not-lit ");return false;}
    act("Lon",()->((BlockLever)Blocks.LEVER).onBlockActivated(this,q(1,-1,0),getBlockState(q(1,-1,0)),null,EnumHand.MAIN_HAND,EnumFacing.EAST,0,0,0));
    if(System.getProperty("dump")!=null){try(java.io.PrintWriter o=new java.io.PrintWriter(System.getProperty("dump"))){for(BlockPos b:du)o.println(b.getX()+" "+b.getY()+" "+b.getZ()+" "+getBlockState(b).getValue(BlockRedstoneWire.POWER));}System.exit(0);}
    String r=act("breakB",()->setBlockState(q(0,-1,0),Blocks.AIR.getDefaultState(),3));if(!C()){log.append("C-popped ");return false;}
    act("breakQ",()->setBlockState(q(1,0,1),Blocks.AIR.getDefaultState(),3));if(!C()){log.append("C-popped-on-Q ");return false;}return r.equals("X");}
  static RP load(String f,int X,int Y,int Z)throws Exception{Scanner s=new Scanner(new java.io.File(f));int x0=s.nextInt(),x1=s.nextInt(),y0=s.nextInt(),y1=s.nextInt(),r=s.nextInt();String g=s.next();RP w=new RP();w.X=X;w.Y=Y;w.Z=Z;int W=x1-x0+1,L=2*r+1;
    for(int i=0;i<g.length();i++){BlockPos b=w.q(x0+i%W,y0+i/(W*L),i/W%L-r);int c=g.charAt(i)-'0';if(c==1)w.put(b,Blocks.STAINED_HARDENED_CLAY.getDefaultState().withProperty(BlockColored.COLOR,net.minecraft.item.EnumDyeColor.CYAN));if(c==3)w.put(b,Blocks.STONE_SLAB.getDefaultState().withProperty(BlockSlab.HALF,BlockSlab.EnumBlockHalf.TOP));if(c==2){w.put(b,Blocks.REDSTONE_WIRE.getDefaultState());w.du.add(b);}}
    w.put(w.q(0,1,-1),Blocks.LEVER.getDefaultState().withProperty(BlockLever.FACING,BlockLever.EnumOrientation.UP_X).withProperty(BlockLever.POWERED,true));return w;}
  public static void main(String[] a)throws Exception{ss=Long.parseLong(a[1])*1024;int n=Integer.parseInt(a[2]),X=Integer.parseInt(a[3]),Y=Integer.parseInt(a[4]),Z=Integer.parseInt(a[5]);int ok=0;RP w=load(a[0],X,Y,Z);
    for(int k=0;k<n;k++){w.log.setLength(0);BlockPos J=w.q(0,0,-2);w.put(w.q(0,1,-1),w.getBlockState(w.q(0,1,-1)).withProperty(BlockLever.POWERED,true));w.removeTileEntity(J);w.put(J,Blocks.AIR.getDefaultState());w.setBlockState(J,Blocks.JUKEBOX.getDefaultState(),3);boolean good=false;
      if(w.arm()){w.act("disc",()->((BlockJukebox)Blocks.JUKEBOX).insertRecord(w,J,w.getBlockState(J),new ItemStack(Items.RECORD_13)));
        if(w.getBlockState(J).getBlock()==Blocks.JUKEBOX&&!w.getBlockState(J).getValue(BlockJukebox.HAS_RECORD)&&w.arm()){w.act("breakJ",()->w.setBlockState(J,Blocks.AIR.getDefaultState(),3));
          TileEntity t=w.getChunk(J).getTileEntityMap().get(J);if(w.getBlockState(J).getBlock()==Blocks.AIR&&t instanceof BlockJukebox.TileEntityJukebox){w.act("shulker",()->w.setBlockState(J,Blocks.PURPLE_SHULKER_BOX.getDefaultState(),3));w.act("Q",()->w.setBlockState(w.q(1,0,1),ST(),3));w.act("Koff",()->((BlockLever)Blocks.LEVER).onBlockActivated(w,w.q(0,1,-1),w.getBlockState(w.q(0,1,-1)),null,EnumHand.MAIN_HAND,EnumFacing.EAST,0,0,0));w.act("B",()->w.setBlockState(w.q(0,-1,0),ST(),3));
            w.act("C",()->w.setBlockState(w.q(0,0,0),Blocks.UNPOWERED_COMPARATOR.getDefaultState().withProperty(BlockHorizontal.FACING,EnumFacing.NORTH),3));String r=w.act("poke",()->w.neighborChanged(w.q(0,0,0),Blocks.STONE,J));good=r.startsWith("ClassCast");w.put(w.q(0,0,0),Blocks.AIR.getDefaultState());w.setBlockState(w.q(0,-1,0),Blocks.AIR.getDefaultState(),3);}else w.log.append("noTE ");}else w.log.append("disc/arm failed ");}
      if(good)ok++;if(k<1||!good)System.out.println(k+" "+good+" "+w.log);}
    System.out.println("CCE "+ok+"/"+n+" dust "+w.du.size());System.exit(0);}
}

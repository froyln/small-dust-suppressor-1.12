import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.nbt.*; import net.minecraft.util.math.*; import java.util.*;
// Full recipe with the snow cascade, from its schematic file: SC FILE X Y Z [RUNS] (lowest corner), default stack.
// RUNS repeats it in the same Java session, 1 s apart, so Java can optimise the code
public class SC extends H {
  Map<BlockPos,IBlockState> file=new LinkedHashMap<>(); BlockPos B,C,J; int ox,oy,oz;
  void silent(BlockPos p,IBlockState s){rawDust(p,0);getChunk(p).getBlockStorageArray()[p.getY()>>4].set(p.getX()&15,p.getY()&15,p.getZ()&15,s);}
  // closed trapdoors, and everything that popped is put back
  void refill(){for(Map.Entry<BlockPos,IBlockState> e:file.entrySet())if(!e.getKey().equals(J)&&getBlockState(e.getKey())!=e.getValue())silent(e.getKey(),e.getValue());}
  // a hand opens a trapdoor with flag 2, without block updates
  void open(){for(BlockPos q:file.keySet())if(getBlockState(q).getBlock()==Blocks.TRAPDOOR)setBlockState(q,getBlockState(q).withProperty(BlockTrapDoor.OPEN,true),2);}
  int popped(){int n=0;for(Map.Entry<BlockPos,IBlockState> e:file.entrySet())if(e.getValue().getBlock()==Blocks.SNOW_LAYER&&getBlockState(e.getKey())!=e.getValue())n++;return n;}
  boolean floats(){return getBlockState(C).getBlock() instanceof BlockRedstoneComparator;}
  static boolean so(String s){return s.startsWith("StackOverflow");}
  public static void main(String[] a)throws Exception{java.io.PrintStream O=System.out;Bootstrap.register();System.setOut(O);
    for(int k=a.length>4?Integer.parseInt(a[4]):1;k>0;k--){recipe(a,O);if(k>1)Thread.sleep(1000);}System.exit(0);}
  static void recipe(String[] a,java.io.PrintStream O)throws Exception{SC w=new SC();int X=Integer.parseInt(a[1]),Y=Integer.parseInt(a[2]),Z=Integer.parseInt(a[3]);
    NBTTagCompound t=CompressedStreamTools.readCompressed(new java.io.FileInputStream(a[0]));int W=t.getShort("Width"),L=t.getShort("Length"),H=t.getShort("Height");byte[] id=t.getByteArray("Blocks"),dt=t.getByteArray("Data");
    for(int y=0;y<H;y++)for(int z=0;z<L;z++)for(int x=0;x<W;x++){int i=(y*L+z)*W+x;if(id[i]==0)continue;IBlockState s=Block.getBlockById(id[i]&255).getStateFromMeta(dt[i]);BlockPos q=p(X+x,Y+y,Z+z);w.file.put(q,s);if(s.getBlock()==Blocks.JUKEBOX)w.J=q;if(s.getBlock() instanceof BlockRedstoneComparator)w.C=q;}
    w.B=w.C.down();w.refill();w.setBlockState(w.J,Blocks.JUKEBOX.getDefaultState(),3);w.setBlockState(w.C,w.file.get(w.C),2);
    String r="";int n=0;
    for(int k=0;k<2;k++){w.refill();r+=" kept"+w.popped();w.open();r+="/"+w.popped();
      boolean s=so(run(()->w.setBlockToAir(w.B),0))&&w.floats();n+=s?1:0;r+=" popped"+w.popped();
      for(BlockPos q:new ArrayList<>(w.file.keySet()))if(!q.equals(w.B)&&!q.equals(w.C)&&!q.equals(w.J)&&w.getBlockState(q)!=w.file.get(q))w.silent(q,w.file.get(q));
      w.open();
      if(k==0){s=so(run(()->((BlockJukebox)Blocks.JUKEBOX).insertRecord(w,w.J,w.getBlockState(w.J),new net.minecraft.item.ItemStack(Items.RECORD_13)),0))&&!w.getBlockState(w.J).getValue(BlockJukebox.HAS_RECORD);}
      else s=so(run(()->w.setBlockToAir(w.J),0));
      n+=s?1:0;}
    run(()->w.setBlockState(w.J,Blocks.WHITE_SHULKER_BOX.getDefaultState(),11),0);
    w.silent(w.B,w.file.get(w.B));w.silent(w.C,w.file.get(w.C));
    String e=run(()->w.neighborChanged(w.C,Blocks.STONE,w.C.up()),0);
    O.println(X+" "+Y+" "+Z+": "+n+" of 4 shots, "+(e.startsWith("ClassCast")?"CCE shulker":"MISS "+e)+" |"+r);}
}

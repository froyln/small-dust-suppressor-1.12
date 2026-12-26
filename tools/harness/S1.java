import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.util.*; import net.minecraft.util.math.*; import java.util.*;
// real game code: lever-switched net. args: gene stackKB(0=default) flips X Y Z
public class S1 extends H { static{java.io.PrintStream P0=System.out;Bootstrap.register();System.setOut(P0);}
  int dep=0,mx=0,tot=0;public void neighborChanged(BlockPos p,Block b,BlockPos f){tot++;if(++dep>mx)mx=dep;try{super.neighborChanged(p,b,f);}finally{dep--;}}
  void put(BlockPos p,IBlockState s){net.minecraft.world.chunk.Chunk c=getChunk(p);int i=p.getY()>>4;if(c.getBlockStorageArray()[i]==null)c.getBlockStorageArray()[i]=new net.minecraft.world.chunk.storage.ExtendedBlockStorage(i<<4,false);c.getBlockStorageArray()[i].set(p.getX()&15,p.getY()&15,p.getZ()&15,s);}
  public static void main(String[] a)throws Exception{Scanner s=new Scanner(new java.io.File(a[0]));int R=s.nextInt(),HL=s.nextInt(),HU=s.nextInt();s.nextInt();s.nextInt();String g=s.next();long ss=Long.parseLong(a[1])*1024;int n=Integer.parseInt(a[2]);int X=Integer.parseInt(a[3]),Y=Integer.parseInt(a[4]),Z=Integer.parseInt(a[5]);S1 w=new S1();int W=2*R+1;
    IBlockState S=Blocks.END_STONE.getDefaultState(),SL=Blocks.STONE_SLAB.getDefaultState().withProperty(BlockSlab.HALF,BlockSlab.EnumBlockHalf.TOP);List<BlockPos> du=new ArrayList<>();
    for(int i=0;i<g.length();i++){BlockPos b=p(X+i%W-R,Y+i/(W*W)-HL,Z+i/W%W-R);int c=g.charAt(i)-'0';if(c==1)w.put(b,S);if(c==3)w.put(b,SL);if(c==2){w.put(b,Blocks.REDSTONE_WIRE.getDefaultState());du.add(b);}}
    BlockPos L=p(X-1,Y,Z);w.put(L,Blocks.LEVER.getDefaultState().withProperty(BlockLever.FACING,BlockLever.EnumOrientation.WEST));StringBuilder o=new StringBuilder();int ok=0;int[] z=new int[1];
    for(int k=0;k<n;k++){w.dep=0;w.mx=0;String up=run(()->flip(w,L),ss);int um=w.mx;int sum=0;for(BlockPos b:du)sum+=w.getBlockState(b).getValue(BlockRedstoneWire.POWER);w.dep=0;w.mx=0;String dn=run(()->flip(w,L),ss);if(dn.startsWith("Stack"))ok++;o.append(up.startsWith("no")?"":"UP! ").append(w.mx).append(dn.startsWith("Stack")?"X ":"- ");if(k==0)z[0]=sum;}
    System.out.println("overflow "+ok+"/"+n+" dust "+du.size()+" sum "+z[0]+" depths: "+o);System.exit(0);}
  static void flip(S1 w,BlockPos L){((BlockLever)Blocks.LEVER).onBlockActivated(w,L,w.getBlockState(L),null,EnumHand.MAIN_HAND,EnumFacing.WEST,0,0,0);}
}

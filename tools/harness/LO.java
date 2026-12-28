import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.item.*; import net.minecraft.util.*; import net.minecraft.util.math.*; import net.minecraft.tileentity.*; import java.util.*;
// depth of the comparator's server tick when loading again after a disc shot. args: net X Y Z rounds old|new
public class LO {
  public static void main(String[] a)throws Exception{RP.ss=320*1024;RP w=RP.load(a[0],Integer.parseInt(a[1]),Integer.parseInt(a[2]),Integer.parseInt(a[3]));int n=Integer.parseInt(a[4]);boolean old=a[5].equals("old");
    BlockPos J=w.q(0,0,-2);int tk=0,tickX=0,shots=0,discs=0;Map<String,Integer> ov=new TreeMap<>();List<Integer> ds=new ArrayList<>();
    for(int k=0;k<n;k++){w.removeTileEntity(J);w.put(J,Blocks.AIR.getDefaultState());w.setBlockState(J,Blocks.JUKEBOX.getDefaultState(),3);
      String[] order=old?new String[]{"Q","B","C","tick","L","Lon"}:new String[]{"Q","B","L","Lon","C","tick"};
      for(String o:order){Runnable r=null;
        if(o.equals("Q")){if(w.getBlockState(w.q(1,0,1)).getBlock()!=Blocks.AIR)continue;r=()->w.setBlockState(w.q(1,0,1),RP.ST(),3);}
        if(o.equals("B"))r=()->w.setBlockState(w.q(0,-1,0),RP.ST(),3);
        if(o.equals("L"))r=()->w.setBlockState(w.q(1,-1,0),Blocks.LEVER.getDefaultState().withProperty(BlockLever.FACING,BlockLever.EnumOrientation.EAST),3);
        if(o.equals("Lon"))r=()->((BlockLever)Blocks.LEVER).onBlockActivated(w,w.q(1,-1,0),w.getBlockState(w.q(1,-1,0)),null,EnumHand.MAIN_HAND,EnumFacing.EAST,0,0,0);
        if(o.equals("C"))r=()->w.setBlockState(w.q(0,0,0),Blocks.UNPOWERED_COMPARATOR.getDefaultState().withProperty(BlockHorizontal.FACING,EnumFacing.NORTH),3);
        if(o.equals("tick"))r=()->{IBlockState s=w.getBlockState(w.q(0,0,0));s.getBlock().updateTick(w,w.q(0,0,0),s,w.rand);};
        String x=w.act(o,r);if(x.equals("X"))ov.merge(o,1,Integer::sum);if(o.equals("tick")){ds.add(w.mx);if(x.equals("X"))tickX++;}}
      if(w.act("breakB",()->w.setBlockState(w.q(0,-1,0),Blocks.AIR.getDefaultState(),3)).equals("X")&&w.C())shots++;
      w.act("breakQ",()->w.setBlockState(w.q(1,0,1),Blocks.AIR.getDefaultState(),3));
      if(w.act("disc",()->((BlockJukebox)Blocks.JUKEBOX).insertRecord(w,J,w.getBlockState(J),new ItemStack(Items.RECORD_13))).equals("X"))discs++;
      if(w.C())w.setBlockState(w.q(0,0,0),Blocks.AIR.getDefaultState(),2);}
    Collections.sort(ds);System.out.println(a[0].replaceAll(".*/|.txt","")+" "+a[5]+" rounds "+n+" shots "+shots+" discs "+discs+" | server tick depth: middle "+ds.get(ds.size()/2)+" max "+ds.get(ds.size()-1)+" CRASHES "+tickX+" | overflow while placing "+ov);System.exit(0);}
}

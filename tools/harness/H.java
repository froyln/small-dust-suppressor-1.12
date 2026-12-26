import net.minecraft.block.*; import net.minecraft.block.state.IBlockState; import net.minecraft.init.*; import net.minecraft.world.*; import net.minecraft.world.chunk.*; import net.minecraft.world.storage.*; import net.minecraft.profiler.Profiler; import net.minecraft.util.math.*; import net.minecraft.util.*; import net.minecraft.entity.Entity; import java.util.*;
public class H extends World {
  static class CP implements IChunkProvider { H w; Map<Long,Chunk> m=new HashMap<>();
    public Chunk getLoadedChunk(int x,int z){return provideChunk(x,z);}
    public Chunk provideChunk(int x,int z){long k=ChunkPos.asLong(x,z);Chunk c=m.get(k);if(c==null){c=new Chunk(w,x,z);m.put(k,c);c.onLoad();}return c;}
    public boolean tick(){return false;} public String makeString(){return "";} public boolean isChunkGeneratedAt(int x,int z){return true;} }
  static WorldInfo info(){return new WorldInfo(new WorldSettings(1L,GameType.SURVIVAL,true,false,WorldType.FLAT),"t");}
  H(){super(null,info(),new WorldProviderEnd(),new Profiler(),false); chunkProvider=createChunkProvider(); info.getClass();}
  static final WorldInfo info=null==null?H.info():null;
  protected IChunkProvider createChunkProvider(){CP c=new CP();c.w=this;return c;}
  protected boolean isChunkLoaded(int x,int z,boolean a){return true;}
  int ents=0; public boolean spawnEntity(Entity e){ents++;return true;}
  public boolean checkLight(BlockPos p){return false;}
  // ---- helpers
  static BlockPos p(int x,int y,int z){return new BlockPos(x,y,z);}
  void raw(BlockPos p,IBlockState s){setBlockState(p,s,16);}
  static String run(Runnable r,long ss) throws Exception {String[] o={"no overflow"};long t=System.nanoTime();
    Thread th=new Thread(null,()->{try{r.run();}catch(Throwable e){Throwable c=e;while(c.getCause()!=null)c=c.getCause();o[0]=c.getClass().getSimpleName();}},"Server thread",ss);
    th.start();th.join();return o[0]+" "+(System.nanoTime()-t)/1000000+"ms";}
  static int count(H w,Block b,int r){int n=0;for(int x=-r;x<=r;x++)for(int z=-r;z<=r;z++)for(int y=60;y<90;y++)if(w.getBlockState(p(x,y,z)).getBlock()==b)n++;return n;}
  static Boolean tr(){return true;}
  static H dust(int r,int ox,int oz){H w=new H();
    for(int x=-r-1;x<=r+1;x++)for(int z=-r-1;z<=r+1;z++)w.raw(p(ox+x,63,oz+z),Blocks.END_STONE.getDefaultState());
    // settled field: power = 15-(taxicab-1), source at centre
    for(int x=-r;x<=r;x++)for(int z=-r;z<=r;z++){int d=Math.abs(x)+Math.abs(z);if(d==0||d>r)continue;
      w.rawDust(p(ox+x,64,oz+z),Math.max(0,16-d));}
    w.raw(p(ox,64,oz),Blocks.REDSTONE_BLOCK.getDefaultState());return w;}
  void rawDust(BlockPos p,int pow){IBlockState s=Blocks.REDSTONE_WIRE.getDefaultState().withProperty(BlockRedstoneWire.POWER,pow);
    getChunk(p);Chunk c=getChunk(p);if(c.getBlockStorageArray()[p.getY()>>4]==null)c.setBlockState(p,Blocks.STONE.getDefaultState());c.getBlockStorageArray()[p.getY()>>4].set(p.getX()&15,p.getY()&15,p.getZ()&15,s);}
  public static void main(String[] a) throws Exception { Bootstrap.register(); long ss=a.length>0?Long.parseLong(a[0])*1024:0;
    for(int n:new int[]{500,1000,1500,2000,3000,4000,6000}){H w=new H();
      for(int i=0;i<n;i++){w.raw(p(0,63,i-n/2),Blocks.REDSTONE_BLOCK.getDefaultState());}
      for(int i=0;i<n;i++){BlockPos q=p(0,64,i-n/2);w.rawDust(q,0);w.getChunk(q).getBlockStorageArray()[4].set(q.getX()&15,0,q.getZ()&15,Blocks.GOLDEN_RAIL.getDefaultState());}
      System.out.println("rails "+n+": "+run(()->w.neighborChanged(p(0,64,-n/2),Blocks.STONE,p(0,65,-n/2)),ss));}
    for(int r:new int[]{4,6,8,10,12,15})for(int[] o:new int[][]{{0,0},{5,3},{100,-70}}){H w=dust(r,o[0],o[1]);int d=0;for(int x=-r;x<=r;x++)for(int z=-r;z<=r;z++){int q=Math.abs(x)+Math.abs(z);if(q>0&&q<=r)d++;}
      System.out.println("dust diamond r="+r+" n="+d+" at "+o[0]+","+o[1]+": "+run(()->w.setBlockToAir(p(o[0],64,o[1])),ss));}
    System.exit(0);}
}
package com.yusuf.kardiyonotlarim;
import android.app.Activity;import android.content.Intent;import android.net.Uri;import android.os.Bundle;import android.webkit.*;import android.view.MotionEvent;import android.widget.Toast;
import java.io.*;import java.net.*;import org.json.*;
public class MainActivity extends Activity{
 WebView w;String pending;volatile boolean sideBtn;volatile int lastTool,lastBs;
 boolean sideStroke;int[] wl=new int[2];
 @Override public boolean dispatchTouchEvent(MotionEvent e){int t=e.getToolType(0),bs=e.getButtonState(),a=e.getActionMasked();lastTool=t;lastBs=bs;
  boolean pen=t==MotionEvent.TOOL_TYPE_STYLUS||t==MotionEvent.TOOL_TYPE_ERASER;
  sideBtn=t==MotionEvent.TOOL_TYPE_ERASER||(pen&&(bs&(MotionEvent.BUTTON_STYLUS_PRIMARY|MotionEvent.BUTTON_STYLUS_SECONDARY|MotionEvent.BUTTON_SECONDARY))!=0);
  if(a==MotionEvent.ACTION_DOWN)sideStroke=sideBtn&&e.getPointerCount()==1;
  if(sideStroke&&w!=null){w.getLocationOnScreen(wl);int ph=a==MotionEvent.ACTION_DOWN?0:(a==MotionEvent.ACTION_UP||a==MotionEvent.ACTION_CANCEL)?2:1;
   if(ph==1){for(int h=0;h<e.getHistorySize();h++)w.evaluateJavascript("App.side(1,"+(e.getHistoricalX(0,h)+e.getRawX()-e.getX()-wl[0])+","+(e.getHistoricalY(0,h)+e.getRawY()-e.getY()-wl[1])+")",null);}
   w.evaluateJavascript("App.side("+ph+","+(e.getRawX()-wl[0])+","+(e.getRawY()-wl[1])+")",null);
   if(ph==2)sideStroke=false;return true;}
  return super.dispatchTouchEvent(e);}
 static String rd(InputStream i)throws IOException{ByteArrayOutputStream o=new ByteArrayOutputStream();byte[] b=new byte[8192];int n;while((n=i.read(b))>0)o.write(b,0,n);i.close();return o.toString("UTF-8");}
 public class B{
  File f(String k){return new File(getFilesDir(),k.replaceAll("[^a-zA-Z0-9_-]","_")+".json");}
  @JavascriptInterface public synchronized boolean save(String k,String v){try{File t=new File(getFilesDir(),"tmp.part");FileOutputStream o=new FileOutputStream(t);o.write(v.getBytes("UTF-8"));o.getFD().sync();o.close();return t.renameTo(f(k));}catch(Exception e){return false;}}
  @JavascriptInterface public synchronized String load(String k){try{return rd(new FileInputStream(f(k)));}catch(Exception e){return "";}}
  @JavascriptInterface public void exportFile(final String name,final String data){runOnUiThread(new Runnable(){public void run(){pending=data;Intent i=new Intent(Intent.ACTION_CREATE_DOCUMENT);i.addCategory(Intent.CATEGORY_OPENABLE);i.setType("application/json");i.putExtra(Intent.EXTRA_TITLE,name);go(i,1);}});}
  @JavascriptInterface public void importFile(){runOnUiThread(new Runnable(){public void run(){Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT);i.addCategory(Intent.CATEGORY_OPENABLE);i.setType("*/*");go(i,2);}});}
  @JavascriptInterface public String remote(){try{return rd(new FileInputStream(new File(getFilesDir(),"remote/content.js")));}catch(Exception e){return "";}}
  @JavascriptInterface public boolean side(){return sideBtn;}
  @JavascriptInterface public String dbg(){return "tool="+lastTool+" bs="+lastBs;}
  @JavascriptInterface public String remoteApp(){try{return rd(new FileInputStream(new File(getFilesDir(),"remote/app.js")));}catch(Exception e){return "";}}
  @JavascriptInterface public String bundled(){try{return rd(getAssets().open("content.js"));}catch(Exception e){return "";}}
  @JavascriptInterface public String remoteDir(){return "file://"+new File(getFilesDir(),"remote").getAbsolutePath()+"/";}
  @JavascriptInterface public void sync(final boolean manual){new Thread(new Runnable(){public void run(){String m=doSync();if(manual||m.startsWith("ok"))ui(m.startsWith("ok")?"App.updated()":"App.syncResult("+JSONObject.quote(m)+")");}}).start();}
  @JavascriptInterface public void exit(){runOnUiThread(new Runnable(){public void run(){moveTaskToBack(true);}});}
 }
static final String BASE="https://raw.githubusercontent.com/yusufcanaltindas-sys/kardiyoloji-notlarim/main/";
 byte[] get(String path)throws IOException{HttpURLConnection c=(HttpURLConnection)new URL(BASE+path+"?t="+System.currentTimeMillis()).openConnection();c.setConnectTimeout(8000);c.setReadTimeout(20000);c.setUseCaches(false);
  if(c.getResponseCode()!=200)throw new IOException("HTTP "+c.getResponseCode());InputStream in=c.getInputStream();ByteArrayOutputStream o=new ByteArrayOutputStream();byte[] b=new byte[16384];int n;while((n=in.read(b))>0)o.write(b,0,n);in.close();return o.toByteArray();}
 synchronized String doSync(){try{File dir=new File(getFilesDir(),"remote");JSONObject v=new JSONObject(new String(get("version.json"),"UTF-8"));long nv=v.getLong("v");
  long cur=-1;try{cur=new JSONObject(rd(new FileInputStream(new File(dir,"version.json")))).getLong("v");}catch(Exception e){}
  if(nv<=cur)return "Notlar güncel";File tmp=new File(getFilesDir(),"remote_tmp");del(tmp);tmp.mkdirs();JSONArray f=v.getJSONArray("files");
  for(int i=0;i<f.length();i++){String p=f.getString(i);if(p.contains(".."))continue;File out=new File(tmp,p);out.getParentFile().mkdirs();FileOutputStream o=new FileOutputStream(out);o.write(get(p));o.close();}
  FileOutputStream o=new FileOutputStream(new File(tmp,"version.json"));o.write(v.toString().getBytes("UTF-8"));o.close();
  File old=new File(getFilesDir(),"remote_old");del(old);if(dir.exists()&&!dir.renameTo(old))return "Güncelleme kaydedilemedi";if(!tmp.renameTo(dir))return "Güncelleme kaydedilemedi";del(old);return "ok";}
  catch(Exception e){return "Güncelleme denetlenemedi. İnternet bağlantını kontrol et.";}}
 static void del(File f){if(f.isDirectory())for(File c:f.listFiles())del(c);f.delete();}
 void ui(final String js){runOnUiThread(new Runnable(){public void run(){w.evaluateJavascript(js,null);}});}
 void go(Intent i,int c){try{startActivityForResult(i,c);}catch(Exception e){msg("Dosya seçici açılamadı");}}
 void msg(String s){Toast.makeText(this,s,Toast.LENGTH_LONG).show();}
 @Override protected void onActivityResult(int c,int r,Intent d){super.onActivityResult(c,r,d);if(r!=RESULT_OK||d==null||d.getData()==null)return;
  try{if(c==1&&pending!=null){OutputStream o=getContentResolver().openOutputStream(d.getData());o.write(pending.getBytes("UTF-8"));o.close();pending=null;msg("Yedek kaydedildi");}
  else if(c==2){String s=rd(getContentResolver().openInputStream(d.getData()));w.evaluateJavascript("App.importData("+JSONObject.quote(s).replace("\u2028","\\u2028").replace("\u2029","\\u2029")+")",null);}}catch(Exception e){msg("Dosya işlemi başarısız");}}
 @Override protected void onCreate(Bundle b){super.onCreate(b);w=new WebView(this);WebSettings s=w.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setTextZoom(100);s.setAllowContentAccess(false);s.setAllowFileAccess(true);
  w.addJavascriptInterface(new B(),"Native");w.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
  w.setWebViewClient(new WebViewClient(){@Override public boolean shouldOverrideUrlLoading(WebView v,String u){if(u.startsWith("http")){try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(u)));}catch(Exception e){msg("Bağlantı açılamadı");}}return true;}});
  if(new B().load("settings").contains("\"dark\":true")){w.setBackgroundColor(0xFF12161F);getWindow().getDecorView().setBackgroundColor(0xFF12161F);}setContentView(w);w.loadUrl("file:///android_asset/index.html");}
 long lastSync=0;
 @Override protected void onResume(){super.onResume();long n=System.currentTimeMillis();if(w!=null&&n-lastSync>60000){lastSync=n;w.evaluateJavascript("if(window.Native&&window.App)Native.sync(false)",null);}}
 @Override public void onBackPressed(){w.evaluateJavascript("App.back()",null);}
 @Override protected void onDestroy(){w.destroy();super.onDestroy();}
}

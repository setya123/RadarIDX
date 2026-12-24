<?php
declare(strict_types=1);
require __DIR__.'/config.php';
ini_set('display_errors','0');
date_default_timezone_set('Asia/Jakarta');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function sendResult($v){echo json_encode($v);exit;}
if(!function_exists('curl_multi_init')) sendResult(['error'=>'Aktifkan ekstensi PHP cURL.']);
$symbols=array_unique(explode(',',strtoupper((string)($_GET['s']??''))));
if(count($symbols)>5 || array_diff($symbols, preg_split('/\s+/',trim(SYMBOLS)))) sendResult(['error'=>'Kode di luar daftar.']);
$dir=sys_get_temp_dir().'/radar-'.substr(hash('sha256',__DIR__),0,20);
if(!is_dir($dir)) @mkdir($dir,0700);
$cache=is_dir($dir)&&is_writable($dir)&&!is_link($dir);
$m=curl_multi_init();$jobs=[];$rows=[];
foreach($symbols as $s){
 if(!preg_match('/^[A-Z]{4}$/D',$s)) continue;
 $path="$dir/$s.json";
 if($cache && @filemtime($path)>time()-TTL && ($hit=json_decode((string)@file_get_contents($path),true))){
  $rows[$s]=$hit+['cache'=>true];continue;
 }
 $ch=curl_init("https://query1.finance.yahoo.com/v8/finance/chart/$s.JK?interval=1d&range=1y");
 curl_setopt_array($ch,[CURLOPT_RETURNTRANSFER=>true,CURLOPT_TIMEOUT=>12,CURLOPT_CONNECTTIMEOUT=>5,CURLOPT_ENCODING=>'',CURLOPT_USERAGENT=>'Mozilla/5.0 (compatible; RadarIDX/1.0)']);
 $jobs[$s]=$ch;curl_multi_add_handle($m,$ch);
}
do{
 $rc=curl_multi_exec($m,$running);
 if($running && curl_multi_select($m,0.5)<0)usleep(10000);
}while($running && $rc===CURLM_OK);
$errors=[];while($msg=curl_multi_info_read($m))$errors[spl_object_id($msg["handle"])]=$msg["result"];
foreach($jobs as $s=>$ch){
 $code=curl_getinfo($ch,CURLINFO_HTTP_CODE);
 $x=json_decode((string)curl_multi_getcontent($ch),true)['chart']['result'][0]??[];
 $meta=$x['meta']??[];$q=$x['indicators']['quote'][0]??[];$bars=[];
 if($code===200 && ($meta['symbol']??'')==="$s.JK" && ($meta['currency']??'')==='IDR'){
  foreach($x['timestamp']??[] as $i=>$t){
   $h=$q['high'][$i]??null;$l=$q['low'][$i]??null;$c=$q['close'][$i]??null;$v=$q['volume'][$i]??null;
   if($l>0 && $h>=$c && $c>=$l && is_numeric($v) && $v>=0) $bars[date('Y-m-d',$t)]=[date('Y-m-d',$t),$h,$l,$c,$v];
  }
 }
 $stamp=(int)($meta['regularMarketTime']??0);
 $r=['error'=>$code===200?'Riwayat atau waktu tidak valid':($code?"HTTP $code":'Koneksi '.($errors[spl_object_id($ch)]??0))];
 if(count($bars)>=30 && array_key_last($bars)===date('Y-m-d',$stamp) && $stamp<=time()+300){
  $r=['bars'=>array_values($bars),'time'=>date('Y-m-d H:i',$stamp),'fetch'=>date('H:i:s')];
 }
 $rows[$s]=$r;
 if($cache && !isset($r['error']) && ($tmp=@tempnam($dir,'new'))){
  if(@file_put_contents($tmp,json_encode($r))) @rename($tmp,"$dir/$s.json");
  if(file_exists($tmp))@unlink($tmp);
 }
 curl_multi_remove_handle($m,$ch);
}
sendResult(['rows'=>$rows,'now'=>date('Y-m-d H:i')]);

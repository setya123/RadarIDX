const $=id=>document.getElementById(id);
const cols={s:'Kode ↗',status:'AGAIG',c:'Harga',area:'Buy Area',entry:'Entry',sl:'Stop Loss',t1:'TP1',t2:'TP2',t3:'TP3',rr:'RRR',rv:'RVOL',zone:'Posisi',res:'Resistance',atr:'ATR 14',pivot:'Tgl pivot',time:'Waktu harga',v:'Volume',source:'Sumber'};
const keys=Object.keys(cols);
let all=[],errors=[],mode=0,sort='rv',dir=-1,shown=[],demo=false,busy=false;
$('universe').textContent=symbols.join(' · ');
try{$('watch').value=localStorage.getItem('radar-watch')||''}catch{}
function render(){
 let latest=all.reduce((d,r)=>r.d>d?r.d:d,'');
 let valid=all.filter(r=>r.d===latest&&r.v>0),groups=[valid,valid.filter(r=>r.status==='Buy Confirmed'),valid.filter(r=>r.status==='Buy Potential'),valid.filter(r=>r.zone==='Dalam area')];
 $('tabs').innerHTML=groups.map((g,i)=>'<button data-i="'+i+'" class="'+(mode===i?'active':'')+'">'+['Saham aktif','Buy Confirmed','Buy Potential','Dalam Buy Area'][i]+'<b>'+g.length+'</b></button>').join('');
 $('head').innerHTML='<tr>'+keys.map(k=>'<th data-k="'+k+'">'+cols[k]+(k===sort?(dir<0?' ↓':' ↑'):'')+'</th>').join('')+'</tr>';
 shown=groups[mode].filter(r=>r.s.includes($('search').value.trim().toUpperCase())&&(!$('zone').value||r.zone===$('zone').value)&&(!$('reward').checked||r.rr>=2)&&(!$('volume').checked||r.rv>=1.5)).sort((a,b)=>a[sort]==null?b[sort]==null?0:1:b[sort]==null?-1:dir*(typeof a[sort]==='number'?a[sort]-b[sort]:a[sort].localeCompare(b[sort])));
 $('rows').innerHTML=shown.map(r=>'<tr>'+keys.map(k=>{
 let v=r[k]??'—',cl='';
 if(k==='s')v='<a target="_blank" rel="noopener" href="https://www.tradingview.com/chart/?symbol=IDX%3A'+r.s+'&interval=D">'+r.s+' ↗</a>';
 if(typeof v==='number')v=v.toLocaleString('id-ID',{maximumFractionDigits:2})+(['rv','rr'].includes(k)?'×':'');
 if(k==='sl')cl='red';
 if(k==='status')cl=v==='Buy Confirmed'?'ok':'warn';
 if(k==='zone'&&v==='Dalam area'||k==='rr'&&r.rr>=2||k==='rv'&&r.rv>=1.5)cl='ok';
 return '<td class="'+cl+'">'+v+'</td>';
 }).join('')+'</tr>').join('');
 $('summary').textContent=shown.length+' baris • Tanggal terbaru '+(latest||'—')+' • '+(all.length-valid.length)+' data lama atau volume nol disisihkan • Klik judul kolom untuk mengurutkan.';
 $('issues').textContent=errors.length?'Gagal dimuat: '+errors.join(' · '):'';
 $('csv').disabled=!shown.length||busy;
}
function add(s,r,now){
 if(!r?.bars){errors.push(s+' '+(r?.error||'tanpa data'));return}
 let x=scan(s,r.bars);
 if(!demo&&x.d===now.slice(0,10)&&(now.slice(11)<'16:30'||r.time.slice(11)<'16:00')&&x.status==='Buy Confirmed')x.status='Buy sementara';
 x.time=r.time;x.source=demo?'Demo':(r.cache?'Cache ':'Yahoo ')+r.fetch;all.push(x)
}
async function load(test=false){
 if(busy)return;
 let list=[...new Set($('watch').value.trim().toUpperCase().split(/[\s,]+/).filter(Boolean))];
 if(!test&&list.some(s=>!symbols.includes(s))){alert('Kode tidak tersedia: '+list.filter(s=>!symbols.includes(s)).join(', '));return}
 if(!test)try{localStorage.setItem('radar-watch',list.join(' '))}catch{}
 if(!list.length||test)list=symbols.slice();
 busy=true;demo=test;all=[];errors=[];let done=0;
 for(let id of ['demo','refresh','apply'])$(id).disabled=true;
 $('bar').max=list.length;$('bar').value=0;$('state').textContent='Mengambil data…';render();
 try{
 if(test){
 let d=await (await fetch('demo.json')).json();
 for(let s of Object.keys(d))add(s,{bars:d[s],time:'2026-12-23'},'');
 done=all.length;
 }else{
 let pending=list.slice();
 async function worker(){
 while(pending.length){
 let part=pending.splice(0,5);
 try{
 let res=await fetch('api.php?s='+part.join(','),{cache:'no-store',signal:AbortSignal.timeout(20000)});
 let data=await res.json();if(data.error)throw Error(data.error);
 for(let s of part)add(s,data.rows[s],data.now);
 }catch(e){errors.push(part.join(',')+' '+e.message)}
 done+=part.length;$('bar').value=done;$('state').textContent='Memindai '+done+' / '+list.length+' • Hasil sementara';render();
 }}
 await Promise.all([worker(),worker()]);
 }
 }catch(e){errors.push(e.message)}
 busy=false;$('bar').value=done;
 $('state').textContent=test?'DEMO • Riwayat tetap 23 Desember 2026':all.length?'Pemindaian selesai • '+all.length+' / '+list.length+' data diterima • Periksa waktu harga tiap saham.':'Tidak ada data. Periksa PHP cURL dan akses Yahoo Finance atau coba mode demo.';
 for(let id of ['demo','refresh','apply'])$(id).disabled=false;
 render();
}
$('head').onclick=e=>{let k=e.target.dataset.k;if(k){dir=k===sort?-dir:-1;sort=k;render()}};
$('tabs').onclick=e=>{let b=e.target.closest('button');if(b){mode=+b.dataset.i;render()}};
for(let id of ['search','zone','reward','volume'])$(id).oninput=render;
$('refresh').onclick=$('apply').onclick=()=>load();
$('demo').onclick=()=>load(true);
$('csv').onclick=()=>{
 let csv=[Object.values(cols),...shown.map(r=>keys.map(k=>typeof r[k]==='number'?+r[k].toFixed(4):r[k]??''))].map(row=>row.join(';')).join('\r\n');
 let a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+csv],{type:'text/csv;charset=utf-8'}));a.download=(demo?'DEMO-':'')+'AGAIG-'+shown[0].d+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
load();

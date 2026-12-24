function scan(s,a){
let up=true,e=a[0][1],i=0,atr=0,buy=false;
for(let j=0;j<a.length;j++){
let [d,h,l,c,v]=a[j],prev=j?a[j-1][3]:c,tr=Math.max(h,prev)-Math.min(l,prev);
atr=j<14?(atr*j+tr)/(j+1):(13*atr+tr)/14;
let t=j<13?Infinity:1.5*atr;
buy=false;
if(up){if(h>e){e=h;i=j}else if(e-l>=t){up=false;e=l;i=j}}
else if(l<e){e=l;i=j}else if(h-e>=t){buy=[e,i];up=true;e=h;i=j}
}
let [d,h,l,c,v]=a.at(-1),idx=buy?buy[1]:i;
let avg=a.slice(-21,-1).reduce((sum,x)=>sum+x[4],0)/20;
let row={s,d,c,v,atr,rv:avg?v/avg:null,status:buy?'Buy Confirmed':up?'Tanpa sinyal':'Buy Potential'};
if((up&&!buy)||!atr||!v)return row;
let low=buy?buy[0]:e;
let lo=tick(low,true),hi=tick(low+.5*atr),sl=tick(low-.5*atr);
row.pivot=a[idx][0];
if(sl<=0||hi<lo||sl>=lo)return row;
let entry=tick((lo+hi)/2,true),risk=entry-sl;
let levels=[];
for(let j=Math.max(2,a.length-61);j<a.length-2;j++){
 let h=a[j][1];
 if(h>entry && h===Math.max(...a.slice(j-2,j+3).map(x=>x[1])))levels.push(tick(h));
}
let res=levels.length?Math.min(...levels):null;
return Object.assign(row,{area:lo+'–'+hi,entry,sl,t1:tick(entry+2*risk,true),t2:tick(entry+3*risk,true),t3:tick(entry+4*risk,true),res,rr:res>entry?(res-entry)/risk:null,zone:c<=sl?'Lewat SL':c<lo?'Di bawah':c<=hi?'Dalam area':'Di atas'});
}
function tick(x,ceil=false){
 let step=x<200?1:x<500?2:x<2000?5:x<5000?10:25;
 return (ceil?Math.ceil:Math.floor)(x/step)*step;
}

DEFAULT = 'AADI AALI ABMM ACES ADCP ADES ADHI ADMG ADMR ADRO AEGS AGAR AGII AIMS AISA AKPI AKRA AKSI ALDO ALKA AMAN AMFG AMIN AMMN AMMS ANJT ANTM APII APLI APLN ARCI AREA ARII ARNA ARTA ARTI ASGR ASHA ASLC ASLI ASPI ASPR ASRI ASSA ATAP ATIC ATLA AUTO AVIA AWAN AXIO AYAM AYLS BABY BACH BAIK BALI BANK BAPI BATA BATR BAUT BAYU BBRM BBSS BCIP BDKR BELI BELL BESS BEST BIKE BINO BIPI BIPP BIRD BISI BKSL BLES BLOG BLTA BLTZ BLUE BMBL BMHS BMSR BMTR BOAT BOBA BOGA BOLT BOSS BRAM BRIS BRMS BRNA BRRC BSBK BSDE BSML BSSR BTPS BUAH BUDI BULL BUMI BWPT BYAN CAKK CAMP CANI CARE CASS CCSI CEKA CGAS CHEK CHEM CHIP CINT CITA CITY CLEO CLPI CMNP CMPP CMRY CNKO CNMA CPIN CPRO CRAB CRSN CSAP CSIS CSMI CSRA CTBN CTRA CYBR DADA DATA DAYA DCII DEFI DEPO DEWA DEWI DGIK DGNS DGWG DILD DIVA DKFT DKHH DMAS DMMX DMND DOOH DOSS DRMA DSFI DSNG DSSA DVLA DWGL DYAN EAST ECII EKAD ELIT ELPI ELSA ELTY EMDE ENAK ENRG ENZO EPAC EPMT ERAA ERAL ESIP ESSA ESTA EURO EXCL FAST FASW FILM FIMP FIRE FISH FLMC FMII FOOD FORE FPNI FUTR GDST GDYR GEMA GEMS GGRP GHON GIAA GJTL GLVA GMFI GMTD GOLD GOLF GOOD GPRA GPSO GRIA GRPH GRPM GTBO GULA GUNA GWSA GZCO HADE HAIS HAJJ HALO HATM HBAT HDIT HEAL HELI HERO HEXA HITS HOKI HOMI HOPE HRME HRTA HRUM HUMI HYGN IATA IBST ICBP ICON IDEA IDPR IFII IFSH IGAR IIKP IKAN IKBI IKPM IMPC INCI INCO INDF INDR INDS INDY INET INKP INPP INPS INTD INTP IOTF IPAC IPCM IPTV IRRA IRSX ISAP ISAT ISSP ITMA ITMG JARR JAST JATI JAWA JECX JELI JGLE JIHD JKON JMAS JPFA JRPT JSMR JTPE KAQI KARW KBLI KBLM KDSI KEEN KEJU KETR KIAS KICI KIJA KING KINO KIOS KJEN KKES KKGI KLAS KLBF KLIN KMDS KOBX KOCI KOIN KOKA KONI KOPI KOTA KPIG KREN KRYA KUAS LABA LABS LAJU LAND LCKM LEAD LFLO LION LIVE LMAX LMSH LOPI LPCK LPIN LPPF LRNA LSIP LTLS LUCK MAHA MAIN MANG MAPA MAPB MAPI MARK MBAP MBMA MBTO MCAS MCOL MDIA MDIY MDKA MDKI MDLA MEDS MEJA MERI MERK META MFMI MGLV MHKI MICE MIKA MINE MIRA MITI MKAP MKNT MKPI MKTR MLIA MLPL MLPT MMIX MMLP MNCN MORA MPIX MPMX MPOW MPPA MPRO MRAT MSIE MSIN MSJA MSKY MSTI MTDL MTEL MTFN MTLA MTMH MTPS MTSM MUTU MYOH MYOR NAIK NANO NASI NAYZ NCKL NELY NEST NFCX NICE NICL NIKL NPGF NRCA NSSS NTBK NZIA OASA OBAT OBMD OILS OKAS OLIV OMED PACK PAMG PANI PANR PART PBID PBSA PCAR PDES PDPP PEHA PEVE PGAS PGEO PGLI PGUN PICO PJAA PKPK PLAN PLIN PMJS PMUI PNBS PNGO POLI POLL POLU PORT POWR PPGL PPRE PPRI PPRO PRAY PRDA PRIM PSAB PSAT PSDN PSGO PSKT PSSI PTBA PTIS PTMP PTMR PTPS PTPW PTSN PTSP PURA PURI PZZA RAAM RAJA RALS RANC RBMS RCCC REAL RELF RGAS RISE RMKE RMKO ROCK RODA ROTI RSCH RSGK RUIS RUNS SAFE SAGE SAME SAMF SAPX SATU SBMA SCCO SCNP SCPI SDMU SEMA SGER SGRO SHID SICO SIDO SILO SIMP SINI SIPD SKBM SKLT SKRN SLIS SMAR SMBR SMCB SMDM SMDR SMGA SMGR SMIL SMKM SMLE SMMT SMRA SMSM SNLK SOCI SOFA SOHO SOLA SOSS SOTS SPMA SPOT SPRE SPTO SQMI SRTG SSIA SSTM STAA STTP SULI SUNI SUPR SURI SWID TALF TAMU TAPG TARA TAXI TBMS TCID TCPI TEBE TFAS TFCO TGKA TGUK TINS TIRA TIRT TKIM TLDN TLKM TMAS TMPO TNCA TOBA TOOL TOSK TOTL TOTO TPIA TPMA TRIS TRJA TRON TRST TRUK TSPC TYRE UCID UDNG UFOE ULTJ UNIC UNIQ UNTR UNVR URBN UVCR VAST VERN VICI VISI VIVA VKTR WAPO WBSA WEGE WEHA WGSH WIDI WIFI WINR WINS WIRG WOOD WOWS WTON YELO YPAS YUPI ZATA ZONE ZYRX'
ALLOWED = frozenset(DEFAULT.split())
# Radar IDX Syariah • adaptasi Confirmed + Potential dari AGAIG v3.8.1 oleh NPR
import gzip
import json
import math
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

WIB = timezone(timedelta(hours=7))
DEMO = Path(__file__).with_name("demo.json.gz")


def tick(x, up=False):
    step = 1 if x < 200 else 2 if x < 500 else 5 if x < 2000 else 10 if x < 5000 else 25
    return (math.ceil if up else math.floor)(x / step) * step


def scan(symbol, bars, stamp, provisional=False):
    rising, extreme, pivot = True, bars[0][1], 0
    atr, prev = 0, bars[0][3]
    for i, (day, high, low, close, volume) in enumerate(bars):
        tr = max(high, prev) - min(low, prev)
        prev = close
        atr = (atr * min(i, 13) + tr) / min(i + 1, 14)
        threshold = 1.5 * atr if i >= 13 else math.inf
        buy = None
        if rising:
            if high > extreme:
                extreme, pivot = high, i
            elif extreme - low >= threshold:
                rising, extreme, pivot = False, low, i
        elif low < extreme:
            extreme, pivot = low, i
        elif high - extreme >= threshold:
            buy = (extreme, pivot)
            rising, extreme, pivot = True, high, i

    avg = sum(bar[4] for bar in bars[-21:-1]) / 20
    status = ("Buy sementara" if provisional else "Buy Confirmed") if buy else (
        "Tanpa sinyal" if rising else "Buy Potential")
    row = {"Kode": symbol, "Sinyal": status, "Harga": close, "RVOL": volume / avg if avg else None,
           "Volume": volume, "ATR 14": atr, "Tanggal": day, "Harga WIB": stamp,
           "Grafik": f"https://www.tradingview.com/chart/?symbol=IDX%3A{symbol}&interval=D"}
    if (rising and not buy) or not atr or not volume:
        return row
    base, p = buy or (extreme, pivot)
    row["Pivot"] = bars[p][0]
    lo, hi, sl = tick(base, True), tick(base + atr / 2), tick(base - atr / 2)
    if not 0 < sl < lo <= hi:
        return row
    entry = tick((lo + hi) / 2, True)
    risk = entry - sl
    peaks = [tick(bars[j][1]) for j in range(max(2, len(bars)-61), len(bars)-2)
             if bars[j][1] > entry and bars[j][1] == max(b[1] for b in bars[j-2:j+3])]
    res = min(peaks, default=None)
    row.update({"Buy Area": f"{lo}–{hi}", "Entry": entry, "Stop Loss": sl,
                "Posisi": "Lewat SL" if close <= sl else "Di bawah" if close < lo else
                          "Dalam Area" if close <= hi else "Di atas",
                "Resistance": res, "RRR": (res-entry)/risk if res and res > entry else None})
    for n in (1, 2, 3):
        row[f"TP{n}"] = tick(entry + (n+1)*risk, True)
    return row


def fetch(symbol):
    if symbol not in ALLOWED:
        return None, "Di luar DES"
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}.JK"
        r = requests.get(url, params={"interval":"1d", "range":"1y"},
                         headers={"User-Agent":"Mozilla/5.0"}, timeout=(15, 20))
        r.raise_for_status()
        x = r.json()["chart"]["result"][0]
        m = x["meta"]
        if symbol not in ALLOWED or m.get("exchangeName") != "JKT" or m.get("instrumentType") != "EQUITY" or m["symbol"] != symbol+".JK" or m["currency"] != "IDR":
            return None, "Simbol atau mata uang tidak sesuai"
        stamp = datetime.fromtimestamp(m["regularMarketTime"], WIB)
        q = x["indicators"]["quote"][0]
        history = {}
        for ts, h, l, c, v in zip(x["timestamp"], q["high"], q["low"], q["close"], q["volume"]):
            if None not in (h,l,c,v) and h >= c >= l > 0 and v >= 0:
                d = datetime.fromtimestamp(ts, WIB).date().isoformat()
                history[d] = [d,h,l,c,v]
        now = datetime.now(WIB)
        if len(history)<30 or max(history)!=stamp.date().isoformat() or stamp>now+timedelta(minutes=5):
            return None, "Riwayat tidak lengkap atau waktu tidak cocok"
        partial = stamp.date()==now.date() and (now.strftime("%H:%M")<"16:30" or stamp.hour<16)
        return scan(symbol, list(history.values()), stamp.strftime("%Y-%m-%d %H:%M"), partial), None
    except requests.HTTPError as exc:
        return None, f"HTTP {exc.response.status_code}"
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError, OverflowError) as exc:
        return None, type(exc).__name__


@st.cache_data(ttl=30, max_entries=32, show_spinner=False)
def download(symbols):
    with ThreadPoolExecutor(max_workers=6) as pool:
        return list(pool.map(fetch, symbols)), datetime.now(WIB).strftime("%d/%m/%Y %H:%M:%S")


def striped(df, filename):
    from html import escape
    if df.empty:
        st.info("Tidak ada saham yang sesuai. Coba ubah filter sinyal atau posisi.")
        return
    html = """<!doctype html><html lang="id"><meta charset="utf-8"><style>
    body{margin:0}
    th button{border:0;background:none;font:600 14px system-ui;cursor:pointer;color:inherit;padding:10px 0;white-space:nowrap;width:100%;display:flex;align-items:center;justify-content:space-between;gap:6px}
    th button b{font-size:17px;color:#bed4e3}
    th button:hover b,th[aria-sort=ascending] b,th[aria-sort=descending] b{color:#7dffcb}
    th:not([aria-sort=none]){background:#125950!important}
    #csv{margin-top:10px;color:white;background:#096554;font:600 14px system-ui;cursor:pointer;border:0;border-radius:8px;padding:10px 16px}
    
    .idxscroll{width:100%;max-height:calc(100vh - 65px);overflow:auto;isolation:isolate;border:1px solid #bfced9;border-radius:10px}
    .idxscroll table{border-collapse:separate!important;border-spacing:0;width:max-content;min-width:100%;table-layout:fixed;font:14px system-ui;font-variant-numeric:tabular-nums;color:#163347}
    .idxscroll :is(td,th){box-sizing:border-box;height:52px;padding:0 14px!important;white-space:nowrap;text-align:right;border:0!important;border-bottom:1px solid #dce5eb!important;background:var(--stripe)}
    .idxscroll tbody tr{--stripe:#fff}
    .idxscroll tbody tr:nth-child(even){--stripe:#eaf2f8}
    .idxscroll tbody tr:hover{--stripe:#d2f3e9}
    .idxscroll thead tr{--stripe:#15384c;color:white}
    .idxscroll th{position:sticky;top:0;z-index:3;height:46px;color:white}
    .idxscroll{--one:94px;--two:148px}
    .idxscroll tr>:nth-child(-n+3){position:sticky;text-align:left;z-index:2}
    .idxscroll tr>:first-child{left:0;width:var(--one);min-width:var(--one);max-width:var(--one);font-weight:700}
    .idxscroll tr>:nth-child(2){left:var(--one);width:var(--two);min-width:var(--two);max-width:var(--two)}
    .idxscroll tr>:nth-child(3){left:calc(var(--one) + var(--two));box-shadow:3px 0 4px #102e411a;font-weight:600}
    .idxscroll thead tr>:nth-child(-n+3){z-index:5}
    .idxscroll a{color:#075c9a!important;text-decoration:none}
    .idxscroll a:hover{text-decoration:underline}
    @media(max-width:650px){.idxscroll{--one:68px;--two:52px}.idxscroll table,th button{font-size:12px}th button{gap:2px}.idxscroll :is(td,th){padding:0 6px!important}.idxscroll span{display:none}}
    </style><div class="idxscroll" tabindex="0"><table><thead><tr>"""
    for k in df:
        title = "TV<span> • Grafik</span>" if k=="Grafik" else escape(k)
        html += f'<th data-col="{escape(k)}"><button title="Urutkan {escape(k)}">{title}<b>↕</b></button></th>'
    body = []
    csv_rows = df.to_csv(index=False,header=False,sep=";",decimal=",",float_format="%.4f").splitlines()
    for row, csv_line in zip(df.to_dict("records"), csv_rows):
        cells = []
        for k, x in row.items():
            if pd.isna(x):
                val = "—"
            elif k == "Grafik":
                val = f'<a aria-label="TradingView {row["Kode"]}" href="{escape(x)}" target="_blank" rel="noopener noreferrer"><span>TradingView </span>↗</a>'
            elif k in ("RRR","RVOL","ATR 14"):
                val = f"{x:.2f}".replace(".",",")
            elif isinstance(x,(int,float)):
                val = f"{x:,.0f}".replace(",",".")
            else:
                val = escape(str(x))
            key = "" if pd.isna(x) else str(x)
            if k=="Grafik":
                key=row["Kode"]
            if k=="Buy Area":
                key=key.split("–")[0]
            cells.append(f'<td data-key="{escape(key)}">{val}</td>')
        body.append(f'<tr data-csv="{escape(csv_line)}">'+"".join(cells)+"</tr>")
    html += "</tr></thead><tbody>"+"".join(body)+"</tbody></table></div>"
    html += r"""
    <button id="csv">Unduh CSV</button>
    <script>
    const table=document.querySelector("table"), body=table.tBodies[0];
    const headers=Array.from(table.rows[0].cells);
    const collator=new Intl.Collator("id",{numeric:true});
    function sortTable(i,asc){
      headers.forEach((h,j)=>{
        h.setAttribute("aria-sort",i===j?(asc?"ascending":"descending"):"none");
        h.querySelector("b").textContent=i===j?(asc?"↑":"↓"):"↕";
      });
      const rows=Array.from(body.rows);
      rows.sort((a,b)=>{
        const x=a.cells[i].dataset.key,y=b.cells[i].dataset.key;
        if(!x||!y)return Number(!x)-Number(!y);
        const cmp=Number.isFinite(+x)&&Number.isFinite(+y)?Number(x)-Number(y):collator.compare(x,y);
        return (asc?1:-1)*cmp;
      });
      body.append(...rows);
      table.parentElement.scrollTop=0;
    }
    headers.forEach((h,i)=>{
      h.querySelector("button").onclick=()=>sortTable(i,h.getAttribute("aria-sort")!=="ascending");
    });
    sortTable(headers.findIndex(h=>h.dataset.col==="RVOL"),false);
    document.getElementById("csv").onclick=()=>{
      const lines=[headers.map(h=>h.dataset.col).join(";"),...Array.from(body.rows,r=>r.dataset.csv)];
      const link=document.createElement("a");
      link.href=URL.createObjectURL(new Blob(["\ufeff"+lines.join("\r\n")],{type:"text/csv;charset=utf-8"}));
      link.download="__FILE__";
      link.click();
      setTimeout(()=>URL.revokeObjectURL(link.href),2000);
    };
    </script>"""
    html=html.replace("__FILE__",filename)
    height=min(10,len(df))*52+132
    if hasattr(st,"iframe"):
        st.iframe(html,height=height)
    else:
        import streamlit.components.v1 as components
        components.html(html,height=height)


def main():
    st.set_page_config(page_title="Radar IDX Syariah • AGAIG", page_icon="📈", layout="wide")
    st.caption("BURSA EFEK INDONESIA   /   HARIAN   /   AGAIG v3.8.1")
    st.title("Radar saham syariah")
    with st.sidebar:
        st.header("Pemindaian")
        demo = st.toggle("Demo • 23 Des 2026", disabled=not DEMO.exists())
        st.markdown("[DES OJK • Periode II 2026](https://ojk.go.id/id/kanal/syariah/data-dan-statistik/daftar-efek-syariah/Pages/Daftar-Efek-Syariah-KEP31PM012026.aspx)")
        st.caption(f"{len(ALLOWED)} kode acuan • Daftar tetap per 1 Desember 2026. Perubahan insidental perlu diperiksa.")
        with st.form("watch"):
            text = st.text_area("Daftar khusus (opsional)", placeholder="Contoh: LSIP NCKL MAPI", help="Kosongkan untuk semua kode syariah. Pisahkan kode dengan spasi atau koma.")
            refresh = st.form_submit_button("Pindai / perbarui", type="primary")
        st.caption("Yahoo Finance • 1D • WIB. Cache 30 detik. Harga bisa tertunda. Jika dibatasi, coba daftar lebih pendek.")
    requested = tuple(dict.fromkeys(x.removesuffix(".JK") for x in re.split(r"[,\s]+", text.upper().strip()) if x))
    invalid = set(requested) - ALLOWED
    if invalid:
        st.warning("Dilewati karena di luar daftar syariah: " + ", ".join(sorted(invalid)))
    symbols = tuple(x for x in requested if x in ALLOWED) if requested else tuple(DEFAULT.split())
    if demo:
        with gzip.open(DEMO,"rt") as f:
            data = json.load(f)
        symbols = tuple(x for x in symbols if x in data)
    if not symbols:
        st.error("Tidak ada kode yang memenuhi syarat dalam mode ini.")
        st.stop()
    key = (symbols, demo)
    if refresh or st.session_state.get("key") != key:
        if demo:
            results = [(scan(s,data[s],"2026-12-23"),None) if s in data else (None,"Di luar demo") for s in symbols]
            when = "23 Des 2026"
        else:
            with st.spinner(f"Mengambil data {len(symbols)} saham…"):
                results = []
                progress = st.progress(0)
                for start in [0, *range(6,len(symbols),36)]:
                    chunk, when = download(symbols[start:start+(36 if start else 6)])
                    results.extend(chunk)
                    if all(err in {"HTTP 429","HTTP 403","ReadTimeout","ConnectTimeout","ConnectionError","SSLError"} for _,err in chunk):
                        results.extend([(None,"Belum dipindai akibat gangguan sumber")] * (len(symbols)-len(results)))
                        break
                    progress.progress(len(results)/len(symbols), text=f"{len(results)} / {len(symbols)} kode diperiksa")
                progress.empty()
        st.session_state.update(key=key, results=results, when=when)
    if demo:
        st.warning("DEMO • Data historis tetap, 23 Desember 2026.")
    else:
        st.info(f"Yahoo Finance · Diambil {st.session_state.when} WIB · Periksa waktu harga per saham. Klik Pindai untuk memperbarui.")
    results = st.session_state.results
    errors = [f"{s} ({err})" for s,(_,err) in zip(symbols,results) if err]
    rows = [r for r,_ in results if r]
    if errors:
        with st.expander(f"{len(errors)} saham gagal dimuat"):
            st.write(", ".join(errors))
    if not rows:
        st.error("Tidak ada data. Cek koneksi atau batas akses penyedia. Mode demo tersedia jika berkas demo disertakan.")
        st.stop()
    latest = max(r["Tanggal"] for r in rows)
    cols = "Kode|Grafik|Sinyal|Harga|Buy Area|Entry|Stop Loss|TP1|TP2|TP3|RRR|RVOL|Posisi|Resistance|ATR 14|Pivot|Volume|Harga WIB".split("|")
    df = pd.DataFrame([r for r in rows if r["Tanggal"]==latest and r["Volume"]>0]).reindex(columns=cols)
    if df.empty:
        st.warning("Tidak ada saham bervolume positif pada tanggal terbaru.")
        st.stop()
    for col, (label,value) in zip(st.columns(4), [
        ("Saham aktif",len(df)),("Buy Confirmed",sum(df.Sinyal=="Buy Confirmed")),
        ("Buy Potential",sum(df.Sinyal=="Buy Potential")),("Dalam Buy Area",sum(df.Posisi=="Dalam Area"))]):
        col.metric(label,int(value),border=True)
    a,b,c,d = st.columns([2,2,1,1])
    signal = a.selectbox("Sinyal",["Semua","Buy Confirmed","Buy Potential","Buy sementara","Tanpa sinyal"], index=2)
    zone = b.selectbox("Posisi",["Semua","Dalam Area","Di atas","Di bawah","Lewat SL"], index=1)
    if signal!="Semua":
        df=df[df.Sinyal==signal]
    if zone!="Semua":
        df=df[df.Posisi==zone]
    if c.checkbox("RRR ≥ 2"):
        df=df[pd.to_numeric(df.RRR,errors="coerce")>=2]
    if d.checkbox("RVOL ≥ 1,5"):
        df=df[pd.to_numeric(df.RVOL,errors="coerce")>=1.5]
    left,right,reset = st.columns([2,2,1],vertical_alignment="bottom")
    if reset.button("Reset harga"):
        st.session_state["lower"]=None
        st.session_state["upper"]=None
    lower = left.number_input("Harga minimum (Rp)",min_value=0,value=None,step=1,placeholder="Tanpa batas bawah",key="lower")
    upper = right.number_input("Harga maksimum (Rp)",min_value=0,value=None,step=1,placeholder="Tanpa batas atas",key="upper")
    if lower is not None and upper is not None and lower>upper:
        st.warning("Harga minimum tidak boleh lebih besar dari harga maksimum.")
        st.stop()
    if lower is not None:
        df=df[df.Harga>=lower]
    if upper is not None:
        df=df[df.Harga<=upper]
    st.caption(f"Tanggal terbaru {latest} · {len(df)} baris setelah filter · Data lama dan volume nol disisihkan.")
    striped(df, ("DEMO_" if demo else "")+f"Radar_IDX_{latest}.csv")
    with st.expander("Cara membaca hasil"):
        st.markdown("""
**Buy Potential** mengikuti low yang dapat bergeser. **Buy Confirmed** hanya pada bar pembalikan jika tidak ada low baru dan high mencapai low pivot + 1,5 × ATR Wilder 14. Pembalikan hari ini diberi label sementara hingga 16.30 WIB atau bila waktu harga masih sebelum 16.00. Ini perkiraan, periksa penutupan bursa.

**Buy Area** dari pivot low sampai pivot + 0,5 ATR. Entry di tengah area. SL di pivot − 0,5 ATR. TP1–TP3 di 2, 3 dan 4 kali risiko dari entry. Harga mengikuti fraksi reguler. Kosong berarti level tidak tersedia.

**RRR bruto** = (resistance − entry) / (entry − SL). Resistance dari puncak lokal terdekat di atas entry dalam 60 sesi sebelumnya dengan dua bar di tiap sisi. RVOL membandingkan volume saat ini dengan rata-rata 20 sesi sebelumnya. Volume intraday masih parsial.

Adaptasi skrip NPR. Riwayat satu tahun dan sumber harga dapat menghasilkan perbedaan dengan TradingView. Simulasi sebelum biaya dan slippage. Gunakan untuk riset pribadi.
""")


if __name__ == "__main__":
    main()

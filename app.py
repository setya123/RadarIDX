DEFAULT = 'AADI AALI ACES ADHI ADRO AKRA AMMN AMRT ANTM ARCI ARTO ASII AUTO BBCA BBKP BBNI BBRI BBTN BBYB BDMN BFIN BIPI BMRI BNGA BREN BRIS BRMS BRPT BSDE BTPS BUKA BULL BUMI BYAN CBDK CDIA CMRY COIN CPIN CTRA CUAN DATA DEWA DGNS DOID DSNG DSSA ELSA EMAS EMTK ENRG ERAA EXCL FILM GEMS GGRM GOTO HEAL HMSP HRTA HRUM ICBP INCO INDF INDY INKP INTP ISAT ITMG JARR JPFA JSMR KEEN KIJA KLBF LSIP MAPA MAPI MBMA MDKA MEDC MIDI MIKA MNCN MTEL MYOR NCKL NISP PANI PGAS PNBN PRDA PSAB PTBA PTPP PWON RAJA RATU SAME SCMA SIDO SILO SMGR SMRA SRAJ SSIA SSMS TAPG TBIG TINS TKIM TLKM TOWR TPIA ULTJ UNTR UNVR WIFI WIKA'
# Radar IDX • adaptasi Confirmed + Potential dari AGAIG v3.8.1 oleh NPR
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
                          "Dalam area" if close <= hi else "Di atas",
                "Resistance": res, "RRR": (res-entry)/risk if res and res > entry else None})
    for n in (1, 2, 3):
        row[f"TP{n}"] = tick(entry + (n+1)*risk, True)
    return row


def fetch(symbol):
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}.JK"
        r = requests.get(url, params={"interval":"1d", "range":"1y"},
                         headers={"User-Agent":"Mozilla/5.0"}, timeout=(4, 10))
        r.raise_for_status()
        x = r.json()["chart"]["result"][0]
        m = x["meta"]
        if m["symbol"] != symbol+".JK" or m["currency"] != "IDR":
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


def main():
    st.set_page_config(page_title="Radar IDX • AGAIG", page_icon="📈", layout="wide")
    st.caption("BURSA EFEK INDONESIA   /   HARIAN   /   AGAIG v3.8.1")
    st.title("Radar pembalikan harga")
    with st.sidebar:
        st.header("Pemindaian")
        demo = st.toggle("Demo • 23 Des 2026", disabled=not DEMO.exists())
        with st.form("watch"):
            text = st.text_area("Daftar saham", DEFAULT, height=230, help="Pisahkan dengan koma atau spasi.")
            refresh = st.form_submit_button("Pindai / perbarui", type="primary")
        st.caption("Yahoo Finance • 1D • WIB. Permintaan saat dibuka, cache 30 detik. Harga bisa tertunda.")
        st.caption("Jika akses dibatasi, coba daftar lebih pendek atau gunakan demo.")
    symbols = tuple(dict.fromkeys(s.removesuffix(".JK") for s in re.split(r"[,\s]+", text.upper().strip())))
    if len(symbols)>150 or not all(re.fullmatch("[A-Z]{4}", s) for s in symbols):
        st.error("Masukkan 1–150 kode saham, masing-masing empat huruf.")
        st.stop()
    key = (symbols, demo)
    if refresh or st.session_state.get("key") != key:
        if demo:
            with gzip.open(DEMO,"rt") as f:
                data = json.load(f)
            results = [(scan(s,data[s],"2026-12-23"),None) if s in data else (None,"Di luar demo") for s in symbols]
            when = "23 Des 2026"
        else:
            with st.spinner(f"Mengambil data {len(symbols)} saham…"):
                results, when = download(symbols)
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
    cols = "Kode|Sinyal|Harga|Buy Area|Entry|Stop Loss|TP1|TP2|TP3|RRR|RVOL|Posisi|Resistance|ATR 14|Pivot|Volume|Harga WIB|Grafik".split("|")
    df = pd.DataFrame([r for r in rows if r["Tanggal"]==latest and r["Volume"]>0]).reindex(columns=cols)
    if df.empty:
        st.warning("Tidak ada saham bervolume positif pada tanggal terbaru.")
        st.stop()
    for col, (label,value) in zip(st.columns(4), [
        ("Saham aktif",len(df)),("Buy Confirmed",sum(df.Sinyal=="Buy Confirmed")),
        ("Buy Potential",sum(df.Sinyal=="Buy Potential")),("Dalam Buy Area",sum(df.Posisi=="Dalam area"))]):
        col.metric(label,int(value),border=True)
    a,b,c,d = st.columns([2,2,1,1])
    signal = a.selectbox("Sinyal",["Semua","Buy Confirmed","Buy Potential","Buy sementara","Tanpa sinyal"])
    zone = b.selectbox("Posisi",["Semua","Dalam area","Di atas","Di bawah","Lewat SL"])
    if signal!="Semua":
        df=df[df.Sinyal==signal]
    if zone!="Semua":
        df=df[df.Posisi==zone]
    if c.checkbox("RRR ≥ 2"):
        df=df[pd.to_numeric(df.RRR,errors="coerce")>=2]
    if d.checkbox("RVOL ≥ 1,5"):
        df=df[pd.to_numeric(df.RVOL,errors="coerce")>=1.5]
    df=df.sort_values("RVOL",ascending=False)
    st.caption(f"Tanggal data terbaru {latest} · {len(df)} baris setelah filter · Data lama dan volume nol disisihkan.")
    config={"Grafik":st.column_config.LinkColumn(display_text="TradingView ↗")}
    for k in ["RRR","RVOL","ATR 14"]:
        config[k]=st.column_config.NumberColumn(format="%.2f")
    st.dataframe(df,hide_index=True,column_config=config,width="stretch")
    st.download_button("Unduh CSV",df.to_csv(index=False,sep=";",decimal=",",float_format="%.4f").encode("utf-8-sig"),
                       ("DEMO_" if demo else "")+f"Radar_IDX_{latest}.csv","text/csv")
    with st.expander("Cara membaca hasil"):
        st.markdown("""
**Buy Potential** mengikuti low yang dapat bergeser. **Buy Confirmed** hanya pada bar pembalikan jika tidak ada low baru dan high mencapai low pivot + 1,5 × ATR Wilder 14. Pembalikan hari ini diberi label sementara hingga 16.30 WIB atau bila waktu harga masih sebelum 16.00. Ini perkiraan, periksa penutupan bursa.

**Buy Area** dari pivot low sampai pivot + 0,5 ATR. Entry di tengah area. SL di pivot − 0,5 ATR. TP1–TP3 di 2, 3 dan 4 kali risiko dari entry. Harga mengikuti fraksi reguler. Kosong berarti level tidak tersedia.

**RRR bruto** = (resistance − entry) / (entry − SL). Resistance dari puncak lokal terdekat di atas entry dalam 60 sesi sebelumnya dengan dua bar di tiap sisi. RVOL membandingkan volume saat ini dengan rata-rata 20 sesi sebelumnya. Volume intraday masih parsial.

Adaptasi skrip NPR. Riwayat satu tahun dan sumber harga dapat menghasilkan perbedaan dengan TradingView. Simulasi sebelum biaya dan slippage. Gunakan untuk riset pribadi.
""")


if __name__ == "__main__":
    main()

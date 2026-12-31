import math

import requests
import streamlit as st

st.set_page_config(page_title="Solar sizing", page_icon="☀️", layout="wide", initial_sidebar_state="collapsed")

APPAREILS = [
    ["Lamps", 8, 9, 5.5, 0, True], ["Fans", 3, 55, 12, 0, True],
    ["Television", 1, 75, 5, 0, True], ["Decoder", 1, 20, 5, 0, True],
    ["Chargers", 4, 12, 2, 0, True], ["Computer", 1, 73, 4, 0, True],
    ["Router", 1, 6, 24, 0, True], ["Refrigerator", 1, 100, 24, 168, True],
    ["Freezer", 1, 150, 24, 303, True], ["Air conditioner", 1, 977, 6, 0, True],
    ["Pump", 1, 370, 1, 0, False], ["Iron", 1, 1200, 0.25, 0, False],
]
MOIS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DEFAULT = {"lat": 12.65, "lon": -8.0, "autonomy": 1.0,
           "devices": APPAREILS, "prices": [65000, 17.5, 1050000, 330400, 3000, 0, 391000, 100000]}


@st.cache_data(ttl=86400, show_spinner=False)
def ensoleillement(lat, lon):
    r = requests.get(
        "https://power.larc.nasa.gov/api/temporal/climatology/point",
        params={"parameters": "ALLSKY_SFC_SW_DWN", "community": "RE",
                "latitude": lat, "longitude": lon, "format": "JSON"},
        timeout=30,
    )
    r.raise_for_status()
    valeurs = r.json()["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]
    codes = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
             "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    return {f"{i:02d} {m}": valeurs[m] for i, m in enumerate(codes, 1)}



st.html("""
<style>
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:#f3f4f0}
[data-testid="stMainBlockContainer"]{max-width:1600px;padding:1.4rem 1.2rem 1rem}
[data-testid="stHeader"]{display:none}
[data-testid="stHeader"] button,[data-testid="stHeader"] button span{color:#26332e!important}
@media(max-width:600px){[data-testid="stMainBlockContainer"]{padding:1rem .5rem 0}}
</style>
""")

CSS = r"""
:host{color-scheme:light}
*{box-sizing:border-box}
.shell{--ink:#22302d;--muted:#68756e;--line:#e0e5dd;--green:#254c3e;--lime:#d7e8aa;--gold:#e8bb64;--paper:#fff;display:grid;grid-template-columns:208px minmax(0,1fr);gap:18px;color:var(--ink);font:14px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;min-height:86vh}
button,input,select{font:inherit;color:inherit}
button{cursor:pointer;transition:background .18s,color .18s,transform .18s,border-color .18s;touch-action:manipulation}
button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #93b38b;outline-offset:2px}
button:active{transform:scale(.97)}
button[disabled]{cursor:not-allowed;opacity:.5}
.rail{background:#20372f;color:#f2f6ec;border-radius:22px;padding:20px 13px;position:sticky;top:16px;height:calc(100vh - 42px);display:flex;flex-direction:column;gap:25px}
.brand{display:flex;align-items:center;gap:12px;padding:2px 9px;font-weight:750;font-size:17px;letter-spacing:-.5px}
.brand-mark{background:#d7e8aa;color:#20372f;width:40px;height:40px;border-radius:13px;display:grid;place-items:center;font-size:25px}
.brand small{display:block;font-size:10px;font-weight:500;color:#b4c5b9;letter-spacing:1px;text-transform:uppercase}
.nav{display:flex;flex-direction:column;gap:7px}
.nav button{display:flex;align-items:center;gap:11px;border:0;background:transparent;color:#c9d7ce;padding:12px;border-radius:10px;text-align:left;font-weight:600;white-space:nowrap}
.nav button:hover{background:#354c41;color:white}
.nav button.selected{background:#d7e8aa;color:#20372f}
.nav i{font-style:normal;font-size:18px;display:grid;place-items:center;width:24px}
.rail-foot{margin-top:auto;padding:12px 9px;border-top:1px solid #456055;color:#c0cfc5;font-size:12px}
.rail-foot strong{display:block;color:#fff;font-size:15px;margin-bottom:3px}
.main{min-width:0;padding:4px 1px 55px}
.header{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-bottom:20px}
.header h1{font-size:clamp(25px,3vw,36px);letter-spacing:-1.4px;line-height:1.14;margin:0 0 4px;font-weight:760}
.header p{margin:0;color:var(--muted);font-size:13px}
.actions{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.btn{padding:10px 15px;border:1px solid var(--line);background:white;border-radius:10px;font-weight:650;white-space:nowrap;display:inline-flex;align-items:center;gap:7px;justify-content:center}
.btn:hover{background:#e8eee2;border-color:#bfcdbc}
.btn.primary{background:#254c3e;color:white;border-color:#254c3e}
.btn.primary:hover{background:#33644f}
.btn.danger{color:#a4372e;background:#fff4f0;border-color:#f0c8c0}
.context{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px;align-items:center}
.chip{display:flex;gap:7px;align-items:center;border:1px solid #dbe3d7;border-radius:9px;padding:7px 11px;background:#fff;font-size:12px;color:var(--muted)}
.chip strong{color:var(--ink)}
.dot{width:8px;height:8px;border-radius:50%;background:#6b9b68;display:inline-block}
.dot.warn{background:#d89931}
.view{display:none}
.view.active{display:block;animation:appear .36s cubic-bezier(.2,.8,.2,1) both}
@keyframes appear{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:translateY(0)}}
.metrics{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:14px}
.metric{display:flex;flex-direction:column;text-align:left;border:1px solid var(--line);background:white;padding:17px;border-radius:17px;min-width:0;min-height:157px;position:relative;overflow:hidden}
.metric:hover{transform:translateY(-4px);border-color:#a0b59e;box-shadow:0 12px 22px #22302d12}
.metric.dark{background:#254c3e;color:white;border-color:#254c3e}
.metric.dark .metric-label,.metric.dark .metric-sub{color:#ccdcd1}
.metric-label{font-size:12px;font-weight:650;color:var(--muted);display:flex;align-items:center;justify-content:space-between;gap:4px}
.metric-arrow{font-size:17px;opacity:.7}
.metric-value{font-size:clamp(20px,2.35vw,32px);letter-spacing:-1.2px;font-weight:760;margin:15px 0 3px;line-height:1.05;overflow-wrap:anywhere;font-variant-numeric:tabular-nums}
.metric-sub{font-size:12px;color:var(--muted);min-height:19px}
.mini{height:18px;display:flex;gap:3px;align-items:end;margin-top:auto;padding-top:5px}
.mini span{background:#b1c7ab;border-radius:3px;height:100%;flex:1;transform-origin:bottom;animation:grow-in .6s ease-out both}
.metric.dark .mini span{background:#d7e8aa}
@keyframes grow-in{from{transform:scaleY(.04);opacity:.3}to{transform:scaleY(1);opacity:1}}
.grid{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;margin-bottom:14px}
.card{background:white;border:1px solid var(--line);border-radius:18px;min-width:0;padding:20px}
.card h2{font-size:17px;line-height:1.2;letter-spacing:-.35px;margin:0;font-weight:740}
.card .sub{color:var(--muted);font-size:12px;margin:4px 0 0}
.card-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:17px;flex-wrap:wrap}
.capacity{background:#263f34;color:white;border-color:#263f34;display:grid;grid-template-columns:minmax(135px,1fr) minmax(0,1fr);align-items:center;gap:16px}
.capacity h2{font-size:19px}
.capacity .sub{color:#c4d2c7}
.gauge{position:relative;width:100%;max-width:260px;margin:auto}
.gauge svg{display:block;width:100%;overflow:visible}
.gauge .arc{transition:stroke-dashoffset .9s cubic-bezier(.2,.8,.2,1),stroke .3s}
.gauge-center{position:absolute;left:0;right:0;bottom:12%;text-align:center}
.gauge-center strong{display:block;font-size:clamp(24px,4vw,39px);line-height:1.05;letter-spacing:-1px;font-variant-numeric:tabular-nums}
.gauge-center small{color:#c5d4c8;font-size:11px}
.status{display:inline-block;border-radius:7px;background:#d7e8aa;color:#223b2f;padding:5px 9px;font-size:12px;font-weight:750;margin:9px 0}
.status.bad{background:#f6d1bb;color:#852f21}
.capacity .btn{margin-top:12px;background:#3a5547;border-color:#557463;color:white;font-size:12px}
.budget-mini .total{font-size:clamp(24px,3vw,34px);font-weight:760;letter-spacing:-1px;margin:12px 0 5px;line-height:1.2}
.stack{display:flex;height:16px;gap:3px;border-radius:7px;overflow:hidden;margin:18px 0}
.stack button{border:0;border-radius:4px;min-width:0;transition:flex-grow .65s cubic-bezier(.2,.8,.2,1),opacity .2s}
.stack button:hover{opacity:.65}
.legend-lines{display:grid;gap:7px}
.legend-row{display:flex;align-items:center;gap:7px;font-size:12px}
.legend-row .swatch{width:10px;height:10px;border-radius:3px;flex:none}
.legend-row strong{margin-left:auto;font-variant-numeric:tabular-nums;white-space:nowrap}
.budget-mini .btn{margin-top:15px;width:100%}
.chart-card{margin-bottom:14px}
.chart-toolbar{display:flex;gap:3px;background:#eef1eb;border-radius:9px;padding:3px}
.chart-toolbar button{border:0;background:transparent;border-radius:7px;padding:6px 10px;font-size:12px;color:#5f6e65;font-weight:650}
.chart-toolbar button.active{background:white;color:#254c3e;box-shadow:0 1px 5px #1a392115}
.bars{display:flex;flex-direction:column;gap:8px}
.bar-row{display:grid;grid-template-columns:minmax(85px,145px) minmax(0,1fr) 66px;align-items:center;gap:12px;background:transparent;border:0;text-align:left;padding:4px 0;position:relative;width:100%;font-size:12px}
.bar-row:hover .bar-track{background:#e0e8dc}
.bar-row:hover .bar-fill{filter:brightness(1.12)}
.bar-row .label{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bar-track{height:23px;background:#eff2ed;border-radius:7px;overflow:hidden;position:relative}
.bar-fill{height:100%;border-radius:7px;background:#609276;min-width:0;transition:width .65s cubic-bezier(.2,.8,.2,1);transform-origin:left;animation:bar-in .55s ease-out both}
.bar-row:first-child .bar-fill{background:#254c3e}
@keyframes bar-in{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.bar-row .val{font-weight:700;text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.months{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));align-items:end;gap:7px;height:180px;padding:8px 0 0}
.month{background:transparent;border:0;display:flex;flex-direction:column;justify-content:end;align-items:center;gap:8px;height:100%;padding:0;position:relative}
.month .mbar{background:#b4cbb2;width:78%;max-width:32px;min-height:3px;border-radius:8px 8px 3px 3px;transition:height .7s,background .2s;animation:grow-in .7s ease-out both}
.month.low .mbar{background:#e1b45b}.month:hover .mbar,.month:focus-visible .mbar{background:#254c3e}
.month b{font-size:10px;color:var(--muted);font-weight:500}
.notice{padding:14px;background:#faf2dd;border-radius:10px;color:#785820;font-size:12px;margin-top:8px}
.empty{background:repeating-linear-gradient(-45deg,#f2f4ef,#f2f4ef 8px,#f8f9f6 8px,#f8f9f6 16px);border:1px solid #e6eadf;border-radius:12px;min-height:116px;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--muted);padding:14px;font-size:12px}
.list-toolbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:14px}
.search{padding:10px 12px;border:1px solid var(--line);background:#fafbf9;border-radius:9px;min-width:0;flex:1}
.tablewrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;text-align:left;font-size:13px;min-width:690px}
th{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);font-weight:700;padding:11px 9px;border-bottom:1px solid var(--line)}
td{padding:12px 9px;border-bottom:1px solid #edf0ea;white-space:nowrap}
tr:hover td{background:#f8faf6}
td:first-child{font-weight:650}
td .namebtn{border:0;background:transparent;padding:0;text-align:left;font-weight:680}
td .namebtn:hover{text-decoration:underline}
.switch{width:39px;height:23px;border-radius:20px;border:0;background:#cdd4cb;padding:3px;display:flex;align-items:center}
.switch:before{content:"";width:17px;height:17px;display:block;background:white;border-radius:50%;box-shadow:0 1px 3px #0002;transition:transform .25s}
.switch[aria-checked=true]{background:#4d835f}
.switch[aria-checked=true]:before{transform:translateX(16px)}
.iconbtn{background:#f2f5ef;border:1px solid #e1e6df;border-radius:8px;padding:5px 9px;margin-left:3px;font-size:12px}
.iconbtn:hover{background:#e3eadf}
.device-summary{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:14px}
.device-summary strong{font-size:18px;display:block}
.device-summary small{color:var(--muted)}
.price-grid{display:grid;grid-template-columns:1fr 1fr;gap:13px}
.field{display:flex;flex-direction:column;gap:5px;font-size:12px;color:var(--muted);font-weight:650}
.field input{width:100%;min-width:0;padding:11px;background:#f7f9f5;border:1px solid #dce4d8;border-radius:9px;color:var(--ink);font-size:15px;font-weight:550}
.field input:focus{background:white}
.donut-layout{display:grid;grid-template-columns:minmax(130px,1fr) minmax(0,1fr);align-items:center;gap:16px}
.donut{position:relative;width:100%;max-width:245px;margin:auto}
.donut svg{width:100%;display:block;transform:rotate(-90deg)}
.donut circle.segment{transition:stroke-dasharray .65s,stroke-dashoffset .65s,opacity .2s,stroke-width .2s;cursor:pointer}
.donut circle.segment:hover,.donut circle.segment:focus{stroke-width:24;outline:none}
.donut-center{position:absolute;inset:32%;display:grid;place-content:center;text-align:center;pointer-events:none}
.donut-center strong{font-size:22px;letter-spacing:-.6px;line-height:1}
.donut-center small{font-size:10px;color:var(--muted);line-height:1.15;margin-top:4px}
.donut-legend button{background:transparent;border:0;border-radius:6px;text-align:left;width:100%;padding:6px 4px}
.donut-legend button:hover,.donut-legend button.active{background:#f1f5ed}
.cost-line{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid #edf0ea;font-size:13px}
.cost-line strong{white-space:nowrap}
.bottomnav{display:none}
.overlay{position:fixed;inset:0;background:#1c2b2360;z-index:10000;display:flex;justify-content:flex-end;opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s}
.overlay.open{visibility:visible;opacity:1}
.drawer{width:min(420px,100%);height:100%;overflow:auto;background:#fff;padding:25px;box-shadow:-12px 0 36px #142c2230;transform:translateX(100%);transition:transform .32s cubic-bezier(.2,.8,.2,1);color:var(--ink)}
.overlay.open .drawer{transform:translateX(0)}
.drawer-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.drawer-head h2{font-size:23px;letter-spacing:-.7px;margin:0}
.drawer .field{margin-bottom:13px}
.drawer .btn{width:100%;margin-top:10px}
.stepper{display:grid;grid-template-columns:40px 1fr 40px;gap:5px;align-items:center}
.stepper button{border:1px solid #dce4d8;background:#eef3ea;border-radius:8px;min-height:41px;font-size:20px}
.stepper input{text-align:center}
.tooltip{position:fixed;pointer-events:none;background:#20372f;color:white;padding:9px 12px;box-shadow:0 5px 16px #192e2240;border-radius:9px;z-index:10002;font-size:12px;white-space:nowrap;opacity:0;transform:translateY(4px);transition:opacity .1s,transform .1s}
.tooltip.show{opacity:1;transform:translateY(0)}
.footnote{font-size:12px;color:var(--muted);margin-top:

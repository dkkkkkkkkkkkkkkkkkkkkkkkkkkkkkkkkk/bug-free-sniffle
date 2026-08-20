#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from flask import Flask, request, render_template_string, jsonify
import requests
import re
import json
import html

app = Flask(__name__)

# ==================== HTML ARAYÜZ (DOX TEAM TASARIM) ====================
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚡ Dox Team Panel</title>
    <style>
        *{margin:0;padding:0;box-sizing:border-box}
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&display=swap');
        
        body{background:#080c18;color:#dce4ec;font-family:'Inter',sans-serif;min-height:100vh}
        .bg-glow{position:fixed;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(ellipse at 30% 50%,rgba(0,245,212,0.03),transparent 60%),radial-gradient(ellipse at 70% 50%,rgba(0,136,255,0.03),transparent 60%);z-index:0;pointer-events:none}
        .w{max-width:1100px;margin:0 auto;padding:20px;position:relative;z-index:1}
        
        /* HEADER */
        .hdr{text-align:center;padding:30px 0 20px;position:relative}
        .hdr .logo{font-family:'Orbitron',monospace;font-size:2.8rem;font-weight:900;background:linear-gradient(135deg,#00f5d4,#0088ff,#00f5d4);background-size:200% 200%;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:gradient 3s ease infinite;letter-spacing:2px;text-shadow:0 0 40px rgba(0,245,212,0.15)}
        @keyframes gradient{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
        .hdr .sub{color:#4a6a7a;font-size:0.75rem;margin-top:4px;letter-spacing:4px;text-transform:uppercase}
        .hdr .sub b{color:#00f5d4}
        .hdr .badge{display:inline-block;background:rgba(0,245,212,0.08);border:1px solid rgba(0,245,212,0.12);border-radius:20px;padding:3px 16px;font-size:0.6rem;color:#00f5d4;margin-top:8px;letter-spacing:1px}
        
        /* STATS */
        .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(100px,1fr));gap:8px;margin-bottom:16px}
        .stat{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.04);border-radius:8px;padding:8px 12px;text-align:center}
        .stat .num{font-family:'Orbitron',monospace;font-size:1.1rem;color:#00f5d4;font-weight:700}
        .stat .label{font-size:0.5rem;color:#4a6a7a;text-transform:uppercase;letter-spacing:1px;margin-top:2px}
        
        /* GRID */
        .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-bottom:16px}
        .card{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.05);border-radius:12px;padding:14px 16px;transition:all 0.3s ease;position:relative;overflow:hidden}
        .card:hover{transform:translateY(-2px);border-color:rgba(0,245,212,0.15);box-shadow:0 8px 30px rgba(0,0,0,0.3)}
        .card::before{content:'';position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,#00f5d4,transparent);opacity:0;transition:opacity 0.3s}
        .card:hover::before{opacity:1}
        .card.vip{border-color:rgba(255,215,0,0.08)}
        .card.vip::before{background:linear-gradient(90deg,transparent,#ffd700,transparent)}
        .card h3{font-size:0.7rem;color:#00f5d4;margin-bottom:8px;display:flex;align-items:center;gap:6px;font-weight:600;letter-spacing:0.3px}
        .card.vip h3{color:#ffd700}
        .card h3 .icon{font-size:0.9rem}
        .card label{display:block;font-size:0.5rem;color:#4a6a7a;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:2px}
        .card input{width:100%;padding:6px 8px;background:rgba(0,0,0,0.3);border:1px solid rgba(255,255,255,0.06);border-radius:5px;color:#dce4ec;font-size:0.75rem;margin-bottom:4px;transition:border-color 0.3s}
        .card input:focus{outline:none;border-color:#00f5d4}
        .card input::placeholder{color:#2a4a5a;font-size:0.65rem}
        .card .btn{width:100%;padding:5px 10px;background:linear-gradient(135deg,#00f5d4,#0088ff);color:#080c18;border:none;border-radius:5px;font-size:0.7rem;font-weight:700;cursor:pointer;transition:all 0.3s;letter-spacing:0.5px}
        .card .btn:hover{transform:scale(1.02);box-shadow:0 4px 20px rgba(0,245,212,0.15)}
        .card.vip .btn{background:linear-gradient(135deg,#ffd700,#e6a800);color:#080c18}
        .card .small-input{display:grid;grid-template-columns:1fr 1fr;gap:4px}
        .card .small-input input{margin-bottom:0}
        
        /* SONUÇ */
        .snc{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.05);border-radius:12px;padding:16px;margin-top:6px}
        .snc .ust{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
        .snc h2{font-size:0.65rem;color:#4a6a7a;text-transform:uppercase;letter-spacing:1px}
        .snc .clr{background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.06);color:#4a6a7a;padding:2px 12px;border-radius:4px;font-size:0.55rem;cursor:pointer;transition:all 0.3s}
        .snc .clr:hover{color:#dce4ec;border-color:rgba(255,255,255,0.12)}
        #c{background:rgba(0,0,0,0.25);border-radius:8px;padding:12px;min-height:60px;font-family:'JetBrains Mono',monospace;font-size:0.7rem;line-height:1.7;white-space:pre-wrap;max-height:450px;overflow-y:auto;color:#bcccdc;border:1px solid rgba(255,255,255,0.03)}
        #c .h{color:#ff6b6b}
        #c .b{color:#51cf66}
        #c .v{color:#ffd700}
        #c .i{color:#00f5d4}
        #y{display:none;text-align:center;padding:6px;color:#00f5d4;font-size:0.7rem}
        #y.active{display:block}
        .sp{display:inline-block;width:12px;height:12px;border:2px solid rgba(0,245,212,0.12);border-top-color:#00f5d4;border-radius:50%;animation:spin .6s linear infinite;vertical-align:middle;margin-right:6px}
        @keyframes spin{to{transform:rotate(360deg)}}
        
        /* FOOTER */
        .stts{text-align:center;margin-top:14px;color:#1a2a3a;font-size:0.5rem;letter-spacing:2px;border-top:1px solid rgba(255,255,255,0.02);padding-top:12px}
        .stts b{color:#00f5d4}
        
        /* SCROLL */
        ::-webkit-scrollbar{width:4px;height:4px}
        ::-webkit-scrollbar-track{background:transparent}
        ::-webkit-scrollbar-thumb{background:rgba(0,245,212,0.2);border-radius:4px}
        ::-webkit-scrollbar-thumb:hover{background:rgba(0,245,212,0.3)}
        
        /* RESPONSIVE */
        @media(max-width:768px){.hdr .logo{font-size:2rem}.grid{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}}
        @media(max-width:480px){.grid{grid-template-columns:1fr 1fr}.w{padding:10px}.card{padding:10px 12px}.card .small-input{grid-template-columns:1fr}}
    </style>
</head>
<body>
<div class="bg-glow"></div>
<div class="w">
    <!-- HEADER -->
    <div class="hdr">
        <div class="logo">⍟ DOX TEAM</div>
        <div class="sub"><b>⚡</b> advanced intelligence panel <b>⚡</b></div>
        <div class="badge">● LIVE · v3.0</div>
    </div>
    
    <!-- STATS -->
    <div class="stats">
        <div class="stat"><div class="num">10</div><div class="label">Sorgu Tipi</div></div>
        <div class="stat"><div class="num">∞</div><div class="label">Anlık Sorgu</div></div>
        <div class="stat"><div class="num">🔒</div><div class="label">Güvenli Bağlantı</div></div>
    </div>
    
    <!-- SORGU KARTLARI -->
    <div class="grid" id="sorguGrid">
        <!-- Ad Soyad -->
        <div class="card">
            <h3><span class="icon">👤</span> Ad Soyad</h3>
            <label>Ad</label>
            <input id="ad" value="DEMIR">
            <label>Soyad</label>
            <input id="soyad" value="YILMAZ">
            <div class="small-input">
                <div><label>İl</label><input id="ad_il" placeholder="İstanbul"></div>
                <div><label>İlçe</label><input id="ad_ilce" placeholder="Kadıköy"></div>
            </div>
            <button class="btn" onclick="s('adsoyad')">Sorgula</button>
        </div>
        
        <!-- TC Kimlik -->
        <div class="card">
            <h3><span class="icon">🆔</span> TC Kimlik</h3>
            <label>TC No</label>
            <input id="tc" placeholder="12345678901" maxlength="11">
            <div style="height:32px"></div>
            <button class="btn" onclick="s('tc')">Sorgula</button>
        </div>
        
        <!-- GSM -->
        <div class="card">
            <h3><span class="icon">📱</span> GSM ↔ TC</h3>
            <label>GSM</label>
            <input id="gsm" placeholder="5051234567">
            <label>TC (ops)</label>
            <input id="gsm2" placeholder="12345678901">
            <button class="btn" onclick="s('gsm')">Sorgula</button>
        </div>
        
        <!-- VIP Kartlar -->
        <div class="card vip">
            <h3><span class="icon">👑</span> Aile</h3>
            <label>TC No</label>
            <input id="aile_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('aile')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Adres</h3>
            <label>TC No</label>
            <input id="adres_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('adres')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Sülale</h3>
            <label>TC No</label>
            <input id="sulale_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('sulale')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Vesika</h3>
            <label>TC No</label>
            <input id="vesika_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('vesika')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Hane</h3>
            <label>TC No</label>
            <input id="hane_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('hane')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Sokak</h3>
            <label>TC No</label>
            <input id="sokak_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('sokak')">Sorgula</button>
        </div>
        
        <div class="card vip">
            <h3><span class="icon">👑</span> Tapu</h3>
            <label>TC No</label>
            <input id="tapu_tc" placeholder="12345678901">
            <div style="height:24px"></div>
            <button class="btn" onclick="s('tapu')">Sorgula</button>
        </div>
    </div>
    
    <!-- SONUÇ -->
    <div class="snc">
        <div class="ust">
            <h2>📋 Sonuç</h2>
            <button class="clr" onclick="c.innerHTML='Sorgu bekleniyor...'">Temizle</button>
        </div>
        <div id="y"><span class="sp"></span>Sorgulanıyor...</div>
        <div id="c">Sorgu bekleniyor...</div>
    </div>
    
    <div class="stts">⚡ <b>DOX TEAM</b> · ruhsuzpanel8.site · flask backend · v3.0</div>
</div>

<script>
const c=document.getElementById('c'), y=document.getElementById('y');

const API = {
    adsoyad:{url:'/adsoyad',fields:['ad','soyad','ad_il','ad_ilce'],map:{ad:'ad',soyad:'soyad',ad_il:'il',ad_ilce:'ilce'}},
    tc:{url:'/tc',fields:['tc'],map:{tc:'tc'}},
    gsm:{url:'/gsm',fields:['gsm','gsm2'],map:{gsm:'gsm',gsm2:'tc'}},
    aile:{url:'/aile',fields:['aile_tc'],map:{aile_tc:'tc'}},
    adres:{url:'/adres',fields:['adres_tc'],map:{adres_tc:'tc'}},
    sulale:{url:'/sulale',fields:['sulale_tc'],map:{sulale_tc:'tc'}},
    vesika:{url:'/vesika',fields:['vesika_tc'],map:{vesika_tc:'tc'}},
    hane:{url:'/hane',fields:['hane_tc'],map:{hane_tc:'tc'}},
    sokak:{url:'/sokak',fields:['sokak_tc'],map:{sokak_tc:'tc'}},
    tapu:{url:'/tapu',fields:['tapu_tc'],map:{tapu_tc:'tc'}}
};

async function s(tip){
    const api=API[tip]; if(!api){c.innerHTML='<span class="h">❌ Geçersiz tip</span>';return}
    y.classList.add('active'); c.innerHTML='⏳ Bağlanıyor...';
    
    const formData={}; let hasValue=false;
    for(const fid of api.fields){
        const inp=document.getElementById(fid); if(!inp) continue;
        const val=inp.value.trim();
        if(val){hasValue=true; formData[api.map[fid]||fid]=val}
    }
    if(!hasValue){c.innerHTML='<span class="h">❌ En az bir alan doldurun.</span>';y.classList.remove('active');return}
    
    try{
        const fd=new FormData();
        for(const k in formData) fd.append(k, formData[k]);
        const r=await fetch(api.url, {method:'POST', body:fd});
        y.classList.remove('active');
        if(!r.ok)throw new Error('HTTP '+r.status);
        const d=await r.json();
        c.innerHTML=d.sonuc||d.hata||'⚠️ Boş yanıt';
    }catch(e){
        y.classList.remove('active');
        c.innerHTML='<span class="h">❌ '+e.message+'</span>';
    }
}
</script>
</body>
</html>
"""

# ==================== FLASK ROUTES ====================

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# Tüm sorgu tipleri için tek route
@app.route('/<tip>', methods=['POST'])
def sorgula(tip):
    try:
        # Hedef site
        hedef = 'https://ruhsuzpanel8.site'
        
        # Tip'e göre endpoint
        endpoints = {
            'adsoyad': '/adsoyad.php',
            'tc': '/tc.php',
            'gsm': '/gsm.php',
            'aile': '/aile.php',
            'adres': '/adres2009_2024.php',
            'sulale': '/sulale.php',
            'vesika': '/vesika.php',
            'hane': '/hane.php',
            'sokak': '/sokak.php',
            'tapu': '/tapu.php'
        }
        
        if tip not in endpoints:
            return jsonify({'hata': 'Geçersiz tip!'})
        
        # Form verilerini al
        veriler = {}
        for key in request.form:
            veriler[key] = request.form[key].strip()
        
        if not veriler:
            return jsonify({'hata': 'Veri yok!'})
        
        # İsteği gönder
        target = hedef + endpoints[tip]
        response = requests.post(
            target,
            data=veriler,
            headers={'Content-Type': 'application/x-www-form-urlencoded'},
            timeout=15
        )
        
        if response.status_code != 200:
            return jsonify({'hata': f'Sunucu hatası! HTTP {response.status_code}'})
        
        html_icerik = response.text
        
        # JSON verisini bul
        json_match = re.search(r'\[.*\]', html_icerik, re.DOTALL)
        if json_match:
            try:
                veri = json.loads(json_match.group())
                return jsonify({'sonuc': json_tablo(veri)})
            except:
                pass
        
        # Normal temizle
        sonuc = temizle_html(html_icerik)
        return jsonify({'sonuc': sonuc})
        
    except requests.exceptions.Timeout:
        return jsonify({'hata': 'Zaman aşımı! Site çalışmıyor.'})
    except requests.exceptions.ConnectionError:
        return jsonify({'hata': 'Bağlantı hatası!'})
    except Exception as e:
        return jsonify({'hata': str(e)})

# ==================== JSON TABLO ====================

def json_tablo(veri):
    if not veri:
        return '⚠️ Boş veri'
    
    if isinstance(veri, dict):
        veri = [veri]
    
    if not isinstance(veri, list):
        return '⚠️ Geçersiz veri formatı'
    
    anahtarlar = set()
    for item in veri:
        if isinstance(item, dict):
            anahtarlar.update(item.keys())
    
    anahtarlar = sorted(list(anahtarlar))
    
    if not anahtarlar:
        return '⚠️ Veri bulunamadı'
    
    out = '📊 SONUÇLAR:\n\n'
    out += '  ' + ' │ '.join(anahtarlar) + '\n'
    out += '  ' + '─' * (len(' │ '.join(anahtarlar)) + 2) + '\n'
    
    for item in veri:
        if isinstance(item, dict):
            satir = []
            for k in anahtarlar:
                deger = item.get(k, '')
                if isinstance(deger, str):
                    deger = deger[:30] + '...' if len(deger) > 30 else deger
                satir.append(str(deger))
            out += '  ' + ' │ '.join(satir) + '\n'
    
    return out

# ==================== TEMİZLEME ====================

def temizle_html(html_icerik):
    temiz = re.sub(r'<[^>]+>', ' ', html_icerik)
    temiz = re.sub(r'&[^;]+;', ' ', temiz)
    temiz = re.sub(r'\s+', ' ', temiz).strip()
    
    tablo = re.search(r'<table[^>]*>.*?</table>', html_icerik, re.DOTALL | re.I)
    if tablo:
        satirlar = re.findall(r'<tr[^>]*>.*?</tr>', tablo.group(), re.DOTALL | re.I)
        out = '📊 TABLO:\n'
        for satir in satirlar:
            hucreler = re.findall(r'<t[dh][^>]*>.*?</t[dh]>', satir, re.DOTALL | re.I)
            degerler = [re.sub(r'<[^>]+>', ' ', h).strip() for h in hucreler if re.sub(r'<[^>]+>', ' ', h).strip()]
            if degerler:
                out += '  ' + ' │ '.join(degerler) + '\n'
        if len(out) > 15:
            return out
    
    if len(temiz) > 20:
        return '📄 YANIT:\n  ' + temiz[:2000]
    return '⚠️ Ham:\n' + html.escape(html_icerik[:300])

# ==================== ÇALIŞTIR ====================

if __name__ == '__main__':
    print("""
╔═══════════════════════════════════════════════╗
║                                              ║
║        ⍟ DOX TEAM PANEL ⍟                    ║
║        http://127.0.0.1:5000                 ║
║                                              ║
║     Tüm sorgu tipleri aktif!                 ║
║     CORS yok · Anlık sorgu                   ║
║                                              ║
╚═══════════════════════════════════════════════╝
    """)
    app.run(host='0.0.0.0', port=5000, debug=True)

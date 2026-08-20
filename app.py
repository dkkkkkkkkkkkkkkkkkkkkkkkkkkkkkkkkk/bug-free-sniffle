#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
⍟ DOX TEAM INTELLIGENCE FRAMEWORK v4.0
└── Kestrel-7 archive reconstruction · sector 7G
└── Full UI overhaul · tabbed · neon · modular
"""

from flask import Flask, request, render_template_string, jsonify
import requests
import re
import json
import html

app = Flask(__name__)

# =============================================================================
# RENK MİMARİSİ (Color Architecture)
# =============================================================================
#
#   Temel:    #0a0e1a  (zift siyahı)
#   Katman:   #111827  (panel yüzeyi)
#   Kenar:    #1e293b  (sınırlar)
#
#   Ana Neon: #00f0ff  (cyan — birincil vurgu)
#   İkincil:  #7c3aed  (mor — gradyan geçişi)
#   Üçüncül:  #f43f5e  (kırmızı — kritik uyarı)
#   Altın:    #fbbf24  (sarı — vip/aile kategorisi)
#
#   Metin:    #e2e8f0  (açık gri)
#   Sönük:    #64748b  (silik metin)
#
#   Gradyan:  linear-gradient(135deg, #00f0ff 0%, #7c3aed 100%)
#
#   Gölge:    0 0 20px rgba(0, 240, 255, 0.08)
#
# =============================================================================

HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>⍟ DOX TEAM · Intelligence Framework v4</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">

<style>
/* ============================================================
   CSS DEĞİŞKENLERİ — RENK TABLOSU
   ============================================================ */
:root {
    --bg-deep:      #0a0e1a;
    --bg-surface:   #111827;
    --bg-card:      #0f1422;
    --bg-elevated:  #1a2035;
    --border:       #1e293b;
    --border-hover: #334155;
    --border-glow:  rgba(0, 240, 255, 0.25);
    
    --cyan:         #00f0ff;
    --cyan-dim:     rgba(0, 240, 255, 0.08);
    --cyan-glow:    rgba(0, 240, 255, 0.15);
    --purple:       #7c3aed;
    --rose:         #f43f5e;
    --gold:         #fbbf24;
    --gold-dim:     rgba(251, 191, 36, 0.08);
    
    --text-primary: #e2e8f0;
    --text-secondary:#94a3b8;
    --text-muted:   #64748b;
    --text-dim:     #475569;
    
    --gradient-neon: linear-gradient(135deg, var(--cyan) 0%, var(--purple) 100%);
    --gradient-gold: linear-gradient(135deg, var(--gold) 0%, #f59e0b 100%);
    --gradient-rose: linear-gradient(135deg, var(--rose) 0%, #e11d48 100%);
    
    --font-sans:    'Inter', system-ui, -apple-system, sans-serif;
    --font-mono:    'JetBrains Mono', 'Fira Code', monospace;
    
    --radius-sm:    6px;
    --radius-md:    10px;
    --radius-lg:    16px;
    --radius-xl:    24px;
    
    --shadow-card:  0 4px 24px rgba(0, 0, 0, 0.4);
    --shadow-glow:  0 0 30px rgba(0, 240, 255, 0.06);
    --shadow-lg:    0 8px 48px rgba(0, 0, 0, 0.5);
}

/* ============================================================
   TEMEL
   ============================================================ */
*, *::before, *::after {
    margin: 0; padding: 0; box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    background: var(--bg-deep);
    color: var(--text-primary);
    font-family: var(--font-sans);
    min-height: 100vh;
    overflow-x: hidden;
    line-height: 1.6;
}

/* Arka plan partikül katmanı */
body::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse at 15% 25%, rgba(0, 240, 255, 0.015) 0%, transparent 60%),
        radial-gradient(ellipse at 85% 75%, rgba(124, 58, 237, 0.015) 0%, transparent 60%),
        radial-gradient(ellipse at 50% 50%, rgba(0, 0, 0, 0.3) 0%, transparent 100%);
    pointer-events: none;
    z-index: 0;
}

/* Grid ızgarası (kalmamış bir altyapının yankısı) */
body::after {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(rgba(0, 240, 255, 0.02) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 255, 0.02) 1px, transparent 1px);
    background-size: 48px 48px;
    pointer-events: none;
    z-index: 0;
}

/* ============================================================
   LAYOUT
   ============================================================ */
.app-wrapper {
    max-width: 1200px;
    margin: 0 auto;
    padding: 24px 20px 40px;
    position: relative;
    z-index: 1;
}

/* ============================================================
   HEADER — LOGO
   ============================================================ */
.header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 0 24px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 28px;
    flex-wrap: wrap;
    gap: 16px;
}

.logo-block {
    display: flex;
    align-items: center;
    gap: 16px;
}

.logo-symbol {
    width: 48px;
    height: 48px;
    border-radius: var(--radius-md);
    background: var(--gradient-neon);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-size: 1.6rem;
    font-weight: 900;
    color: var(--bg-deep);
    box-shadow: 0 0 24px rgba(0, 240, 255, 0.15);
    flex-shrink: 0;
}

.logo-text {
    display: flex;
    flex-direction: column;
}

.logo-title {
    font-family: var(--font-mono);
    font-size: 1.5rem;
    font-weight: 800;
    background: var(--gradient-neon);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    line-height: 1.2;
}

.logo-sub {
    font-size: 0.6rem;
    color: var(--text-dim);
    letter-spacing: 3px;
    text-transform: uppercase;
    font-weight: 400;
}

.logo-sub span {
    color: var(--cyan);
    -webkit-text-fill-color: var(--cyan);
}

/* System status badge */
.sys-status {
    display: flex;
    align-items: center;
    gap: 12px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-xl);
    padding: 8px 18px 8px 14px;
    font-size: 0.7rem;
}

.sys-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--cyan);
    box-shadow: 0 0 10px var(--cyan-glow);
    animation: pulse-dot 2s ease-in-out infinite;
}

@keyframes pulse-dot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(0.85); }
}

.sys-label {
    color: var(--text-muted);
    letter-spacing: 1px;
    font-size: 0.6rem;
    text-transform: uppercase;
}

.sys-version {
    color: var(--text-secondary);
    font-family: var(--font-mono);
    font-size: 0.65rem;
    padding-left: 10px;
    border-left: 1px solid var(--border);
}

/* ============================================================
   DASHBOARD — STATS RIBBON
   ============================================================ */
.dashboard-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap: 8px;
    margin-bottom: 24px;
}

.dash-stat {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 10px 14px;
    text-align: center;
    transition: all 0.25s ease;
}

.dash-stat:hover {
    border-color: var(--border-hover);
    background: var(--bg-surface);
    transform: translateY(-1px);
}

.dash-stat .num {
    font-family: var(--font-mono);
    font-size: 1.2rem;
    font-weight: 700;
    background: var(--gradient-neon);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 0.5px;
}

.dash-stat .label {
    font-size: 0.5rem;
    color: var(--text-dim);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-top: 2px;
    font-weight: 500;
}

.dash-stat.stat-gold .num {
    background: var(--gradient-gold);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ============================================================
   SEKMELER (TABS)
   ============================================================ */
.tab-bar {
    display: flex;
    gap: 2px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 4px;
    margin-bottom: 20px;
    overflow-x: auto;
    scrollbar-width: none;
}

.tab-bar::-webkit-scrollbar {
    display: none;
}

.tab-btn {
    flex: 1;
    min-width: 100px;
    padding: 10px 16px;
    background: transparent;
    border: none;
    border-radius: var(--radius-sm);
    color: var(--text-muted);
    font-family: var(--font-sans);
    font-size: 0.7rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.25s ease;
    white-space: nowrap;
    letter-spacing: 0.3px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
}

.tab-btn:hover {
    color: var(--text-secondary);
    background: rgba(255, 255, 255, 0.03);
}

.tab-btn.active {
    background: var(--bg-elevated);
    color: var(--cyan);
    box-shadow: inset 0 0 0 1px var(--border-glow);
}

.tab-btn .tab-icon {
    font-size: 0.9rem;
}

/* ============================================================
   TAB İÇERİKLERİ
   ============================================================ */
.tab-content {
    display: none;
    animation: fade-up 0.35s ease;
}

.tab-content.active {
    display: block;
}

@keyframes fade-up {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ============================================================
   KART IZGARASI
   ============================================================ */
.card-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 12px;
    margin-bottom: 20px;
}

.card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 16px 18px;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--gradient-neon);
    opacity: 0;
    transition: opacity 0.3s ease;
}

.card:hover {
    border-color: var(--border-hover);
    box-shadow: var(--shadow-card), var(--shadow-glow);
    transform: translateY(-2px);
}

.card:hover::before {
    opacity: 1;
}

.card.card-gold {
    border-color: rgba(251, 191, 36, 0.08);
}

.card.card-gold::before {
    background: var(--gradient-gold);
}

.card.card-gold:hover {
    border-color: rgba(251, 191, 36, 0.15);
}

.card .card-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
}

.card .card-icon {
    font-size: 1.1rem;
    width: 28px;
    text-align: center;
}

.card .card-title {
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--text-secondary);
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.card.card-gold .card-title {
    color: var(--gold);
}

.card .card-body {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.card .field-group {
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.card .field-label {
    font-size: 0.5rem;
    color: var(--text-dim);
    text-transform: uppercase;
    letter-spacing: 0.8px;
    font-weight: 500;
}

.card input {
    width: 100%;
    padding: 7px 10px;
    background: rgba(0, 0, 0, 0.35);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    color: var(--text-primary);
    font-family: var(--font-mono);
    font-size: 0.7rem;
    transition: all 0.25s ease;
}

.card input:focus {
    outline: none;
    border-color: var(--cyan);
    box-shadow: 0 0 0 3px var(--cyan-dim);
}

.card input::placeholder {
    color: var(--text-dim);
    font-family: var(--font-sans);
    font-size: 0.6rem;
}

.card .field-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
}

.card .btn {
    width: 100%;
    padding: 8px 12px;
    margin-top: 6px;
    background: var(--gradient-neon);
    border: none;
    border-radius: var(--radius-sm);
    color: var(--bg-deep);
    font-family: var(--font-sans);
    font-size: 0.65rem;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.3s ease;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.card .btn:hover {
    transform: scale(1.02);
    box-shadow: 0 4px 20px rgba(0, 240, 255, 0.2);
}

.card .btn:active {
    transform: scale(0.98);
}

.card.card-gold .btn {
    background: var(--gradient-gold);
    color: #0a0e1a;
}

.card.card-gold .btn:hover {
    box-shadow: 0 4px 20px rgba(251, 191, 36, 0.2);
}

.card .btn:disabled {
    opacity: 0.4;
    cursor: not-allowed;
    transform: none !important;
}

/* ============================================================
   SONUÇ ALANI
   ============================================================ */
.result-panel {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    overflow: hidden;
    margin-top: 4px;
}

.result-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 18px;
    border-bottom: 1px solid var(--border);
    background: var(--bg-surface);
}

.result-header h2 {
    font-size: 0.65rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.result-header .result-actions {
    display: flex;
    gap: 6px;
}

.result-header .btn-sm {
    background: transparent;
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    color: var(--text-muted);
    padding: 4px 14px;
    font-size: 0.55rem;
    font-family: var(--font-sans);
    cursor: pointer;
    transition: all 0.25s ease;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
}

.result-header .btn-sm:hover {
    border-color: var(--border-hover);
    color: var(--text-secondary);
    background: var(--bg-elevated);
}

#result-output {
    padding: 16px 18px;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    line-height: 1.8;
    color: var(--text-secondary);
    max-height: 480px;
    overflow-y: auto;
    white-space: pre-wrap;
    word-break: break-all;
    min-height: 80px;
}

#result-output .hl-cyan  { color: var(--cyan); }
#result-output .hl-rose  { color: var(--rose); }
#result-output .hl-gold  { color: var(--gold); }
#result-output .hl-dim   { color: var(--text-dim); }
#result-output .hl-green { color: #34d399; }

#loader {
    display: none;
    text-align: center;
    padding: 14px;
    color: var(--cyan);
    font-size: 0.7rem;
    font-family: var(--font-mono);
}

#loader.active {
    display: block;
}

.spinner {
    display: inline-block;
    width: 14px;
    height: 14px;
    border: 2px solid var(--border);
    border-top-color: var(--cyan);
    border-radius: 50%;
    animation: spin 0.7s linear infinite;
    vertical-align: middle;
    margin-right: 8px;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

/* ============================================================
   FOOTER
   ============================================================ */
.footer {
    text-align: center;
    margin-top: 32px;
    padding-top: 18px;
    border-top: 1px solid var(--border);
    color: var(--text-dim);
    font-size: 0.5rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.footer b {
    color: var(--cyan);
    font-weight: 600;
}

.footer .divider {
    color: var(--border);
    margin: 0 8px;
}

/* ============================================================
   SCROLLBAR
   ============================================================ */
::-webkit-scrollbar {
    width: 4px;
    height: 4px;
}
::-webkit-scrollbar-track {
    background: transparent;
}
::-webkit-scrollbar-thumb {
    background: var(--border-hover);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: var(--text-dim);
}

/* ============================================================
   RESPONSIVE
   ============================================================ */
@media (max-width: 900px) {
    .header { flex-direction: column; align-items: flex-start; }
    .sys-status { align-self: flex-start; }
}

@media (max-width: 640px) {
    .app-wrapper { padding: 12px 10px 24px; }
    .logo-title { font-size: 1.1rem; }
    .logo-symbol { width: 36px; height: 36px; font-size: 1.2rem; }
    .card-grid { grid-template-columns: 1fr; }
    .card .field-row { grid-template-columns: 1fr; }
    .dash-stat .num { font-size: 1rem; }
    .tab-btn { font-size: 0.6rem; padding: 8px 10px; min-width: 80px; }
}

@media (max-width: 400px) {
    .tab-btn .tab-icon { display: none; }
    .logo-sub { font-size: 0.5rem; }
}
</style>
</head>
<body>

<div class="app-wrapper">

    <!-- ============================================================
         HEADER / LOGO
         ============================================================ -->
    <header class="header">
        <div class="logo-block">
            <div class="logo-symbol">⍟</div>
            <div class="logo-text">
                <div class="logo-title">DOX TEAM</div>
                <div class="logo-sub"><span>⟁</span> intelligence framework · sector 7G</div>
            </div>
        </div>
        <div class="sys-status">
            <span class="sys-dot"></span>
            <span class="sys-label">Sistem</span>
            <span class="sys-version">v4.0 · ONLINE</span>
        </div>
    </header>

    <!-- ============================================================
         DASHBOARD
         ============================================================ -->
    <div class="dashboard-row">
        <div class="dash-stat">
            <div class="num">10</div>
            <div class="label">Sorgu Modülü</div>
        </div>
        <div class="dash-stat">
            <div class="num">∞</div>
            <div class="label">Anlık Kapasite</div>
        </div>
        <div class="dash-stat">
            <div class="num">TLS</div>
            <div class="label">Kanal Şifreleme</div>
        </div>
        <div class="dash-stat stat-gold">
            <div class="num">6</div>
            <div class="label">VIP Modül</div>
        </div>
        <div class="dash-stat">
            <div class="num">🔒</div>
            <div class="label">Güvenli Bağlantı</div>
        </div>
    </div>

    <!-- ============================================================
         SEKMELER (TABS)
         ============================================================ -->
    <div class="tab-bar" id="tabBar">
        <button class="tab-btn active" data-tab="kisisel">
            <span class="tab-icon">👤</span> Kişisel Bilgiler
        </button>
        <button class="tab-btn" data-tab="iletisim">
            <span class="tab-icon">📡</span> İletişim & Adres
        </button>
        <button class="tab-btn" data-tab="aile">
            <span class="tab-icon">👑</span> Aile & Sülale
        </button>
        <button class="tab-btn" data-tab="mulkiyet">
            <span class="tab-icon">🏛️</span> Mülkiyet & Tapu
        </button>
    </div>

    <!-- ============================================================
     SEKME 1: KİŞİSEL BİLGİLER
     ============================================================ -->
    <div class="tab-content active" id="tab-kisisel">
        <div class="card-grid">
            <!-- Ad Soyad -->
            <div class="card">
                <div class="card-header">
                    <span class="card-icon">👤</span>
                    <span class="card-title">Ad & Soyad Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">Ad</span>
                        <input id="ad" value="DEMIR" placeholder="Ad girin">
                    </div>
                    <div class="field-group">
                        <span class="field-label">Soyad</span>
                        <input id="soyad" value="YILMAZ" placeholder="Soyad girin">
                    </div>
                    <div class="field-row">
                        <div class="field-group">
                            <span class="field-label">İl</span>
                            <input id="ad_il" placeholder="İstanbul">
                        </div>
                        <div class="field-group">
                            <span class="field-label">İlçe</span>
                            <input id="ad_ilce" placeholder="Kadıköy">
                        </div>
                    </div>
                    <button class="btn" onclick="query('adsoyad')">▶ Sorgula</button>
                </div>
            </div>

            <!-- TC Kimlik -->
            <div class="card">
                <div class="card-header">
                    <span class="card-icon">🆔</span>
                    <span class="card-title">TC Kimlik Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="tc" placeholder="12345678901" maxlength="11">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('tc')">▶ Sorgula</button>
                </div>
            </div>

            <!-- GSM -->
            <div class="card">
                <div class="card-header">
                    <span class="card-icon">📱</span>
                    <span class="card-title">GSM → TC</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">GSM Numarası</span>
                        <input id="gsm" placeholder="5051234567">
                    </div>
                    <div class="field-group">
                        <span class="field-label">TC (opsiyonel)</span>
                        <input id="gsm2" placeholder="12345678901">
                    </div>
                    <button class="btn" onclick="query('gsm')">▶ Sorgula</button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================
     SEKME 2: İLETİŞİM & ADRES
     ============================================================ -->
    <div class="tab-content" id="tab-iletisim">
        <div class="card-grid">
            <!-- Adres -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">📍</span>
                    <span class="card-title">Adres Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="adres_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('adres')">▶ Sorgula</button>
                </div>
            </div>

            <!-- Hane -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">🏠</span>
                    <span class="card-title">Hane Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="hane_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('hane')">▶ Sorgula</button>
                </div>
            </div>

            <!-- Sokak -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">🛤️</span>
                    <span class="card-title">Sokak Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="sokak_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('sokak')">▶ Sorgula</button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================
     SEKME 3: AİLE & SÜLALE
     ============================================================ -->
    <div class="tab-content" id="tab-aile">
        <div class="card-grid">
            <!-- Aile -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">👑</span>
                    <span class="card-title">Aile Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="aile_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('aile')">▶ Sorgula</button>
                </div>
            </div>

            <!-- Sülale -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">🌳</span>
                    <span class="card-title">Sülale Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="sulale_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('sulale')">▶ Sorgula</button>
                </div>
            </div>

            <!-- Vesika -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">📜</span>
                    <span class="card-title">Vesika Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="vesika_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('vesika')">▶ Sorgula</button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================
     SEKME 4: MÜLKİYET & TAPU
     ============================================================ -->
    <div class="tab-content" id="tab-mulkiyet">
        <div class="card-grid">
            <!-- Tapu -->
            <div class="card card-gold">
                <div class="card-header">
                    <span class="card-icon">🏛️</span>
                    <span class="card-title">Tapu Sorgu</span>
                </div>
                <div class="card-body">
                    <div class="field-group">
                        <span class="field-label">TC Kimlik No</span>
                        <input id="tapu_tc" placeholder="12345678901">
                    </div>
                    <div style="height:58px"></div>
                    <button class="btn" onclick="query('tapu')">▶ Sorgula</button>
                </div>
            </div>
        </div>
    </div>

    <!-- ============================================================
     SONUÇ PANELİ
     ============================================================ -->
    <div class="result-panel">
        <div class="result-header">
            <h2>⌨ Çıktı / Sonuç</h2>
            <div class="result-actions">
                <button class="btn-sm" onclick="clearResult()">Temizle</button>
            </div>
        </div>
        <div id="loader"><span class="spinner"></span>Sorgu işleniyor...</div>
        <div id="result-output">Sorgu bekleniyor...</div>
    </div>

    <!-- ============================================================
     FOOTER
     ============================================================ -->
    <div class="footer">
        <b>⍟ DOX TEAM</b>
        <span class="divider">//</span>
        <b>ruhsuzpanel8.site</b>
        <span class="divider">//</span>
        flask backend · v4.0
        <span class="divider">//</span>
        kestrel-7 reconstruction
    </div>
</div>

<!-- ============================================================
JAVASCRIPT
============================================================ -->
<script>
const output = document.getElementById('result-output');
const loader = document.getElementById('loader');

// ---- Sekme geçişleri ----
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
    });
});

// ---- API haritası ----
const API = {
    adsoyad: { url:'/adsoyad', fields:['ad','soyad','ad_il','ad_ilce'], map:{ad:'ad',soyad:'soyad',ad_il:'il',ad_ilce:'ilce'} },
    tc:      { url:'/tc',      fields:['tc'],                           map:{tc:'tc'} },
    gsm:     { url:'/gsm',     fields:['gsm','gsm2'],                   map:{gsm:'gsm', gsm2:'tc'} },
    aile:    { url:'/aile',    fields:['aile_tc'],                      map:{aile_tc:'tc'} },
    adres:   { url:'/adres',   fields:['adres_tc'],                     map:{adres_tc:'tc'} },
    sulale:  { url:'/sulale',  fields:['sulale_tc'],                    map:{sulale_tc:'tc'} },
    vesika:  { url:'/vesika',  fields:['vesika_tc'],                    map:{vesika_tc:'tc'} },
    hane:    { url:'/hane',    fields:['hane_tc'],                      map:{hane_tc:'tc'} },
    sokak:   { url:'/sokak',   fields:['sokak_tc'],                     map:{sokak_tc:'tc'} },
    tapu:    { url:'/tapu',    fields:['tapu_tc'],                      map:{tapu_tc:'tc'} }
};

// ---- Sorgu motoru ----
async function query(type) {
    const api = API[type];
    if (!api) {
        output.innerHTML = '<span class="hl-rose">✖ Geçersiz sorgu tipi.</span>';
        return;
    }

    const formData = {};
    let hasValue = false;

    for (const fid of api.fields) {
        const el = document.getElementById(fid);
        if (!el) continue;
        const val = el.value.trim();
        if (val) {
            hasValue = true;
            formData[api.map[fid] || fid] = val;
        }
    }

    if (!hasValue) {
        output.innerHTML = '<span class="hl-rose">✖ En az bir alan doldurmalısınız.</span>';
        return;
    }

    // UI state
    loader.classList.add('active');
    output.innerHTML = '<span class="hl-dim">⏳ Bağlantı kuruluyor...</span>';

    try {
        const fd = new FormData();
        for (const [k, v] of Object.entries(formData)) {
            fd.append(k, v);
        }

        const res = await fetch(api.url, { method: 'POST', body: fd });

        loader.classList.remove('active');

        if (!res.ok) {
            output.innerHTML = '<span class="hl-rose">✖ HTTP ' + res.status + ' — ' + res.statusText + '</span>';
            return;
        }

        const data = await res.json();
        const raw = data.sonuc || data.hata || '⚠ Boş yanıt';

        // Sonuç formatlama
        if (raw.startsWith('📊')) {
            output.innerHTML = raw;
        } else if (raw.startsWith('⚠')) {
            output.innerHTML = '<span class="hl-gold">' + raw + '</span>';
        } else if (raw.startsWith('📄')) {
            output.innerHTML = raw;
        } else {
            output.innerHTML = '<span class="hl-cyan">→ </span>' + raw;
        }

    } catch (e) {
        loader.classList.remove('active');
        output.innerHTML = '<span class="hl-rose">✖ Bağlantı hatası: ' + e.message + '</span>';
    }
}

function clearResult() {
    output.innerHTML = 'Sorgu bekleniyor...';
}

// ---- Enter ile sorgu tetikleme ----
document.querySelectorAll('.card input').forEach(inp => {
    inp.addEventListener('keydown', e => {
        if (e.key === 'Enter') {
            const card = inp.closest('.card');
            const btn = card && card.querySelector('.btn');
            if (btn) btn.click();
        }
    });
});
</script>
</body>
</html>
"""

# =============================================================================
# FLASK ROUTES (değişmedi — aynı backend)
# =============================================================================

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/<tip>', methods=['POST'])
def sorgula(tip):
    try:
        hedef = 'https://ruhsuzpanel8.site'

        endpoints = {
            'adsoyad': '/adsoyad.php',
            'tc':      '/tc.php',
            'gsm':     '/gsm.php',
            'aile':    '/aile.php',
            'adres':   '/adres2009_2024.php',
            'sulale':  '/sulale.php',
            'vesika':  '/vesika.php',
            'hane':    '/hane.php',
            'sokak':   '/sokak.php',
            'tapu':    '/tapu.php'
        }

        if tip not in endpoints:
            return jsonify({'hata': 'Geçersiz tip!'})

        veriler = {}
        for key in request.form:
            veriler[key] = request.form[key].strip()

        if not veriler:
            return jsonify({'hata': 'Veri yok!'})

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

        json_match = re.search(r'\[.*\]', html_icerik, re.DOTALL)
        if json_match:
            try:
                veri = json.loads(json_match.group())
                return jsonify({'sonuc': json_tablo(veri)})
            except:
                pass

        sonuc = temizle_html(html_icerik)
        return jsonify({'sonuc': sonuc})

    except requests.exceptions.Timeout:
        return jsonify({'hata': 'Zaman aşımı! Site çalışmıyor.'})
    except requests.exceptions.ConnectionError:
        return jsonify({'hata': 'Bağlantı hatası!'})
    except Exception as e:
        return jsonify({'hata': str(e)})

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

    out = '<span class="hl-cyan">┌─ SONUÇ TABLOSU ──────────────────────────────────┐</span>\n'
    out += '  <span class="hl-gold">' + ' │ '.join(anahtarlar) + '</span>\n'
    out += '  <span class="hl-dim">' + '─' * min(60, len(' │ '.join(anahtarlar)) + 2) + '</span>\n'

    for item in veri:
        if isinstance(item, dict):
            satir = []
            for k in anahtarlar:
                deger = item.get(k, '')
                if isinstance(deger, str) and len(deger) > 40:
                    deger = deger[:38] + '…'
                satir.append(str(deger))
            out += '  ' + ' │ '.join(satir) + '\n'

    out += '<span class="hl-cyan">└───────────────────────────────────────────────────┘</span>'
    return out

def temizle_html(html_icerik):
    temiz = re.sub(r'<[^>]+>', ' ', html_icerik)
    temiz = re.sub(r'&[^;]+;', ' ', temiz)
    temiz = re.sub(r'\s+', ' ', temiz).strip()

    tablo = re.search(r'<table[^>]*>.*?</table>', html_icerik, re.DOTALL | re.I)
    if tablo:
        satirlar = re.findall(r'<tr[^>]*>.*?</tr>', tablo.group(), re.DOTALL | re.I)
        out = '<span class="hl-cyan">┌─ TABLO ────────────────────────────────────────┐</span>\n'
        for satir in satirlar:
            hucreler = re.findall(r'<t[dh][^>]*>.*?</t[dh]>', satir, re.DOTALL | re.I)
            degerler = [re.sub(r'<[^>]+>', ' ', h).strip() for h in hucreler if re.sub(r'<[^>]+>', ' ', h).strip()]
            if degerler:
                out += '  ' + ' │ '.join(degerler) + '\n'
        out += '<span class="hl-cyan">└──────────────────────────────────────────────────┘</span>'
        if len(out) > 20:
            return out

    if len(temiz) > 20:
        return '<span class="hl-dim">📄 Yanıt:</span>\n  ' + html.escape(temiz[:2000])
    return '<span class="hl-gold">⚠ Ham:</span> ' + html.escape(html_icerik[:300])

if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════╗
║                                                      ║
║   ⍟ DOX TEAM · INTELLIGENCE FRAMEWORK v4.0           ║
║   ─────────────────────────────────────────────       ║
║   Tüm modüller aktif  ·  9 endpoints                 ║
║   Sekmeli arayüz     ·  Neon tasarım                 ║
║                                                      ║
║   → http://127.0.0.1:5000                            ║
║                                                      ║
║   Kestrel-7 arşivinden rekonstrükte edildi.          ║
║   Sektör 7G — jeneratör ömrü: 11 litre.             ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
    """)
    app.run(host='0.0.0.0', port=5000, debug=True)

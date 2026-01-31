# Event Planning Simulator - Main Application (v1.0.1)
import streamlit as st
import numpy as np
import pandas as pd

import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import io
from fpdf import FPDF
import hashlib

# Konfigurasi halaman
st.set_page_config(
    page_title="Event Planning Simulator Indonesia",
    page_icon="🎪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sistem Autentikasi Sederhana
def init_session_state():
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_email' not in st.session_state:
        st.session_state.user_email = ""
    if 'subscription_type' not in st.session_state:
        st.session_state.subscription_type = "free"
    if 'trial_start' not in st.session_state:
        st.session_state.trial_start = datetime.now()
    if 'language' not in st.session_state:
        st.session_state.language = "id"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login_page():
    lang = st.session_state.language
    
    texts = {
        "id": {
            "title": "🎪 Event Planning Simulator Indonesia",
            "subtitle": "Login / Registrasi",
            "email": "Email",
            "password": "Password",
            "login": "Login",
            "demo": "Demo Account: demo@example.com / demo123"
        },
        "en": {
            "title": "🎪 Event Planning Simulator Indonesia",
            "subtitle": "Login / Register",
            "email": "Email",
            "password": "Password",
            "login": "Login",
            "demo": "Demo Account: demo@example.com / demo123"
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    st.subheader(t["subtitle"])
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        email = st.text_input(t["email"])
        password = st.text_input(t["password"], type="password")
        
        if st.button(t["login"]):
            # Demo account
            if email == "demo@example.com" and password == "demo123":
                st.session_state.authenticated = True
                st.session_state.user_email = email
                st.session_state.subscription_type = "free"
                st.rerun()
            # Premium demo
            elif email == "premium@example.com" and password == "premium123":
                st.session_state.authenticated = True
                st.session_state.user_email = email
                st.session_state.subscription_type = "premium"
                st.rerun()
            else:
                st.error("Email atau password salah" if lang == "id" else "Invalid email or password")
        
        st.info(t["demo"])
        st.info("Premium Account: premium@example.com / premium123")

def subscription_page():
    lang = st.session_state.language
    
    texts = {
        "id": {
            "title": "Upgrade ke Premium",
            "current": "Status Saat Ini",
            "free": "Free",
            "premium": "Premium",
            "features_free": [
                "✓ Kalkulator event dasar",
                "✓ Grafik sederhana",
                "✓ Simulasi budget",
                "✗ Simulasi worst-case",
                "✗ Export PDF",
                "✗ Optimasi AI"
            ],
            "features_premium": [
                "✓ Semua fitur Free",
                "✓ Simulasi worst-case detail",
                "✓ Export PDF & Excel",
                "✓ Optimasi budget AI",
                "✓ Analisis risiko mendalam",
                "✓ Support prioritas"
            ],
            "price": "Harga: $10 USD/bulan",
            "payment_options": "Opsi Pembayaran",
            "paypal": "PayPal: pradary@gmail.com",
            "visa": "Visa: xxxx-xxxx-xxxx-xxxx",
            "qris": "QRIS: Atas nama Ary HH",
            "confirm": "Konfirmasi Pembayaran",
            "code": "Kode Verifikasi",
            "verify": "Verifikasi",
            "note": "Setelah pembayaran, kirim bukti ke aryhharyanto@proton.me untuk mendapat kode verifikasi"
        },
        "en": {
            "title": "Upgrade to Premium",
            "current": "Current Status",
            "free": "Free",
            "premium": "Premium",
            "features_free": [
                "✓ Basic event calculator",
                "✓ Simple charts",
                "✓ Budget simulation",
                "✗ Worst-case simulation",
                "✗ PDF export",
                "✗ AI optimization"
            ],
            "features_premium": [
                "✓ All Free features",
                "✓ Detailed worst-case simulation",
                "✓ PDF & Excel export",
                "✓ AI budget optimization",
                "✓ Deep risk analysis",
                "✓ Priority support"
            ],
            "price": "Price: $10 USD/month",
            "payment_options": "Payment Options",
            "paypal": "PayPal: pradary@gmail.com",
            "visa": "Visa: xxxx-xxxx-xxxx-xxxx",
            "qris": "QRIS: Name Ary HH",
            "confirm": "Payment Confirmation",
            "code": "Verification Code",
            "verify": "Verify",
            "note": "After payment, send proof to aryhharyanto@proton.me to get verification code"
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"{t['free']} Plan")
        for feature in t["features_free"]:
            st.write(feature)
    
    with col2:
        st.subheader(f"{t['premium']} Plan ⭐")
        for feature in t["features_premium"]:
            st.write(feature)
        st.info(t["price"])
    
    st.markdown("---")
    
    if st.session_state.subscription_type == "free":
        st.subheader(t["payment_options"])
        st.write(f"💳 {t['paypal']}")
        st.write(f"💳 {t['visa']}")
        st.write(f"📱 {t['qris']}")
        
        st.info(t["note"])
        
        st.subheader(t["confirm"])
        verification_code = st.text_input(t["code"])
        
        if st.button(t["verify"]):
            # Kode demo: PREMIUM2026
            if verification_code == "PREMIUM2026":
                st.session_state.subscription_type = "premium"
                st.success("✅ Premium activated!" if lang == "en" else "✅ Premium diaktifkan!")
                st.rerun()
            else:
                st.error("Invalid code" if lang == "en" else "Kode tidak valid")
    else:
        st.success(f"✅ {t['current']}: {t['premium']}")

def check_premium_feature(feature_name):
    lang = st.session_state.language
    if st.session_state.subscription_type != "premium":
        texts = {
            "id": f"🔒 Fitur '{feature_name}' hanya tersedia untuk pengguna Premium",
            "en": f"🔒 Feature '{feature_name}' is only available for Premium users"
        }
        st.warning(texts[lang])
        if st.button("Upgrade ke Premium" if lang == "id" else "Upgrade to Premium"):
            st.session_state.page = "subscription"
            st.rerun()
        return False
    return True

# Data historis default
EVENT_DEFAULTS = {
    "Seminar": {
        "revenue_range": (50_000_000, 100_000_000),
        "default_revenue": 75_000_000,
        "volatility": 0.05,
        "default_attendance": 200,
        "ticket_price": 250_000,
        "roi_range": (5, 12)
    },
    "Konser": {
        "revenue_range": (200_000_000, 500_000_000),
        "default_revenue": 300_000_000,
        "volatility": 0.30,
        "default_attendance": 2000,
        "ticket_price": 150_000,
        "roi_range": (10, 20)
    },
    "Corporate Gathering": {
        "revenue_range": (100_000_000, 300_000_000),
        "default_revenue": 150_000_000,
        "volatility": 0.10,
        "default_attendance": 500,
        "ticket_price": 300_000,
        "roi_range": (7, 10)
    },
    "Wedding Expo": {
        "revenue_range": (80_000_000, 200_000_000),
        "default_revenue": 120_000_000,
        "volatility": 0.15,
        "default_attendance": 500,
        "ticket_price": 100_000,
        "roi_range": (8, 15)
    }
}

def calculate_event_metrics(params):
    """Menghitung metrik event berdasarkan parameter"""
    
    # Extract parameters
    event_type = params['event_type']
    budget = params['budget']
    contingency = params['contingency']
    duration_months = params['duration_months']
    format_type = params['format_type']
    attendance = params['attendance']
    revenue_estimate = params['revenue_estimate']
    venue_cost = params['venue_cost']
    catering_pct = params['catering_pct']
    promotion_pct = params['promotion_pct']
    tax_rate = params['tax_rate']
    inflation_rate = params['inflation_rate']
    drawdown = params['drawdown']
    
    total_budget = budget + contingency
    
    # Hitung biaya
    catering_cost = total_budget * (catering_pct / 100)
    promotion_cost = total_budget * (promotion_pct / 100)
    
    # Adjustment untuk format
    if format_type == "Offline":
        revenue_multiplier = 1.0
        cost_multiplier = 1.0
    elif format_type == "Online":
        revenue_multiplier = 0.6  # Online biasanya lebih rendah
        cost_multiplier = 0.4  # Biaya lebih rendah
    else:  # Hybrid
        revenue_multiplier = 0.85
        cost_multiplier = 0.7
    
    # Revenue calculation
    base_revenue = attendance * EVENT_DEFAULTS[event_type]['ticket_price']
    adjusted_revenue = base_revenue * revenue_multiplier * (1 - drawdown/100)
    
    # Total costs
    base_costs = venue_cost * cost_multiplier + catering_cost + promotion_cost
    tax_amount = adjusted_revenue * (tax_rate / 100)
    inflation_adjusted_costs = base_costs * (1 + inflation_rate / 100) ** (duration_months / 12)
    total_costs = inflation_adjusted_costs + tax_amount
    
    # Profit calculations
    net_profit = adjusted_revenue - total_costs
    profit_percentage = (net_profit / total_costs) * 100 if total_costs > 0 else 0
    
    # ROI calculation (CAGR)
    if total_costs > 0 and adjusted_revenue > 0:
        roi_annual = ((adjusted_revenue / total_costs) ** (12 / duration_months) - 1) * 100
    else:
        roi_annual = 0
    
    # Real profit after inflation
    real_profit = net_profit / ((1 + inflation_rate / 100) ** (duration_months / 12))
    
    # Risk score (0-100)
    volatility = EVENT_DEFAULTS[event_type]['volatility']
    risk_score = min(100, (volatility * 100 + drawdown + (100 - profit_percentage if profit_percentage < 100 else 0)))
    
    # Breakdown costs
    cost_breakdown = {
        "Venue": venue_cost * cost_multiplier,
        "Catering": catering_cost,
        "Promosi": promotion_cost,
        "Pajak": tax_amount,
        "Inflasi Adjustment": inflation_adjusted_costs - base_costs
    }
    
    return {
        "adjusted_revenue": adjusted_revenue,
        "total_costs": total_costs,
        "net_profit": net_profit,
        "profit_percentage": profit_percentage,
        "roi_annual": roi_annual,
        "real_profit": real_profit,
        "risk_score": risk_score,
        "cost_breakdown": cost_breakdown,
        "tax_amount": tax_amount,
        "base_costs": base_costs
    }

def worst_case_simulation(params):
    """Simulasi worst-case scenario"""
    scenarios = []
    
    # Base case
    base_result = calculate_event_metrics(params)
    scenarios.append(("Base Case", base_result))
    
    # Worst case: attendance drop 20%
    worst_params = params.copy()
    worst_params['attendance'] = int(params['attendance'] * 0.8)
    worst_params['drawdown'] = params['drawdown'] + 10
    worst_result = calculate_event_metrics(worst_params)
    scenarios.append(("Worst Case (-20% attendance)", worst_result))
    
    # Best case: attendance +10%
    best_params = params.copy()
    best_params['attendance'] = int(params['attendance'] * 1.1)
    best_params['drawdown'] = max(0, params['drawdown'] - 5)
    best_result = calculate_event_metrics(best_params)
    scenarios.append(("Best Case (+10% attendance)", best_result))
    
    return scenarios

def optimize_budget(params):
    """Optimasi alokasi budget menggunakan PuLP"""
    try:
        from pulp import LpMaximize, LpProblem, LpVariable, lpSum, LpStatus
        
        # Create problem
        prob = LpProblem("Event_Budget_Optimization", LpMaximize)
        
        # Variables (alokasi percentage untuk venue, catering, promotion)
        venue_pct = LpVariable("Venue_Pct", 0, 60)
        catering_pct = LpVariable("Catering_Pct", 0, 30)
        promotion_pct = LpVariable("Promotion_Pct", 0, 40)
        
        total_budget = params['budget'] + params['contingency']
        
        # Objective: maximize profit (simplified)
        # Asumsi: promosi meningkatkan attendance, venue dan catering adalah fixed costs
        expected_revenue_increase = promotion_pct * 0.02  # 2% increase per 1% promotion
        
        prob += expected_revenue_increase * total_budget
        
        # Constraints
        prob += venue_pct + catering_pct + promotion_pct <= 100  # Total tidak melebihi budget
        prob += venue_pct >= 20  # Minimum venue
        prob += catering_pct >= 10  # Minimum catering
        prob += promotion_pct >= 5  # Minimum promotion
        
        # Volatility constraint
        volatility = EVENT_DEFAULTS[params['event_type']]['volatility']
        if volatility > 0.20:  # High risk events
            prob += promotion_pct >= 15  # Need more promotion
        
        # Solve
        prob.solve()
        
        if LpStatus[prob.status] == 'Optimal':
            return {
                "status": "Optimal",
                "venue_pct": venue_pct.varValue,
                "catering_pct": catering_pct.varValue,
                "promotion_pct": promotion_pct.varValue,
                "expected_improvement": expected_revenue_increase.value()
            }
        else:
            return {"status": "No optimal solution found"}
    
    except ImportError:
        return {"status": "PuLP not installed"}
    except Exception as e:
        return {"status": f"Error: {str(e)}"}

def create_visualizations(results, params, scenarios=None):
    """Membuat visualisasi interaktif"""
    
    # 1. Pie Chart - Cost Breakdown
    fig_pie = go.Figure(data=[go.Pie(
        labels=list(results['cost_breakdown'].keys()),
        values=list(results['cost_breakdown'].values()),
        hole=0.3
    )])
    fig_pie.update_layout(title="Breakdown Biaya Event")
    
    # 2. Line Chart - Revenue Projection
    months = list(range(1, params['duration_months'] + 1))
    
    # Simulate monthly revenue growth
    monthly_revenue_offline = []
    monthly_revenue_online = []
    base_monthly = results['adjusted_revenue'] / params['duration_months']
    
    for month in months:
        growth_factor = (1 + params['inflation_rate']/100/12) ** month
        offline_rev = base_monthly * growth_factor if params['format_type'] in ["Offline", "Hybrid"] else 0
        online_rev = base_monthly * 0.6 * growth_factor if params['format_type'] in ["Online", "Hybrid"] else 0
        
        monthly_revenue_offline.append(offline_rev)
        monthly_revenue_online.append(online_rev)
    
    fig_line = go.Figure()
    
    if params['format_type'] in ["Offline", "Hybrid"]:
        fig_line.add_trace(go.Scatter(
            x=months, y=monthly_revenue_offline,
            mode='lines+markers',
            name='Offline Revenue',
            line=dict(color='blue')
        ))
    
    if params['format_type'] in ["Online", "Hybrid"]:
        fig_line.add_trace(go.Scatter(
            x=months, y=monthly_revenue_online,
            mode='lines+markers',
            name='Online Revenue',
            line=dict(color='green')
        ))
    
    # Add uncertainty bands
    upper_bound = [r * 1.15 for r in monthly_revenue_offline]
    lower_bound = [r * 0.85 for r in monthly_revenue_offline]
    
    fig_line.add_trace(go.Scatter(
        x=months + months[::-1],
        y=upper_bound + lower_bound[::-1],
        fill='toself',
        fillcolor='rgba(0,100,200,0.2)',
        line=dict(color='rgba(255,255,255,0)'),
        name='Uncertainty Range (±15%)',
        showlegend=True
    ))
    
    fig_line.update_layout(
        title="Proyeksi Revenue Bulanan",
        xaxis_title="Bulan",
        yaxis_title="Revenue (Rp)",
        hovermode='x unified'
    )
    
    # 3. Bar Chart - Scenario Comparison
    if scenarios:
        scenario_names = [s[0] for s in scenarios]
        profits = [s[1]['net_profit'] for s in scenarios]
        
        fig_bar = go.Figure(data=[
            go.Bar(name='Net Profit', x=scenario_names, y=profits,
                   marker_color=['green', 'red', 'blue'])
        ])
        fig_bar.update_layout(title="Perbandingan Skenario")
        
        return fig_pie, fig_line, fig_bar
    
    return fig_pie, fig_line, None

def generate_pdf_report(results, params, scenarios):
    """Generate PDF report"""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    
    # Title
    pdf.cell(0, 10, "Event Planning Simulator - Report", ln=True, align='C')
    pdf.ln(10)
    
    # Event details
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Event Details:", ln=True)
    pdf.set_font("Arial", '', 10)
    pdf.cell(0, 6, f"Event Type: {params['event_type']}", ln=True)
    pdf.cell(0, 6, f"Format: {params['format_type']}", ln=True)
    pdf.cell(0, 6, f"Duration: {params['duration_months']} months", ln=True)
    pdf.cell(0, 6, f"Expected Attendance: {params['attendance']}", ln=True)
    pdf.ln(5)
    
    # Financial results
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Financial Results:", ln=True)
    pdf.set_font("Arial", '', 10)
    pdf.cell(0, 6, f"Total Revenue: Rp {results['adjusted_revenue']:,.0f}", ln=True)
    pdf.cell(0, 6, f"Total Costs: Rp {results['total_costs']:,.0f}", ln=True)
    pdf.cell(0, 6, f"Net Profit: Rp {results['net_profit']:,.0f}", ln=True)
    pdf.cell(0, 6, f"Profit Percentage: {results['profit_percentage']:.2f}%", ln=True)
    pdf.cell(0, 6, f"Annual ROI: {results['roi_annual']:.2f}%", ln=True)
    pdf.cell(0, 6, f"Risk Score: {results['risk_score']:.1f}/100", ln=True)
    pdf.ln(5)
    
    # Cost breakdown
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Cost Breakdown:", ln=True)
    pdf.set_font("Arial", '', 10)
    for item, cost in results['cost_breakdown'].items():
        pdf.cell(0, 6, f"{item}: Rp {cost:,.0f}", ln=True)
    
    # Scenarios
    if scenarios:
        pdf.add_page()
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, "Scenario Analysis:", ln=True)
        pdf.set_font("Arial", '', 10)
        for scenario_name, scenario_result in scenarios:
            pdf.ln(3)
            pdf.set_font("Arial", 'B', 10)
            pdf.cell(0, 6, scenario_name, ln=True)
            pdf.set_font("Arial", '', 10)
            pdf.cell(0, 6, f"  Net Profit: Rp {scenario_result['net_profit']:,.0f}", ln=True)
            pdf.cell(0, 6, f"  Profit %: {scenario_result['profit_percentage']:.2f}%", ln=True)
    
    # Footer
    pdf.ln(10)
    pdf.set_font("Arial", 'I', 8)
    pdf.cell(0, 6, "Created by Ary HH (aryhharyanto@proton.me)", ln=True, align='C')
    pdf.cell(0, 6, "Event Planning Simulator Indonesia", ln=True, align='C')
    
    return pdf.output(dest='S').encode('latin-1')

def main_app():
    """Aplikasi utama"""
    lang = st.session_state.language
    
    # Sidebar
    with st.sidebar:
        st.title("Menu")
        
        # Language selector
        lang_option = st.selectbox(
            "Language / Bahasa",
            ["🇮🇩 Indonesia", "🇬🇧 English"],
            index=0 if lang == "id" else 1
        )
        st.session_state.language = "id" if "Indonesia" in lang_option else "en"
        
        st.markdown("---")
        
        menu_options = {
            "id": ["🏠 Beranda", "📊 Simulator", "💳 Subscription", "📖 Panduan", "👤 Profil"],
            "en": ["🏠 Home", "📊 Simulator", "💳 Subscription", "📖 Guide", "👤 Profile"]
        }
        
        page = st.radio("Navigasi", menu_options[lang])
        
        st.markdown("---")
        st.write(f"👤 {st.session_state.user_email}")
        st.write(f"📦 Plan: {st.session_state.subscription_type.title()}")
        
        if st.button("Logout"):
            st.session_state.authenticated = False
            st.rerun()
    
    # Main content
    if "Beranda" in page or "Home" in page:
        show_home_page(lang)
    elif "Simulator" in page:
        show_simulator_page(lang)
    elif "Subscription" in page:
        subscription_page()
    elif "Panduan" in page or "Guide" in page:
        show_guide_page(lang)
    elif "Profil" in page or "Profile" in page:
        show_profile_page(lang)

def show_home_page(lang):
    """Halaman beranda"""
    texts = {
        "id": {
            "title": "🎪 Event Planning Simulator Indonesia",
            "subtitle": "Simulasi Planning Event dengan Proyeksi Profit & Risiko Realistis",
            "vision_title": "Vision",
            "vision_text": "Tools ini bertujuan memberikan simulasi planning event realistis di Indonesia, membantu organizer memahami profit vs risiko untuk keputusan cerdas dan edukasi manajemen event.",
            "features_title": "Fitur Utama",
            "features": [
                "📊 Simulasi budget dan profit untuk berbagai jenis event",
                "📈 Proyeksi revenue dengan faktor inflasi dan risiko",
                "💰 Analisis ROI dan profit bersih realistis",
                "🎯 Perbandingan format Online vs Offline vs Hybrid",
                "⚠️ Simulasi worst-case scenario (Premium)",
                "📑 Export hasil ke PDF dan Excel (Premium)",
                "🤖 Optimasi budget dengan AI (Premium)"
            ],
            "event_types": "Jenis Event yang Didukung",
            "events": [
                "🎤 Seminar - Revenue Rp 50-100 juta",
                "🎵 Konser - Revenue >Rp 200 juta",
                "🏢 Corporate Gathering - ROI 7-10%",
                "💍 Wedding Expo - Attendance 500+ orang"
            ],
            "disclaimer": "⚠️ DISCLAIMER: Ini adalah simulasi kasar untuk edukasi. Hasil tidak menjamin kesuksesan event. Konsultasi dengan profesional event organizer direkomendasikan untuk keputusan final.",
            "start_button": "Mulai Simulasi →"
        },
        "en": {
            "title": "🎪 Event Planning Simulator Indonesia",
            "subtitle": "Event Planning Simulation with Realistic Profit & Risk Projections",
            "vision_title": "Vision",
            "vision_text": "This tool aims to provide realistic event planning simulation in Indonesia, helping organizers understand profit vs risk for smart decisions and event management education.",
            "features_title": "Main Features",
            "features": [
                "📊 Budget and profit simulation for various event types",
                "📈 Revenue projection with inflation and risk factors",
                "💰 Realistic ROI and net profit analysis",
                "🎯 Online vs Offline vs Hybrid format comparison",
                "⚠️ Worst-case scenario simulation (Premium)",
                "📑 Export results to PDF and Excel (Premium)",
                "🤖 AI-powered budget optimization (Premium)"
            ],
            "event_types": "Supported Event Types",
            "events": [
                "🎤 Seminar - Revenue Rp 50-100 million",
                "🎵 Concert - Revenue >Rp 200 million",
                "🏢 Corporate Gathering - ROI 7-10%",
                "💍 Wedding Expo - Attendance 500+ people"
            ],
            "disclaimer": "⚠️ DISCLAIMER: This is a rough simulation for educational purposes. Results do not guarantee event success. Consultation with professional event organizers is recommended for final decisions.",
            "start_button": "Start Simulation →"
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    st.subheader(t["subtitle"])
    
    st.markdown("---")
    
    # Vision
    st.header(t["vision_title"])
    st.info(t["vision_text"])
    
    # Features
    col1, col2 = st.columns(2)
    
    with col1:
        st.header(t["features_title"])
        for feature in t["features"]:
            st.write(feature)
    
    with col2:
        st.header(t["event_types"])
        for event in t["events"]:
            st.write(event)
    
    st.markdown("---")
    
    # Disclaimer
    st.warning(t["disclaimer"])
    
    # CTA
    if st.button(t["start_button"], use_container_width=True):
        st.session_state.page = "simulator"
        st.rerun()

def show_simulator_page(lang):
    """Halaman simulator utama"""
    texts = {
        "id": {
            "title": "Event Planning Simulator",
            "profile_section": "1️⃣ Profil Event",
            "scale": "Skala Event",
            "risk_profile": "Profil Risiko",
            "budget_section": "2️⃣ Budget & Strategi",
            "initial_budget": "Budget Awal (Rp)",
            "contingency": "Contingency Fund (Rp)",
            "duration": "Jangka Waktu Persiapan (bulan)",
            "format": "Format Event",
            "instrument_section": "3️⃣ Instrumen & Parameter",
            "event_type": "Jenis Event",
            "attendance": "Estimasi Attendance",
            "venue_cost": "Biaya Venue (Rp)",
            "catering": "Catering (%)",
            "promotion": "Promosi (%)",
            "tax": "Pajak (%)",
            "economic_section": "4️⃣ Faktor Ekonomi",
            "inflation": "Inflasi Tahunan (%)",
            "drawdown": "Worst-case Drawdown (%)",
            "calculate": "🚀 Hitung Simulasi",
            "results_title": "📊 Hasil Simulasi",
            "revenue": "Total Revenue",
            "costs": "Total Biaya",
            "net_profit": "Profit Bersih",
            "profit_pct": "Profit Percentage",
            "roi": "ROI Tahunan (CAGR)",
            "real_profit": "Profit Riil (setelah inflasi)",
            "risk_score": "Skor Risiko",
            "recommendations": "💡 Rekomendasi",
            "cost_breakdown": "Breakdown Biaya",
            "revenue_projection": "Proyeksi Revenue",
            "scenario_comparison": "Perbandingan Skenario",
            "export_excel": "📥 Download Excel",
            "export_pdf": "📄 Download PDF",
            "optimize": "🤖 Optimasi Budget AI",
            "worst_case": "⚠️ Simulasi Worst-Case"
        },
        "en": {
            "title": "Event Planning Simulator",
            "profile_section": "1️⃣ Event Profile",
            "scale": "Event Scale",
            "risk_profile": "Risk Profile",
            "budget_section": "2️⃣ Budget & Strategy",
            "initial_budget": "Initial Budget (Rp)",
            "contingency": "Contingency Fund (Rp)",
            "duration": "Preparation Duration (months)",
            "format": "Event Format",
            "instrument_section": "3️⃣ Instrument & Parameters",
            "event_type": "Event Type",
            "attendance": "Estimated Attendance",
            "venue_cost": "Venue Cost (Rp)",
            "catering": "Catering (%)",
            "promotion": "Promotion (%)",
            "tax": "Tax (%)",
            "economic_section": "4️⃣ Economic Factors",
            "inflation": "Annual Inflation (%)",
            "drawdown": "Worst-case Drawdown (%)",
            "calculate": "🚀 Calculate Simulation",
            "results_title": "📊 Simulation Results",
            "revenue": "Total Revenue",
            "costs": "Total Costs",
            "net_profit": "Net Profit",
            "profit_pct": "Profit Percentage",
            "roi": "Annual ROI (CAGR)",
            "real_profit": "Real Profit (after inflation)",
            "risk_score": "Risk Score",
            "recommendations": "💡 Recommendations",
            "cost_breakdown": "Cost Breakdown",
            "revenue_projection": "Revenue Projection",
            "scenario_comparison": "Scenario Comparison",
            "export_excel": "📥 Download Excel",
            "export_pdf": "📄 Download PDF",
            "optimize": "🤖 AI Budget Optimization",
            "worst_case": "⚠️ Worst-Case Simulation"
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    
    # Input forms
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(t["profile_section"])
        scale = st.select_slider(t["scale"], 
                                  options=["Kecil", "Menengah", "Besar"],
                                  value="Menengah")
        risk_profile = st.select_slider(t["risk_profile"],
                                        options=["Rendah", "Sedang", "Tinggi"],
                                        value="Sedang")
        
        st.subheader(t["budget_section"])
        budget = st.number_input(t["initial_budget"], 
                                min_value=10_000_000, 
                                max_value=1_000_000_000,
                                value=50_000_000, 
                                step=5_000_000)
        contingency = st.number_input(t["contingency"], 
                                     min_value=0, 
                                     max_value=100_000_000,
                                     value=10_000_000, 
                                     step=1_000_000)
        duration_months = st.slider(t["duration"], 1, 24, 6)
        format_type = st.selectbox(t["format"], 
                                   ["Offline", "Online", "Hybrid"])
    
    with col2:
        st.subheader(t["instrument_section"])
        event_type = st.selectbox(t["event_type"], 
                                  list(EVENT_DEFAULTS.keys()))
        
        default_attendance = EVENT_DEFAULTS[event_type]['default_attendance']
        attendance = st.number_input(t["attendance"], 
                                    min_value=10, 
                                    max_value=10000,
                                    value=default_attendance)
        
        venue_cost = st.number_input(t["venue_cost"], 
                                    min_value=1_000_000, 
                                    max_value=500_000_000,
                                    value=20_000_000, 
                                    step=1_000_000)
        catering_pct = st.slider(t["catering"], 0, 50, 15)
        promotion_pct = st.slider(t["promotion"], 0, 50, 10)
        tax_rate = st.slider(t["tax"], 0, 20, 11)
        
        st.subheader(t["economic_section"])
        inflation_rate = st.slider(t["inflation"], 0.0, 15.0, 5.0, 0.5)
        drawdown = st.slider(t["drawdown"], 0, 50, 10)
    
    # Calculate button
    if st.button(t["calculate"], use_container_width=True, type="primary"):
        # Prepare parameters
        params = {
            'event_type': event_type,
            'budget': budget,
            'contingency': contingency,
            'duration_months': duration_months,
            'format_type': format_type,
            'attendance': attendance,
            'revenue_estimate': EVENT_DEFAULTS[event_type]['default_revenue'],
            'venue_cost': venue_cost,
            'catering_pct': catering_pct,
            'promotion_pct': promotion_pct,
            'tax_rate': tax_rate,
            'inflation_rate': inflation_rate,
            'drawdown': drawdown
        }
        
        # Calculate results
        results = calculate_event_metrics(params)
        
        # Display results
        st.markdown("---")
        st.header(t["results_title"])
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(t["revenue"], f"Rp {results['adjusted_revenue']:,.0f}")
        with col2:
            st.metric(t["costs"], f"Rp {results['total_costs']:,.0f}")
        with col3:
            st.metric(t["net_profit"], f"Rp {results['net_profit']:,.0f}")
        with col4:
            st.metric(t["profit_pct"], f"{results['profit_percentage']:.2f}%")
        
        col5, col6, col7 = st.columns(3)
        
        with col5:
            st.metric(t["roi"], f"{results['roi_annual']:.2f}%")
        with col6:
            st.metric(t["real_profit"], f"Rp {results['real_profit']:,.0f}")
        with col7:
            risk_color = "🟢" if results['risk_score'] < 30 else "🟡" if results['risk_score'] < 60 else "🔴"
            st.metric(t["risk_score"], f"{risk_color} {results['risk_score']:.1f}/100")
        
        # Recommendations
        st.subheader(t["recommendations"])
        
        if results['profit_percentage'] > 15:
            st.success("✅ Profit sangat baik! Event ini berpotensi menguntungkan." if lang == "id" 
                      else "✅ Excellent profit! This event has great potential.")
        elif results['profit_percentage'] > 5:
            st.info("ℹ️ Profit moderat. Pertimbangkan optimasi biaya promosi." if lang == "id"
                   else "ℹ️ Moderate profit. Consider optimizing promotion costs.")
        else:
            st.warning("⚠️ Profit rendah. Pertimbangkan ulang budget atau format event." if lang == "id"
                      else "⚠️ Low profit. Reconsider budget or event format.")
        
        if format_type == "Hybrid":
            st.info("💡 Untuk event hybrid, alokasikan 50% budget ke promosi online untuk reach maksimal." if lang == "id"
                   else "💡 For hybrid events, allocate 50% budget to online promotion for maximum reach.")
        
        # Visualizations
        st.markdown("---")
        
        tab1, tab2, tab3 = st.tabs([t["cost_breakdown"], t["revenue_projection"], t["scenario_comparison"]])
        
        scenarios = None
        if st.session_state.subscription_type == "premium":
            scenarios = worst_case_simulation(params)
        
        fig_pie, fig_line, fig_bar = create_visualizations(results, params, scenarios)
        
        with tab1:
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with tab2:
            st.plotly_chart(fig_line, use_container_width=True)
        
        with tab3:
            if fig_bar and st.session_state.subscription_type == "premium":
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.warning("🔒 Fitur ini hanya tersedia untuk Premium" if lang == "id"
                          else "🔒 This feature is only available for Premium")
                if st.button("Upgrade"):
                    st.session_state.page = "subscription"
                    st.rerun()
        
        # Export options
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Excel export (always available)
            df_results = pd.DataFrame({
                "Metric": ["Revenue", "Total Costs", "Net Profit", "Profit %", "ROI Annual", "Real Profit", "Risk Score"],
                "Value": [
                    results['adjusted_revenue'],
                    results['total_costs'],
                    results['net_profit'],
                    results['profit_percentage'],
                    results['roi_annual'],
                    results['real_profit'],
                    results['risk_score']
                ]
            })
            
            excel_buffer = io.BytesIO()
            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                df_results.to_excel(writer, sheet_name='Results', index=False)
                
                # Cost breakdown
                df_costs = pd.DataFrame({
                    "Item": list(results['cost_breakdown'].keys()),
                    "Amount": list(results['cost_breakdown'].values())
                })
                df_costs.to_excel(writer, sheet_name='Cost Breakdown', index=False)
            
            st.download_button(
                label=t["export_excel"],
                data=excel_buffer.getvalue(),
                file_name=f"event_simulation_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        
        with col2:
            # PDF export (premium only)
            if check_premium_feature("PDF Export"):
                pdf_bytes = generate_pdf_report(results, params, scenarios)
                st.download_button(
                    label=t["export_pdf"],
                    data=pdf_bytes,
                    file_name=f"event_report_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf"
                )
        
        with col3:
            # AI Optimization (premium only)
            if st.button(t["optimize"]):
                if check_premium_feature("AI Optimization"):
                    optimization_result = optimize_budget(params)
                    
                    if optimization_result['status'] == 'Optimal':
                        st.success("✅ Optimasi berhasil!" if lang == "id" else "✅ Optimization successful!")
                        st.write(f"**Venue:** {optimization_result['venue_pct']:.1f}%")
                        st.write(f"**Catering:** {optimization_result['catering_pct']:.1f}%")
                        st.write(f"**Promosi:** {optimization_result['promotion_pct']:.1f}%")
                    else:
                        st.error(optimization_result['status'])

def show_guide_page(lang):
    """Halaman panduan"""
    texts = {
        "id": {
            "title": "📖 Panduan Penggunaan",
            "intro": "Panduan lengkap menggunakan Event Planning Simulator",
            "steps": [
                ("1️⃣ Profil Event", "Pilih skala dan profil risiko event Anda untuk mendapat rekomendasi budget awal."),
                ("2️⃣ Budget & Strategi", "Masukkan budget awal, contingency fund, durasi persiapan, dan pilih format event (online/offline/hybrid)."),
                ("3️⃣ Instrumen & Parameter", "Pilih jenis event, estimasi attendance, dan atur biaya venue, catering, promosi, serta pajak."),
                ("4️⃣ Faktor Ekonomi", "Sesuaikan inflasi tahunan dan worst-case scenario (penurunan attendance)."),
                ("5️⃣ Hitung Simulasi", "Klik tombol 'Hitung Simulasi' untuk melihat proyeksi profit dan analisis risiko."),
                ("6️⃣ Analisis Hasil", "Review revenue, profit bersih, ROI, dan skor risiko. Lihat grafik breakdown biaya dan proyeksi revenue."),
                ("7️⃣ Export & Optimasi", "Download hasil ke Excel/PDF atau gunakan AI untuk optimasi budget (Premium).")
            ],
            "formulas": "📐 Formula yang Digunakan",
            "formula_list": [
                "**Revenue Offline:** Attendance × Harga Tiket × (1 - Drawdown%)",
                "**Revenue Hybrid:** (Offline × 70% + Online × 30%) × Harga Tiket",
                "**Total Biaya:** Venue + Catering + Promosi + Pajak + Inflasi Adjustment",
                "**Profit Bersih:** (Revenue - Total Biaya) / Total Biaya × 100%",
                "**ROI Tahunan (CAGR):** ((Revenue / Total Biaya)^(12/bulan) - 1) × 100%",
                "**Skor Risiko:** Volatilitas × 100 + Drawdown + (100 - Profit%)"
            ],
            "tips": "💡 Tips & Best Practices",
            "tip_list": [
                "✅ Selalu alokasikan contingency fund minimal 15-20% dari budget total",
                "✅ Untuk event berisiko tinggi (konser), tingkatkan budget promosi hingga 20-30%",
                "✅ Format hybrid cocok untuk meminimalkan risiko cuaca dan pandemi",
                "✅ Gunakan simulasi worst-case untuk persiapan mitigasi risiko",
                "✅ Bandingkan hasil dengan benchmark historis (data Kemenparekraf/BPS)"
            ]
        },
        "en": {
            "title": "📖 User Guide",
            "intro": "Complete guide to using Event Planning Simulator",
            "steps": [
                ("1️⃣ Event Profile", "Select event scale and risk profile to get initial budget recommendations."),
                ("2️⃣ Budget & Strategy", "Enter initial budget, contingency fund, preparation duration, and choose event format (online/offline/hybrid)."),
                ("3️⃣ Instrument & Parameters", "Choose event type, estimated attendance, and set venue, catering, promotion costs, and taxes."),
                ("4️⃣ Economic Factors", "Adjust annual inflation and worst-case scenario (attendance decrease)."),
                ("5️⃣ Calculate Simulation", "Click 'Calculate Simulation' button to see profit projections and risk analysis."),
                ("6️⃣ Analyze Results", "Review revenue, net profit, ROI, and risk score. View cost breakdown charts and revenue projections."),
                ("7️⃣ Export & Optimize", "Download results to Excel/PDF or use AI for budget optimization (Premium).")
            ],
            "formulas": "📐 Formulas Used",
            "formula_list": [
                "**Offline Revenue:** Attendance × Ticket Price × (1 - Drawdown%)",
                "**Hybrid Revenue:** (Offline × 70% + Online × 30%) × Ticket Price",
                "**Total Costs:** Venue + Catering + Promotion + Tax + Inflation Adjustment",
                "**Net Profit:** (Revenue - Total Costs) / Total Costs × 100%",
                "**Annual ROI (CAGR):** ((Revenue / Total Costs)^(12/months) - 1) × 100%",
                "**Risk Score:** Volatility × 100 + Drawdown + (100 - Profit%)"
            ],
            "tips": "💡 Tips & Best Practices",
            "tip_list": [
                "✅ Always allocate contingency fund minimum 15-20% of total budget",
                "✅ For high-risk events (concerts), increase promotion budget to 20-30%",
                "✅ Hybrid format is suitable for minimizing weather and pandemic risks",
                "✅ Use worst-case simulation for risk mitigation preparation",
                "✅ Compare results with historical benchmarks (Kemenparekraf/BPS data)"
            ]
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    st.write(t["intro"])
    
    st.markdown("---")
    
    # Steps
    for step_title, step_desc in t["steps"]:
        st.subheader(step_title)
        st.write(step_desc)
        st.markdown("")
    
    st.markdown("---")
    
    # Formulas
    st.header(t["formulas"])
    for formula in t["formula_list"]:
        st.write(formula)
    
    st.markdown("---")
    
    # Tips
    st.header(t["tips"])
    for tip in t["tip_list"]:
        st.write(tip)

def show_profile_page(lang):
    """Halaman profil pengguna"""
    texts = {
        "id": {
            "title": "👤 Profil Pengguna",
            "email": "Email",
            "subscription": "Status Subscription",
            "trial_info": "Informasi Trial",
            "trial_remaining": "Sisa Trial",
            "upgrade": "Upgrade ke Premium",
            "stats_title": "📊 Statistik Penggunaan",
            "simulations": "Total Simulasi",
            "last_login": "Login Terakhir"
        },
        "en": {
            "title": "👤 User Profile",
            "email": "Email",
            "subscription": "Subscription Status",
            "trial_info": "Trial Information",
            "trial_remaining": "Trial Remaining",
            "upgrade": "Upgrade to Premium",
            "stats_title": "📊 Usage Statistics",
            "simulations": "Total Simulations",
            "last_login": "Last Login"
        }
    }
    
    t = texts[lang]
    
    st.title(t["title"])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(t["email"])
        st.write(st.session_state.user_email)
        
        st.subheader(t["subscription"])
        if st.session_state.subscription_type == "premium":
            st.success("⭐ Premium")
        else:
            st.info("📦 Free")
            
            # Trial info
            trial_days = 14
            days_used = (datetime.now() - st.session_state.trial_start).days
            days_remaining = max(0, trial_days - days_used)
            
            st.write(f"{t['trial_remaining']}: {days_remaining} hari" if lang == "id" 
                    else f"{t['trial_remaining']}: {days_remaining} days")
            
            if st.button(t["upgrade"]):
                st.session_state.page = "subscription"
                st.rerun()
    
    with col2:
        st.subheader(t["stats_title"])
        st.metric(t["simulations"], "0")
        st.metric(t["last_login"], datetime.now().strftime("%Y-%m-%d %H:%M"))

# Main execution
def main():
    init_session_state()
    
    if not st.session_state.authenticated:
        login_page()
    else:
        main_app()

if __name__ == "__main__":
    main()

from __future__ import annotations

import streamlit as st


PRIMARY = "#EC4899"
PRIMARY_DARK = "#BE185D"
PRIMARY_SOFT = "#FCE7F3"
PRIMARY_PALE = "#FDF2F8"
ACCENT = "#7C3AED"
ACCENT_SOFT = "#F3E8FF"
BLUE = "#2563EB"
CYAN = "#0891B2"
AMBER = "#F59E0B"
DANGER = "#EF4444"
SUCCESS = "#10B981"
BG = "#FBF7FA"
PANEL = "#FFFFFF"
BORDER = "#F3D6E5"
TEXT = "#1F2937"
MUTED = "#6B7280"


PLOTLY_TEMPLATE = {
    "layout": {
        "paper_bgcolor": BG,
        "plot_bgcolor": PANEL,
        "font": {"color": TEXT, "family": "Inter, Segoe UI, sans-serif"},
        "colorway": [PRIMARY, ACCENT, CYAN, AMBER, SUCCESS, BLUE, DANGER],
        "margin": {"l": 30, "r": 20, "t": 55, "b": 40},
    }
}


def apply_theme() -> None:
    st.markdown(
        f"""
        <style>
        html, body, [class*="css"] {{
            font-family: Inter, Segoe UI, sans-serif;
        }}

        .stApp {{
            background:
                radial-gradient(circle at 8% 5%, rgba(236,72,153,.14), transparent 28%),
                radial-gradient(circle at 90% 8%, rgba(124,58,237,.12), transparent 24%),
                {BG};
            color: {TEXT};
        }}

        .block-container {{
            padding-top: 1.2rem;
            max-width: 1440px;
        }}

        h1, h2, h3 {{
            color: {TEXT};
            letter-spacing: 0;
        }}

        .hero {{
            position: relative;
            overflow: hidden;
            background:
                linear-gradient(135deg, rgba(190,24,93,.97), rgba(236,72,153,.92) 48%, rgba(124,58,237,.93));
            color: white;
            border-radius: 26px;
            padding: 30px 34px;
            box-shadow: 0 24px 70px rgba(190,24,93,.22);
            margin-bottom: 18px;
        }}

        .hero::after {{
            content: "";
            position: absolute;
            right: -80px;
            top: -120px;
            width: 360px;
            height: 360px;
            border-radius: 999px;
            background: rgba(255,255,255,.14);
        }}

        .hero h1 {{
            position: relative;
            margin: 0;
            color: white;
            font-size: clamp(2.1rem, 3vw, 3.5rem);
            font-weight: 850;
        }}

        .hero p {{
            position: relative;
            margin: 8px 0 0 0;
            color: rgba(255,255,255,.9);
            font-size: 1.05rem;
            max-width: 840px;
        }}

        .top-strip {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            margin-top: 20px;
        }}

        .pill-dark {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 12px;
            border-radius: 999px;
            background: rgba(255,255,255,.16);
            border: 1px solid rgba(255,255,255,.24);
            color: #fff;
            font-weight: 750;
            font-size: .87rem;
        }}

        .persona-banner {{
            background: {PANEL};
            border: 1px solid {BORDER};
            border-radius: 22px;
            padding: 20px 22px;
            box-shadow: 0 18px 48px rgba(31,41,55,.07);
            margin: 12px 0 18px 0;
        }}

        .persona-kicker {{
            color: {PRIMARY_DARK};
            font-size: .78rem;
            font-weight: 850;
            text-transform: uppercase;
            letter-spacing: .09em;
        }}

        .persona-title {{
            font-size: clamp(1.55rem, 2vw, 2.25rem);
            font-weight: 850;
            color: {TEXT};
            margin-top: 4px;
        }}

        .persona-copy {{
            color: {MUTED};
            margin-top: 4px;
        }}

        .card {{
            background: rgba(255,255,255,.94);
            border: 1px solid {BORDER};
            border-radius: 20px;
            padding: 18px;
            box-shadow: 0 14px 42px rgba(31,41,55,.07);
            height: 100%;
        }}

        .card-flat {{
            background: {PANEL};
            border: 1px solid #F1D5E3;
            border-radius: 18px;
            padding: 16px;
            height: 100%;
        }}

        .soft-panel {{
            background: linear-gradient(135deg, {PRIMARY_PALE}, #FFFFFF);
            border: 1px solid {BORDER};
            border-radius: 22px;
            padding: 20px;
        }}

        .card-title {{
            color: {TEXT};
            font-weight: 800;
            font-size: 1.04rem;
            margin-bottom: 7px;
        }}

        .muted {{
            color: {MUTED};
            font-size: .92rem;
        }}

        .metric-card {{
            background: {PANEL};
            border: 1px solid {BORDER};
            border-radius: 18px;
            padding: 16px 17px;
            box-shadow: 0 14px 38px rgba(31,41,55,.065);
        }}

        .metric-label {{
            color: {MUTED};
            font-size: .75rem;
            font-weight: 800;
            letter-spacing: .06em;
            text-transform: uppercase;
        }}

        .metric-value {{
            color: {PRIMARY_DARK};
            font-size: 1.65rem;
            font-weight: 850;
            margin-top: 6px;
        }}

        .badge {{
            display: inline-flex;
            align-items: center;
            padding: 5px 9px;
            border-radius: 999px;
            background: {PRIMARY_SOFT};
            color: {PRIMARY_DARK};
            border: 1px solid #F9A8D4;
            font-weight: 800;
            font-size: .74rem;
            margin: 2px 5px 2px 0;
            white-space: nowrap;
        }}

        .badge-purple {{
            background: {ACCENT_SOFT};
            color: #5B21B6;
            border-color: #DDD6FE;
        }}

        .badge-blue {{
            background: #E0F2FE;
            color: #075985;
            border-color: #BAE6FD;
        }}

        .badge-orange {{
            background: #FEF3C7;
            color: #92400E;
            border-color: #FDE68A;
        }}

        .journey-step {{
            border-left: 4px solid {PRIMARY};
            padding: 8px 0 8px 14px;
            margin: 8px 0;
        }}

        .alert-card {{
            background: #FFF7ED;
            border: 1px solid #FED7AA;
            border-left: 6px solid {AMBER};
            border-radius: 16px;
            padding: 14px 16px;
        }}

        .success-card {{
            background: #F0FDF4;
            border: 1px solid #BBF7D0;
            border-left: 6px solid {SUCCESS};
            border-radius: 16px;
            padding: 14px 16px;
        }}

        .stButton > button {{
            background: linear-gradient(135deg, {PRIMARY}, {PRIMARY_DARK});
            color: white;
            border: 0;
            border-radius: 14px;
            padding: .58rem .95rem;
            font-weight: 800;
            box-shadow: 0 10px 24px rgba(190,24,93,.18);
        }}

        .stButton > button:hover {{
            color: white;
            filter: brightness(.98);
            transform: translateY(-1px);
        }}

        div[data-testid="stRadio"] > label {{
            font-weight: 850;
        }}

        div[role="radiogroup"] {{
            gap: 10px;
        }}

        div[role="radiogroup"] label {{
            background: {PANEL};
            border: 1px solid {BORDER};
            border-radius: 16px;
            padding: 11px 16px;
            box-shadow: 0 10px 26px rgba(31,41,55,.055);
        }}

        div[role="radiogroup"] label:has(input:checked) {{
            background: linear-gradient(135deg, {PRIMARY_SOFT}, #FFFFFF);
            border-color: {PRIMARY};
            box-shadow: 0 14px 30px rgba(236,72,153,.16);
        }}

        .stTabs [data-baseweb="tab-list"] {{
            gap: 10px;
            background: rgba(255,255,255,.72);
            border: 1px solid {BORDER};
            border-radius: 20px;
            padding: 8px;
            box-shadow: 0 14px 42px rgba(31,41,55,.055);
        }}

        .stTabs [data-baseweb="tab"] {{
            background: transparent;
            border-radius: 14px;
            padding: 10px 14px;
            min-height: 46px;
            color: {MUTED};
            font-weight: 800;
        }}

        .stTabs [aria-selected="true"] {{
            background: linear-gradient(135deg, {PRIMARY}, {ACCENT}) !important;
            color: white !important;
        }}

        [data-testid="stDataFrame"] {{
            border: 1px solid {BORDER};
            border-radius: 18px;
            overflow: hidden;
            box-shadow: 0 12px 34px rgba(31,41,55,.05);
        }}

        @media (max-width: 760px) {{
            .hero {{
                padding: 24px 20px;
                border-radius: 20px;
            }}
            .top-strip {{
                display: block;
            }}
            .pill-dark {{
                margin: 4px 0;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

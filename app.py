import re
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# =========================================================
# Page config
# =========================================================

st.set_page_config(
    page_title="Compare Lens",
    page_icon="📊",
    layout="wide",
)



st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    .hero-box {
        padding: 1.35rem 1.5rem;
        border: 1px solid #E5E7EB;
        border-radius: 18px;
        background: linear-gradient(135deg, #F8FAFC 0%, #EEF2FF 100%);
        margin-bottom: 1rem;
    }
    .feature-card {
        padding: 1rem 1.1rem;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        background-color: #FFFFFF;
        min-height: 142px;
        box-shadow: 0 1px 4px rgba(15, 23, 42, 0.06);
    }
    .analysis-card {
        padding: 1rem 1.1rem;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        background-color: #F8FAFC;
        margin-bottom: 0.75rem;
    }
    .analysis-card-good {
        padding: 1rem 1.1rem;
        border: 1px solid #BBF7D0;
        border-radius: 16px;
        background-color: #F0FDF4;
        margin-bottom: 0.75rem;
    }
    .analysis-card-warn {
        padding: 1rem 1.1rem;
        border: 1px solid #FDE68A;
        border-radius: 16px;
        background-color: #FFFBEB;
        margin-bottom: 0.75rem;
    }
    .analysis-card-muted {
        padding: 1rem 1.1rem;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        background-color: #F3F4F6;
        color: #4B5563;
        margin-bottom: 0.75rem;
    }
    .small-caption {
        color: #64748B;
        font-size: 0.92rem;
    }
    .card-title {
        font-weight: 700;
        font-size: 1.02rem;
        margin-bottom: 0.35rem;
    }
    .card-value {
        font-weight: 700;
        font-size: 1.35rem;
        margin-bottom: 0.25rem;
    }

    .hero-title {
        font-size: 2.1rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        margin-bottom: 0.35rem;
        color: #0F172A;
    }
    .hero-subtitle {
        font-size: 1.08rem;
        font-weight: 650;
        color: #334155;
        margin-bottom: 0.6rem;
    }
    .hero-desc {
        font-size: 0.96rem;
        color: #64748B;
        line-height: 1.65;
    }
    .feature-card h4 {
        font-size: 1.05rem;
        font-weight: 750;
        color: #0F172A;
        margin-bottom: 0.45rem;
    }
    .feature-card p {
        font-size: 0.93rem;
        color: #64748B;
        line-height: 1.55;
        margin-bottom: 0;
    }
    .mode-card-active {
        padding: 0.9rem 1rem;
        border-radius: 14px;
        border: 1px solid #A5B4FC;
        background-color: #EEF2FF;
        font-weight: 750;
        color: #3730A3;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .mode-card-inactive {
        padding: 0.9rem 1rem;
        border-radius: 14px;
        border: 1px solid #E5E7EB;
        background-color: #F8FAFC;
        font-weight: 650;
        color: #475569;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .mode-caption {
        color: #64748B;
        font-size: 0.86rem;
        margin-top: 0.25rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)



st.markdown(
    """
    <style>
    /* ===== Compare Lens UI polish overrides ===== */

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 3.2rem;
        max-width: 1180px;
    }

    h1 {
        font-weight: 850 !important;
        letter-spacing: -0.035em !important;
        color: #0F172A !important;
        margin-bottom: 0.25rem !important;
    }

    h2, h3 {
        letter-spacing: -0.02em !important;
        color: #111827 !important;
    }

    div[data-testid="stCaptionContainer"] {
        color: #64748B;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        font-weight: 650;
        color: #475569;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #3730A3;
        border-bottom-color: #6366F1;
    }

    /* Hero */
    .hero-box {
        padding: 1.75rem 1.9rem;
        border-radius: 22px;
        border: 1px solid #C7D2FE;
        background:
            radial-gradient(circle at top left, rgba(199, 210, 254, 0.55), transparent 34%),
            linear-gradient(135deg, #F8FAFC 0%, #EEF2FF 58%, #F5F3FF 100%);
        box-shadow: 0 8px 26px rgba(79, 70, 229, 0.08);
        margin-top: 0.25rem;
        margin-bottom: 1.35rem;
    }

    .hero-title {
        font-size: 2.25rem;
        font-weight: 850;
        letter-spacing: -0.045em;
        margin-bottom: 0.38rem;
        color: #0F172A;
    }

    .hero-subtitle {
        font-size: 1.12rem;
        font-weight: 700;
        color: #312E81;
        margin-bottom: 0.68rem;
    }

    .hero-desc {
        font-size: 0.98rem;
        color: #475569;
        line-height: 1.72;
        max-width: 920px;
    }

    /* Feature cards */
    .feature-card {
        padding: 1.15rem 1.2rem;
        border-radius: 18px;
        border: 1px solid #E2E8F0;
        background-color: #FFFFFF;
        min-height: 152px;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.055);
    }

    .feature-card h4 {
        font-size: 1.06rem;
        font-weight: 800;
        color: #0F172A;
        margin-bottom: 0.52rem;
    }

    .feature-card p {
        font-size: 0.93rem;
        color: #64748B;
        line-height: 1.58;
        margin-bottom: 0;
    }

    /* Mode selector */
    .mode-card-active {
        padding: 0.95rem 1.05rem;
        border-radius: 16px;
        border: 1px solid #818CF8;
        background: linear-gradient(135deg, #EEF2FF 0%, #E0E7FF 100%);
        font-weight: 800;
        color: #312E81;
        text-align: center;
        margin-bottom: 0.5rem;
        box-shadow: 0 2px 10px rgba(99, 102, 241, 0.12);
    }

    .mode-card-inactive {
        padding: 0.95rem 1.05rem;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        background-color: #F8FAFC;
        font-weight: 700;
        color: #475569;
        text-align: center;
        margin-bottom: 0.5rem;
    }

    .mode-caption {
        color: #64748B;
        font-size: 0.84rem;
        font-weight: 550;
        margin-top: 0.28rem;
    }

    .mode-card-active .mode-caption {
        color: #4338CA;
    }

    /* Analysis cards */
    .analysis-card,
    .analysis-card-good,
    .analysis-card-warn,
    .analysis-card-muted {
        padding: 1.05rem 1.15rem;
        border-radius: 18px;
        margin-bottom: 0.85rem;
        min-height: 122px;
        box-shadow: 0 1px 7px rgba(15, 23, 42, 0.045);
    }

    .analysis-card {
        border: 1px solid #E2E8F0;
        background-color: #F8FAFC;
    }

    .analysis-card-good {
        border: 1px solid #A7F3D0;
        background: linear-gradient(135deg, #F0FDF4 0%, #ECFDF5 100%);
    }

    .analysis-card-warn {
        border: 1px solid #FDE68A;
        background: linear-gradient(135deg, #FFFBEB 0%, #FEFCE8 100%);
    }

    .analysis-card-muted {
        border: 1px solid #E5E7EB;
        background-color: #F3F4F6;
        color: #4B5563;
    }

    .card-title {
        font-weight: 800;
        font-size: 1rem;
        color: #0F172A;
        margin-bottom: 0.32rem;
    }

    .card-value {
        font-weight: 850;
        font-size: 1.28rem;
        line-height: 1.25;
        color: #111827;
        margin-bottom: 0.42rem;
    }

    .small-caption {
        color: #64748B;
        font-size: 0.9rem;
        line-height: 1.58;
    }

    /* Streamlit native info/success/warning boxes: softer radius */
    div[data-testid="stAlert"] {
        border-radius: 14px;
    }

    /* Dataframe and chart spacing */
    div[data-testid="stDataFrame"] {
        border-radius: 12px;
    }

    div[data-testid="stPlotlyChart"] {
        margin-top: 0.35rem;
        margin-bottom: 1.0rem;
    }

    /* Metrics: slightly softer cards when Streamlit wraps them */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 14px;
        padding: 0.7rem 0.8rem;
        box-shadow: 0 1px 5px rgba(15, 23, 42, 0.035);
    }

    /* Horizontal rules */
    hr {
        margin-top: 1.25rem !important;
        margin-bottom: 1.25rem !important;
        border-color: #E5E7EB !important;
    }

    /* Buttons */
    div.stButton > button {
        border-radius: 12px;
        border: 1px solid #CBD5E1;
        font-weight: 700;
        transition: all 0.15s ease-in-out;
    }

    div.stButton > button:hover {
        border-color: #818CF8;
        color: #3730A3;
        background-color: #EEF2FF;
    }

    /* Expander */
    details {
        border-radius: 14px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)



st.markdown(
    """
    <style>
    /* ===== Compare Lens responsive polish ===== */
    @media (max-width: 760px) {
        .hero-box {
            padding: 1.25rem 1.2rem;
            border-radius: 18px;
        }
        .hero-title {
            font-size: 1.65rem !important;
        }
        .hero-subtitle {
            font-size: 0.98rem !important;
        }
        .hero-desc {
            font-size: 0.9rem !important;
            line-height: 1.62 !important;
        }
        .feature-card {
            min-height: auto;
            margin-bottom: 0.75rem;
        }
        .analysis-card,
        .analysis-card-good,
        .analysis-card-warn,
        .analysis-card-muted {
            min-height: auto;
        }
    }

    .choice-guide {
        padding: 0.85rem 1rem;
        border-radius: 14px;
        border: 1px dashed #A5B4FC;
        background-color: #F8FAFF;
        color: #3730A3;
        font-weight: 650;
        margin-bottom: 0.85rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# Constants
# =========================================================

DATA_PATH = Path("data/global_assets.csv")
SAMPLE_UPLOAD_PATH = Path("sample_data/sample_uploaded_market.csv")

RETURN_WINDOWS = [5, 20, 60]

CORE_PREVIEW_TICKERS = ["SPX", "NDX", "EEM", "VIX", "DXY", "GOLD"]

FORBIDDEN_TERMS = [
    "매수 추천",
    "매도 추천",
    "보유 추천",
    "투자 적기",
    "목표가",
    "적정가",
    "예상 주가",
    "확실한 상승",
    "수익 보장",
]


COLUMN_CANDIDATES = {
    "date": ["date", "Date", "날짜", "기준일", "일자", "trading_date", "time"],
    "ticker": ["ticker", "code", "symbol", "종목코드", "지표코드", "ETF코드", "코드"],
    "indicator_name": ["indicator_name", "name", "asset_name", "지표명", "자산명", "종목명", "이름"],
    "close": ["close", "Close", "price", "value", "종가", "지수값", "가격", "기준가", "값"],
    "indicator_type": ["indicator_type", "type", "asset_type", "지표유형", "자산유형", "유형"],
    "market_region": ["market_region", "region", "country", "market", "국가", "지역", "시장"],
    "analysis_group": ["analysis_group", "group", "category", "분류", "구분", "카테고리"],
    "sector": ["sector", "섹터", "업종", "산업"],
    "theme": ["theme", "테마"],
    "style": ["style", "스타일"],
    "currency": ["currency", "통화"],
    "benchmark": ["benchmark", "벤치마크", "비교기준"],
}

REGIME_DISPLAY = {
    "Risk-on": "위험자산 선호",
    "Risk-off": "위험회피",
    "Rate Pressure": "금리 부담",
    "Dollar Stress": "달러 강세 부담",
    "Volatility Expansion": "변동성 확대",
    "Mixed": "혼조",
}

REGIME_DESCRIPTION = {
    "Risk-on": "주식·신흥국 등 위험자산 흐름이 상대적으로 우세한 상태입니다.",
    "Risk-off": "주식 약세, 변동성 상승, 안전자산 선호가 함께 나타나는 상태입니다.",
    "Rate Pressure": "금리 상승이 성장주와 위험자산 흐름에 부담으로 작용할 수 있는 상태입니다.",
    "Dollar Stress": "달러 강세와 신흥국·사용자 지정 시장 약세가 함께 나타날 수 있는 상태입니다.",
    "Volatility Expansion": "변동성이 확대되어 시장 방향성보다 위험 관리 신호가 커진 상태입니다.",
    "Mixed": "자산군별 방향성이 엇갈려 단일한 흐름으로 해석하기 어려운 상태입니다.",
}

LABEL_DISPLAY = {
    "risk_off_transmission": "글로벌 위험회피 흐름 반영",
    "risk_on_participation": "글로벌 강세 흐름 동조",
    "rate_sensitive_growth_pressure": "금리 부담 민감",
    "dollar_stress_sensitivity": "달러 강세 부담 민감",
    "market_resilience": "글로벌 약세 대비 견조",
    "internal_dispersion": "시장 내부 차별화",
    "market_divergence": "글로벌 흐름과 차별화",
}

WINDOW_LABEL = {
    5: "최근 흐름",
    20: "월간 흐름",
    60: "중기 흐름",
}

GROUP_NAME_DISPLAY = {
    "Technology": "기술",
    "Financials": "금융",
    "Healthcare": "헬스케어",
    "Energy": "에너지",
    "Consumer Discretionary": "소비재",
    "Materials": "소재",
    "Semiconductor": "반도체",
    "AI": "AI",
    "Battery": "2차전지",
    "Dividend": "배당",
    "Growth": "성장",
    "Value": "가치",
    "Export": "수출",
    "growth": "성장",
    "value": "가치",
    "defensive": "방어",
    "cyclical": "경기민감",
    "core": "대표지수",
}



# =========================================================
# Utility functions
# =========================================================

def safe_pct(value):
    if value is None or pd.isna(value):
        return "-"
    return f"{value * 100:,.2f}%"


def safe_num(value, digits=2):
    if value is None or pd.isna(value):
        return "-"
    return f"{value:,.{digits}f}"


def contains_forbidden_terms(message: str) -> bool:
    return any(term in message for term in FORBIDDEN_TERMS)


def filter_insights(messages):
    return [m for m in messages if m and not contains_forbidden_terms(m)]


def regime_name(regime: str) -> str:
    return REGIME_DISPLAY.get(regime, regime)


def label_name(label: str) -> str:
    return LABEL_DISPLAY.get(label, label)


def render_html_card(title, value=None, description="", kind="default"):
    css_class = {
        "good": "analysis-card-good",
        "warn": "analysis-card-warn",
        "muted": "analysis-card-muted",
        "default": "analysis-card",
    }.get(kind, "analysis-card")
    value_html = f'<div class="card-value">{value}</div>' if value is not None else ""
    st.markdown(
        f"""
        <div class="{css_class}">
            <div class="card-title">{title}</div>
            {value_html}
            <div class="small-caption">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def direction_label(value):
    if value is None or pd.isna(value):
        return "판단 제한"
    if value > 0.015:
        return "강세"
    if value < -0.015:
        return "약세"
    return "보합권"


def pp(value):
    if value is None or pd.isna(value):
        return "-"
    return f"{value * 100:+.2f}%p"


def card_kind_from_return(value):
    """수익률 방향에 따른 카드 톤."""
    if value is None or pd.isna(value):
        return "default"
    if value > 0.005:
        return "good"
    if value < -0.005:
        return "warn"
    return "default"


def card_kind_from_keyword(keyword, fallback_value=None):
    """해석 키워드에 따른 카드 톤."""
    text = str(keyword)

    warn_terms = ["약세", "부담", "위험회피", "하락", "민감", "둔화"]
    good_terms = ["견조", "우위", "강세", "완화", "선호", "상반"]

    if any(term in text for term in warn_terms):
        return "warn"
    if any(term in text for term in good_terms):
        return "good"
    return card_kind_from_return(fallback_value)



def group_name(value):
    if value is None or pd.isna(value) or str(value).strip() == "":
        return "-"
    return GROUP_NAME_DISPLAY.get(str(value), str(value))


def regime_support_counts(regime_result):
    current_regime = regime_result["global_regime"]
    current_conditions = regime_result["condition_tables"].get(current_regime, [])
    passed_count = sum(row.get("충족 여부") == "충족" for row in current_conditions)
    total_count = len(current_conditions)

    core_tickers = ["SPX", "NDX", "EEM", "VIX", "DXY"]
    available_core = sum(
        not pd.isna(get_latest_value(regime_result["latest"], ticker, "return_20d"))
        for ticker in core_tickers
    )
    return passed_count, total_count, available_core, len(core_tickers)


def auxiliary_signal_summary(regime_result):
    signals = regime_result.get("auxiliary_signals", [])
    if not signals:
        return "보조 신호 없음"
    names = []
    for item in signals:
        signal = item.get("signal")
        score = item.get("score", np.nan)
        label = regime_name(signal)
        if pd.isna(score):
            names.append(label)
        else:
            names.append(f"{label} {score * 100:.0f}%")
    return " · ".join(names)


def auxiliary_signal_conditions(regime_result):
    rows = []
    for item in regime_result.get("auxiliary_signals", []):
        signal = item.get("signal")
        for row in item.get("conditions", []):
            rows.append({
                "보조 신호": regime_name(signal),
                "조건": row.get("조건"),
                "충족 여부": row.get("충족 여부"),
            })
    return rows




@st.cache_data
def load_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path, encoding="utf-8-sig")


def coerce_numeric(series: pd.Series) -> pd.Series:
    def _clean(x):
        if pd.isna(x):
            return np.nan
        s = str(x).strip()
        if s == "":
            return np.nan
        negative = s.startswith("(") and s.endswith(")")
        s = s.replace(",", "")
        s = s.replace("원", "")
        s = s.replace("$", "")
        s = s.replace("KRW", "")
        s = s.replace("USD", "")
        s = s.replace("%", "")
        s = re.sub(r"[^0-9\.\-\+]", "", s)
        if s in ["", ".", "-", "+"]:
            return np.nan
        try:
            val = float(s)
            if negative:
                val *= -1
            return val
        except ValueError:
            return np.nan

    return series.apply(_clean)


def standardize_date(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce")


def normalize_lines(df: pd.DataFrame, label_col="asset_name") -> pd.DataFrame:
    rows = []
    for ticker, g in df.sort_values("date").groupby("ticker"):
        g = g.dropna(subset=["close"]).copy()
        if g.empty:
            continue
        first = g["close"].iloc[0]
        if first == 0 or pd.isna(first):
            continue
        g["normalized"] = g["close"] / first * 100
        rows.append(g)
    if not rows:
        return pd.DataFrame()
    return pd.concat(rows, ignore_index=True)


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    out = df.copy()
    out["date"] = pd.to_datetime(out["date"], errors="coerce")
    out["close"] = pd.to_numeric(out["close"], errors="coerce")
    out = out.dropna(subset=["date", "close"])
    out = out.sort_values(["ticker", "date"]).reset_index(drop=True)

    for w in RETURN_WINDOWS:
        out[f"return_{w}d"] = out.groupby("ticker")["close"].pct_change(w)

    out["ma_20"] = out.groupby("ticker")["close"].transform(lambda x: x.rolling(20).mean())
    out["ma_gap_20"] = out["close"] / out["ma_20"] - 1
    daily_return = out.groupby("ticker")["close"].pct_change(1)
    out["volatility_20d"] = daily_return.groupby(out["ticker"]).transform(lambda x: x.rolling(20).std())
    return out


def latest_by_ticker(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    return (
        df.sort_values(["ticker", "date"])
        .groupby("ticker", as_index=False)
        .tail(1)
        .reset_index(drop=True)
    )


def get_latest_value(latest: pd.DataFrame, ticker: str, col: str):
    if latest.empty:
        return np.nan
    rows = latest.loc[latest["ticker"] == ticker, col]
    if rows.empty:
        return np.nan
    return rows.iloc[0]


def condition_result(name, value):
    return {"condition": name, "passed": bool(value) if not pd.isna(value) else False}


def classify_global_regime(global_df: pd.DataFrame):
    latest = latest_by_ticker(global_df)

    def r(ticker, window):
        return get_latest_value(latest, ticker, f"return_{window}d")

    def v(ticker):
        return get_latest_value(latest, ticker, "volatility_20d")

    conditions = {
        "Risk-on": [
            ("S&P 500 20일 수익률 > 0", r("SPX", 20) > 0),
            ("Nasdaq 100 20일 수익률 > 0", r("NDX", 20) > 0),
            ("신흥국 ETF 20일 수익률 > 0", r("EEM", 20) > 0),
            ("VIX 20일 변화율 < 0", r("VIX", 20) < 0),
            ("Dollar Index 20일 수익률 < 0", r("DXY", 20) < 0),
            ("Copper 20일 수익률 > 0", r("COPPER", 20) > 0),
        ],
        "Risk-off": [
            ("S&P 500 20일 수익률 < 0", r("SPX", 20) < 0),
            ("Nasdaq 100 20일 수익률 < 0", r("NDX", 20) < 0),
            ("신흥국 ETF 20일 수익률 < 0", r("EEM", 20) < 0),
            ("VIX 20일 변화율 > 0", r("VIX", 20) > 0),
            ("Dollar Index 20일 수익률 > 0", r("DXY", 20) > 0),
            ("Gold 20일 수익률 > 0", r("GOLD", 20) > 0),
        ],
        "Rate Pressure": [
            ("US 10Y Yield 20일 변화 > 0", r("US10Y", 20) > 0),
            ("US 2Y Yield 20일 변화 > 0", r("US2Y", 20) > 0),
            ("Nasdaq 100이 S&P 500 대비 20일 약세", r("NDX", 20) < r("SPX", 20)),
            ("Gold 20일 수익률 < 0", r("GOLD", 20) < 0),
        ],
        "Dollar Stress": [
            ("Dollar Index 20일 수익률 > 0", r("DXY", 20) > 0),
            ("USD/KRW 20일 수익률 > 0", r("USDKRW", 20) > 0),
            ("USD/CNY 20일 수익률 > 0", r("USDCNY", 20) > 0),
            ("EUR/USD 20일 수익률 < 0", r("EURUSD", 20) < 0),
            ("신흥국 ETF 20일 수익률 < 0", r("EEM", 20) < 0),
            ("Copper 20일 수익률 < 0", r("COPPER", 20) < 0),
        ],
        "Volatility Expansion": [
            ("VIX 20일 변화율 > 0", r("VIX", 20) > 0),
            ("S&P 500 20일 변동성 계산 가능", not pd.isna(v("SPX"))),
            ("Nasdaq 100 20일 변동성 계산 가능", not pd.isna(v("NDX"))),
            ("신흥국 ETF 20일 변동성 계산 가능", not pd.isna(v("EEM"))),
        ],
    }

    scores = {}
    condition_tables = {}
    for regime, items in conditions.items():
        available = [(name, passed) for name, passed in items if not pd.isna(passed)]
        if not available:
            scores[regime] = np.nan
            condition_tables[regime] = []
            continue
        passed_count = sum(bool(passed) for _, passed in available)
        scores[regime] = passed_count / len(available)
        condition_tables[regime] = [
            {"조건": name, "충족 여부": "충족" if passed else "미충족"} for name, passed in available
        ]

    # 대표 시장 분류는 방향성을 갖는 주요 분류만 대상으로 선택한다.
    # 변동성 확대는 대표 분류가 아니라 보조 위험 신호로 별도 표시한다.
    primary_regimes = ["Risk-on", "Risk-off", "Rate Pressure", "Dollar Stress"]
    tie_priority = ["Dollar Stress", "Risk-off", "Rate Pressure", "Risk-on"]

    valid_primary_scores = {
        regime: scores.get(regime)
        for regime in primary_regimes
        if not pd.isna(scores.get(regime, np.nan))
    }

    chosen = "Mixed"
    chosen_score = 0

    if valid_primary_scores:
        max_score = max(valid_primary_scores.values())
        if max_score >= 0.6:
            tied = [regime for regime, score in valid_primary_scores.items() if score == max_score]
            for regime in tie_priority:
                if regime in tied:
                    chosen = regime
                    chosen_score = max_score
                    break
        else:
            chosen_score = max_score

    auxiliary_signals = []
    vol_score = scores.get("Volatility Expansion", np.nan)
    if not pd.isna(vol_score) and vol_score >= 0.6:
        auxiliary_signals.append({
            "signal": "Volatility Expansion",
            "score": vol_score,
            "conditions": condition_tables.get("Volatility Expansion", []),
        })

    if chosen_score >= 0.7:
        strength = "High"
    elif chosen_score >= 0.4:
        strength = "Medium"
    else:
        strength = "Low"

    total_conditions = sum(len(v) for v in condition_tables.values())
    available_conditions = total_conditions
    confidence_ratio = available_conditions / max(total_conditions, 1)

    if confidence_ratio >= 0.8:
        confidence = "High"
    elif confidence_ratio >= 0.5:
        confidence = "Medium"
    else:
        confidence = "Low"

    return {
        "global_regime": chosen,
        "signal_strength": strength,
        "confidence_level": confidence,
        "scores": scores,
        "condition_tables": condition_tables,
        "latest": latest,
        "primary_regimes": primary_regimes,
        "auxiliary_signals": auxiliary_signals,
    }


def generate_global_insights(regime_result):
    regime = regime_result["global_regime"]
    latest = regime_result["latest"]

    insights = []
    if regime == "Risk-on":
        insights.append("글로벌 시장은 위험자산 선호 흐름이 상대적으로 우세합니다.")
    elif regime == "Risk-off":
        insights.append("글로벌 시장은 위험회피 성격의 신호가 우세하게 나타납니다.")
    elif regime == "Rate Pressure":
        insights.append("금리 상승 부담이 주요 자산 흐름에 영향을 주는 국면으로 분류됩니다.")
    elif regime == "Dollar Stress":
        insights.append("달러 강세와 일부 위험자산 약세가 함께 나타나 달러 부담 신호가 확인됩니다.")
    elif regime == "Volatility Expansion":
        insights.append("변동성 확대 신호가 확인되어 주요 위험자산 흐름을 함께 점검할 필요가 있습니다.")
    else:
        insights.append("자산군별 방향성이 엇갈려 단일한 시장 방향으로 해석하기 어렵습니다.")

    spx20 = get_latest_value(latest, "SPX", "return_20d")
    dxy20 = get_latest_value(latest, "DXY", "return_20d")
    eem20 = get_latest_value(latest, "EEM", "return_20d")
    vix20 = get_latest_value(latest, "VIX", "return_20d")

    if not pd.isna(spx20) and not pd.isna(vix20):
        if spx20 < 0 and vix20 > 0:
            insights.append("주식 약세와 변동성 상승이 함께 나타나 위험회피 신호를 보완합니다.")
        elif spx20 > 0 and vix20 < 0:
            insights.append("주식 강세와 변동성 완화가 함께 나타나 위험자산 선호 흐름을 보완합니다.")

    if not pd.isna(dxy20) and not pd.isna(eem20):
        if dxy20 > 0 and eem20 < 0:
            insights.append("달러 강세와 신흥국 지표 약세가 함께 나타나 신흥국 부담 신호가 확인됩니다.")

    return filter_insights(insights)[:3]


def generate_global_signal_cards(regime_result, window=20):
    latest = regime_result["latest"]

    def ret(t):
        return get_latest_value(latest, t, f"return_{window}d")

    spx = ret("SPX")
    ndx = ret("NDX")
    eem = ret("EEM")
    dxy = ret("DXY")
    usdkrw = ret("USDKRW")
    us10y = ret("US10Y")
    vix = ret("VIX")
    gold = ret("GOLD")
    copper = ret("COPPER")

    cards = []

    equity_vals = [x for x in [spx, ndx, eem] if not pd.isna(x)]
    if equity_vals:
        weak_count = sum(x < 0 for x in equity_vals)
        strong_count = sum(x > 0 for x in equity_vals)
        if weak_count >= 2:
            status = "약세"
            desc = f"S&P 500, Nasdaq, 신흥국 ETF가 함께 약세를 보이며 위험자산 흐름이 둔화되었습니다.<br>S&P 500 {safe_pct(spx)} · Nasdaq {safe_pct(ndx)} · 신흥국 ETF {safe_pct(eem)}"
            kind = "warn"
        elif strong_count >= 2:
            status = "강세"
            desc = f"S&P 500, Nasdaq, 신흥국 ETF가 함께 강세를 보이며 위험자산 선호 흐름이 확인됩니다.<br>S&P 500 {safe_pct(spx)} · Nasdaq {safe_pct(ndx)} · 신흥국 ETF {safe_pct(eem)}"
            kind = "good"
        else:
            status = "혼조"
            desc = "주요 주식·신흥국 지표의 방향이 엇갈려 단일한 흐름으로 보기 어렵습니다."
            kind = "default"
        cards.append(("주식시장 신호", status, desc, kind))

    if not pd.isna(dxy) or not pd.isna(usdkrw):
        if (not pd.isna(dxy) and dxy > 0) and (not pd.isna(usdkrw) and usdkrw > 0):
            status = "달러 부담 확대"
            desc = f"달러지수와 원/달러 환율이 함께 상승해 달러 강세 부담이 확인됩니다.<br>DXY {safe_pct(dxy)} · USD/KRW {safe_pct(usdkrw)}"
            kind = "warn"
        elif not pd.isna(dxy) and dxy < 0:
            status = "달러 부담 완화"
            desc = f"달러지수가 하락해 달러 강세 부담이 완화되는 흐름입니다.<br>DXY {safe_pct(dxy)}"
            kind = "good"
        else:
            status = "중립"
            desc = "달러·환율 신호가 한 방향으로 강하게 나타나지 않습니다."
            kind = "default"
        cards.append(("달러·환율 신호", status, desc, kind))

    if not pd.isna(us10y):
        if us10y > 0:
            status = "금리 부담"
            desc = f"미국 10년물 금리 흐름을 기준으로 금리 부담을 확인합니다.<br>US 10Y {safe_pct(us10y)}"
            kind = "warn"
        else:
            status = "금리 부담 완화"
            desc = f"미국 10년물 금리가 하락해 금리 부담이 완화되는 흐름입니다.<br>US 10Y {safe_pct(us10y)}"
            kind = "good"
        cards.append(("금리 신호", status, desc, kind))

    if not pd.isna(vix):
        if vix > 0:
            status = "변동성 확대"
            desc = f"VIX 변화율을 기준으로 변동성 확대 여부를 확인합니다.<br>VIX {safe_pct(vix)}"
            kind = "warn"
        else:
            status = "변동성 완화"
            desc = f"VIX가 하락해 변동성 부담이 완화되는 흐름입니다.<br>VIX {safe_pct(vix)}"
            kind = "good"
        cards.append(("변동성 신호", status, desc, kind))

    if not pd.isna(gold) or not pd.isna(copper):
        if not pd.isna(gold) and not pd.isna(copper) and gold > 0 and copper < 0:
            status = "방어적 신호"
            desc = f"Gold와 Copper의 차이를 통해 안전자산과 경기민감 자산의 온도차를 확인합니다.<br>Gold {safe_pct(gold)} · Copper {safe_pct(copper)}"
            kind = "warn"
        else:
            status = "보조 신호"
            desc = f"Gold와 Copper 흐름을 보조 지표로 확인합니다.<br>Gold {safe_pct(gold)} · Copper {safe_pct(copper)}"
            kind = "default"
        cards.append(("원자재 신호", status, desc, kind))

    return cards



def build_return_bar(latest: pd.DataFrame, window: int, title: str):
    col = f"return_{window}d"
    chart_df = latest.dropna(subset=[col]).copy()
    if chart_df.empty:
        return None
    chart_df["수익률(%)"] = chart_df[col] * 100
    chart_df["label"] = chart_df.get("asset_name", chart_df["ticker"])
    fig = px.bar(
        chart_df.sort_values("수익률(%)"),
        x="수익률(%)",
        y="label",
        orientation="h",
        title=title,
        hover_data=["ticker", "asset_group"] if "asset_group" in chart_df.columns else ["ticker"],
    )
    fig.update_layout(height=max(380, min(720, 30 * len(chart_df) + 180)))
    return fig


def build_normalized_line(df: pd.DataFrame, title: str, tickers=None):
    target = df.copy()
    if tickers:
        target = target[target["ticker"].isin(tickers)]
    target = normalize_lines(target)
    if target.empty:
        return None
    label = "asset_name" if "asset_name" in target.columns else "ticker"
    fig = px.line(
        target,
        x="date",
        y="normalized",
        color=label,
        title=title,
        labels={"normalized": "정규화 지수(시작=100)", "date": "날짜"},
    )
    fig.update_layout(height=420)
    return fig


def auto_map_columns(columns):
    mapping = {}
    lower_map = {str(c).lower(): c for c in columns}
    for std_col, candidates in COLUMN_CANDIDATES.items():
        found = None
        for candidate in candidates:
            if candidate in columns:
                found = candidate
                break
            if candidate.lower() in lower_map:
                found = lower_map[candidate.lower()]
                break
        mapping[std_col] = found
    return mapping


def standardize_upload_df(raw_df: pd.DataFrame, mapping: dict):
    rows = []
    for std_col, raw_col in mapping.items():
        if raw_col and raw_col in raw_df.columns:
            rows.append((std_col, raw_col))

    std = pd.DataFrame()
    for std_col, raw_col in rows:
        std[std_col] = raw_df[raw_col]

    if "ticker" not in std.columns and "indicator_name" in std.columns:
        std["ticker"] = std["indicator_name"].astype(str)
    if "indicator_name" not in std.columns and "ticker" in std.columns:
        std["indicator_name"] = std["ticker"].astype(str)

    required_missing = [c for c in ["date", "close"] if c not in std.columns]
    identifier_missing = ("ticker" not in std.columns) and ("indicator_name" not in std.columns)

    validation_messages = []
    if required_missing:
        validation_messages.append(("error", f"필수 컬럼 누락: {', '.join(required_missing)}"))
    if identifier_missing:
        validation_messages.append(("error", "ticker 또는 indicator_name 중 하나가 필요합니다."))

    if required_missing or identifier_missing:
        return std, validation_messages, pd.DataFrame(), []

    before_count = len(std)
    std["date_raw"] = std["date"]
    std["close_raw"] = std["close"]
    std["date"] = standardize_date(std["date"])
    std["close"] = coerce_numeric(std["close"])

    date_fail = std["date"].isna().mean() if before_count else 1
    close_fail = std["close"].isna().mean() if before_count else 1

    if date_fail > 0.2:
        validation_messages.append(("error", f"날짜 변환 실패율이 높습니다: {date_fail:.1%}"))
    elif date_fail > 0:
        validation_messages.append(("warning", f"일부 날짜 변환 실패 행이 제외됩니다: {date_fail:.1%}"))
    else:
        validation_messages.append(("success", "날짜 변환 통과"))

    if close_fail > 0.2:
        validation_messages.append(("error", f"숫자 변환 실패율이 높습니다: {close_fail:.1%}"))
    elif close_fail > 0:
        validation_messages.append(("warning", f"일부 숫자 변환 실패 행이 제외됩니다: {close_fail:.1%}"))
    else:
        validation_messages.append(("success", "숫자 변환 통과"))

    clean = std.dropna(subset=["date", "close"]).copy()
    clean["ticker"] = clean["ticker"].fillna(clean["indicator_name"]).astype(str)
    clean["indicator_name"] = clean["indicator_name"].fillna(clean["ticker"]).astype(str)

    for optional, default in [
        ("market_region", "Unknown"),
        ("indicator_type", "other"),
        ("analysis_group", "other"),
        ("sector", ""),
        ("theme", ""),
        ("style", ""),
    ]:
        if optional not in clean.columns:
            clean[optional] = default
        clean[optional] = clean[optional].fillna(default)

    clean = clean.sort_values(["ticker", "date"])
    clean = clean.drop_duplicates(["ticker", "date"], keep="last")
    clean_ind = add_indicators(clean)

    disabled = []
    for col, label in [("sector", "섹터 분석"), ("theme", "테마 분석"), ("style", "스타일 분석")]:
        if col not in clean_ind.columns or clean_ind[col].replace("", np.nan).dropna().empty:
            disabled.append(f"{label}: {col} 정보가 없어 비활성화")

    if len(clean_ind) < 2:
        disabled.append("유효 관측치가 부족하여 흐름 분석 제한")

    return std, validation_messages, clean_ind, disabled


def analyze_uploaded_market(upload_df: pd.DataFrame):
    if upload_df.empty:
        return {}

    latest = latest_by_ticker(upload_df)

    # Representative market indicator
    market_candidates = latest[latest["analysis_group"].astype(str).str.lower().eq("market")]
    if market_candidates.empty:
        market_candidates = latest[latest["indicator_type"].astype(str).str.lower().eq("market_index")]
    if market_candidates.empty:
        market_row = latest.iloc[0]
    else:
        market_row = market_candidates.iloc[0]

    market_ticker = market_row["ticker"]
    market_name = market_row.get("indicator_name", market_ticker)
    region = market_row.get("market_region", "Unknown")

    r5 = market_row.get("return_5d", np.nan)
    r20 = market_row.get("return_20d", np.nan)
    r60 = market_row.get("return_60d", np.nan)

    if not pd.isna(r20):
        if r5 > 0 and r20 > 0:
            direction = "상승 흐름"
        elif r5 < 0 and r20 < 0:
            direction = "하락 흐름"
        elif r5 > 0 and r20 < 0:
            direction = "월간 약세 속 단기 반등"
        elif r5 < 0 and r20 > 0:
            direction = "월간 상승 속 단기 조정"
        else:
            direction = "방향성 혼조"
    else:
        direction = "제한적 분석"

    group_results = {}
    for group_col in ["sector", "theme", "style"]:
        valid = latest[latest[group_col].replace("", np.nan).notna()] if group_col in latest.columns else pd.DataFrame()
        if not valid.empty and "return_20d" in valid.columns:
            tmp = valid.groupby(group_col, as_index=False)[["return_5d", "return_20d", "return_60d"]].mean(numeric_only=True)
            group_results[group_col] = tmp

    top_sector = None
    bottom_sector = None
    if "sector" in group_results and not group_results["sector"].dropna(subset=["return_20d"]).empty:
        s = group_results["sector"].dropna(subset=["return_20d"]).sort_values("return_20d")
        bottom_sector = s.iloc[0]["sector"]
        top_sector = s.iloc[-1]["sector"]

    insights = []
    if direction != "제한적 분석":
        insights.append(f"{region} 사용자 지정 시장은 {direction}으로 분류됩니다.")
    if top_sector:
        insights.append(f"섹터 기준으로는 {top_sector}가 상대적으로 강한 흐름을 보였습니다.")
    if bottom_sector:
        insights.append(f"반면 {bottom_sector}는 상대적으로 약한 흐름을 보였습니다.")

    return {
        "market_ticker": market_ticker,
        "market_name": market_name,
        "region": region,
        "market_return_5d": r5,
        "market_return_20d": r20,
        "market_return_60d": r60,
        "market_direction": direction,
        "latest": latest,
        "group_results": group_results,
        "top_sector": top_sector,
        "bottom_sector": bottom_sector,
        "insights": filter_insights(insights)[:3],
    }


def get_available_windows(df: pd.DataFrame):
    latest = latest_by_ticker(df)
    windows = []
    for w in RETURN_WINDOWS:
        col = f"return_{w}d"
        if col in latest.columns and latest[col].notna().any():
            windows.append(w)
    return windows or [5]


def group_reaction_summary(uploaded_result, group_col, window):
    group_df = uploaded_result.get("group_results", {}).get(group_col)
    if group_df is None or group_df.empty:
        return None
    col = f"return_{window}d"
    if col not in group_df.columns:
        return None
    valid = group_df.dropna(subset=[col]).copy()
    if valid.empty:
        return None

    market_return = uploaded_result.get(f"market_return_{window}d", np.nan)
    valid["relative"] = valid[col] - market_return if not pd.isna(market_return) else np.nan
    valid = valid.sort_values(col)
    bottom = valid.iloc[0]
    top = valid.iloc[-1]

    return {
        "group_df": valid,
        "top_name": top[group_col],
        "top_return": top[col],
        "top_relative": top["relative"],
        "bottom_name": bottom[group_col],
        "bottom_return": bottom[col],
        "bottom_relative": bottom["relative"],
    }


def build_group_bar(summary, group_col, window, title):
    if not summary:
        return None
    df = summary["group_df"].copy()
    col = f"return_{window}d"
    df["수익률(%)"] = df[col] * 100
    df["표시명"] = df[group_col].apply(group_name)
    fig = px.bar(
        df.sort_values("수익률(%)"),
        x="수익률(%)",
        y="표시명",
        orientation="h",
        title=title,
    )
    fig.update_layout(height=max(320, min(520, 36 * len(df) + 160)))
    return fig


def build_analysis_capability_cards(clean_df, disabled):
    cards = []
    latest = latest_by_ticker(clean_df) if not clean_df.empty else pd.DataFrame()

    def has_return(w):
        col = f"return_{w}d"
        return (not latest.empty) and col in latest.columns and latest[col].notna().any()

    cards.append(("기본 시계열 분석", True, "date, close, ticker 또는 indicator_name 기준으로 가격 흐름을 확인할 수 있습니다."))
    cards.append(("최근 흐름 분석", has_return(5), "5일 기준 최근 반응을 계산합니다." if has_return(5) else "5일 수익률 계산에 필요한 관측치가 부족합니다."))
    cards.append(("월간 흐름 분석", has_return(20), "20일 기준 월간 흐름을 계산합니다." if has_return(20) else "20일 수익률 계산에 필요한 관측치가 부족합니다."))
    cards.append(("중기 흐름 분석", has_return(60), "60일 기준 중기 흐름을 계산합니다." if has_return(60) else "60일 수익률 계산에 필요한 관측치가 부족합니다."))

    for col, name in [("sector", "섹터 분석"), ("theme", "테마 분석"), ("style", "스타일 분석")]:
        active = col in clean_df.columns and clean_df[col].replace("", np.nan).dropna().nunique() >= 1
        cards.append((name, active, f"{col} 컬럼을 기준으로 그룹별 반응을 비교합니다." if active else f"{col} 정보가 없어 해당 분석은 비활성화됩니다."))

    return cards


def infer_internal_keyword(group_col, summary):
    """사용자 지정 시장 분석 탭용 내부 반응 키워드."""
    if not summary:
        return "분석 제한"

    top = str(summary.get("top_name", ""))
    bottom = str(summary.get("bottom_name", ""))
    gap = summary.get("top_return", np.nan) - summary.get("bottom_return", np.nan)

    if pd.isna(gap):
        return "시장 내부 반응 확인"
    if abs(gap) < 0.01:
        return "대표지표와 유사"

    top_lower = top.lower()
    bottom_lower = bottom.lower()

    if group_col == "style":
        if any(x in top_lower for x in ["defensive", "value", "dividend"]) or any(x in top for x in ["방어", "가치", "배당"]):
            return "방어·가치 우위"
        if any(x in bottom_lower for x in ["growth"]) or "성장" in bottom:
            return "성장 스타일 약세"
        return "스타일별 반응 차이"

    if group_col == "theme":
        if any(x in bottom_lower for x in ["ai", "battery", "growth", "semiconductor"]) or any(x in bottom for x in ["AI", "2차전지", "성장", "반도체"]):
            return "성장 테마 약세"
        if any(x in top_lower for x in ["dividend", "value"]) or any(x in top for x in ["배당", "가치"]):
            return "방어 테마 우위"
        return "테마별 반응 엇갈림"

    if group_col == "sector":
        if any(x in top_lower for x in ["health", "energy", "financial"]) or any(x in top for x in ["헬스", "에너지", "금융"]):
            return "방어·가치 섹터 견조"
        if any(x in bottom_lower for x in ["technology", "semi"]) or any(x in bottom for x in ["기술", "반도체"]):
            return "기술 섹터 약세"
        return "시장 내부 차별화"

    return "시장 내부 차별화"


def infer_comparison_keyword(global_regime, uploaded_result, group_col, summary, window):
    """비교 분석 탭용 글로벌-사용자 지정 시장 연결 키워드."""
    if not summary:
        return "분석 제한"

    market_ret = uploaded_result.get(f"market_return_{window}d", np.nan)
    top = str(summary.get("top_name", ""))
    bottom = str(summary.get("bottom_name", ""))

    risk_like = global_regime in ["Risk-off", "Dollar Stress", "Rate Pressure", "Volatility Expansion"]

    if risk_like and not pd.isna(market_ret) and market_ret < 0:
        if group_col == "style" and ("growth" in bottom.lower() or "성장" in bottom):
            return "위험회피 속 성장 약세"
        if group_col == "theme" and any(x in bottom.lower() for x in ["ai", "battery", "growth", "semiconductor"]):
            return "부담 국면에서 성장 테마 약세"
        if group_col == "sector" and any(x in top.lower() for x in ["health", "energy", "financial"]):
            return "글로벌 약세 속 방어 섹터 견조"
        return "글로벌 약세 동조"

    if risk_like and not pd.isna(market_ret) and market_ret > 0:
        return "글로벌 흐름과 상반"

    if global_regime == "Risk-on" and not pd.isna(market_ret) and market_ret > 0:
        return "글로벌 강세 동조"

    return infer_internal_keyword(group_col, summary)




def compare_global_uploaded(regime_result, uploaded_result):
    if not uploaded_result:
        return None

    regime = regime_result["global_regime"]
    direction = uploaded_result.get("market_direction", "제한적 분석")
    r20 = uploaded_result.get("market_return_20d", np.nan)

    labels = []
    summary = []

    if regime == "Risk-off" and not pd.isna(r20):
        if r20 < 0:
            labels.append("risk_off_transmission")
            summary.append("글로벌 위험회피 흐름이 사용자 지정 시장에도 일부 반영된 것으로 해석됩니다.")
        elif r20 > 0:
            labels.append("market_resilience")
            summary.append("글로벌 약세 성격의 신호에도 사용자 지정 시장은 상대적으로 견조한 흐름을 보였습니다.")

    if regime == "Dollar Stress" and not pd.isna(r20) and r20 < 0:
        labels.append("dollar_stress_sensitivity")
        summary.append("달러 강세 부담이 사용자 지정 시장 약세와 연결될 가능성이 있습니다.")

    if regime == "Risk-on" and not pd.isna(r20) and r20 > 0:
        labels.append("risk_on_participation")
        summary.append("사용자 지정 시장이 글로벌 위험자산 선호 흐름에 동조하는 모습을 보였습니다.")

    if uploaded_result.get("top_sector") and uploaded_result.get("bottom_sector"):
        labels.append("internal_dispersion")
        summary.append("사용자 지정 시장 내부에서 섹터 간 차별화가 확인됩니다.")

    if not labels:
        labels.append("market_divergence")
        summary.append("글로벌 시장 분류와 사용자 지정 시장 반응이 명확히 같은 방향으로 나타나지는 않았습니다.")

    return {
        "labels": labels[:3],
        "summary": filter_insights(summary)[:3],
        "global_regime": regime,
        "market_direction": direction,
    }


# =========================================================
# Load data
# =========================================================

if "analysis_mode" not in st.session_state:
    st.session_state.analysis_mode = "global"

if "upload_source" not in st.session_state:
    st.session_state.upload_source = "sample"

if "uploaded_analysis" not in st.session_state:
    st.session_state.uploaded_analysis = None

if "uploaded_clean_df" not in st.session_state:
    st.session_state.uploaded_clean_df = pd.DataFrame()

if "upload_validation" not in st.session_state:
    st.session_state.upload_validation = []

try:
    global_raw = load_csv(str(DATA_PATH))
except FileNotFoundError:
    st.error("data/global_assets.csv 파일을 찾을 수 없습니다. data 폴더에 데모 데이터를 넣어주세요.")
    st.stop()

required_global_cols = {"date", "ticker", "asset_name", "asset_group", "close"}
missing_global = required_global_cols - set(global_raw.columns)
if missing_global:
    st.error(f"내장 글로벌 데이터 필수 컬럼이 누락되었습니다: {', '.join(missing_global)}")
    st.stop()

global_df = add_indicators(global_raw)
regime_result = classify_global_regime(global_df)
global_insights = generate_global_insights(regime_result)
global_latest = regime_result["latest"]


# =========================================================
# Header
# =========================================================

st.title("Compare Lens")
st.caption(
    "내장 글로벌 자산 데이터로 시장 흐름을 요약하고, 샘플 또는 사용자 CSV 데이터로 사용자 지정 시장·섹터·테마 반응을 비교합니다."
)

tabs = st.tabs(["시장 요약", "글로벌 분석", "사용자 지정 시장 분석", "비교 분석", "규칙 확인"])


# =========================================================
# Tab 1: Summary
# =========================================================

with tabs[0]:
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-title">Compare Lens란?</div>
            <div class="hero-subtitle">글로벌 시장 분류와 사용자 지정 시장 반응을 비교하는 데이터 대시보드</div>
            <div class="hero-desc">
                Compare Lens는 글로벌 자산 흐름을 먼저 해석하고,<br>
                샘플 데이터 또는 사용자 CSV를 활용해 관심 시장·섹터·테마 반응이<br>
                글로벌 흐름과 어떻게 다른지 비교합니다.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            """
            <div class="feature-card">
                <h4>글로벌 시장 분류</h4>
                <p>주식·환율·금리·원자재 흐름을 종합해 현재 글로벌 시장 분류를 확인합니다.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="feature-card">
                <h4>사용자 지정 시장 분석</h4>
                <p>샘플 데이터 또는 사용자 CSV로 관심 시장·섹터·테마 반응을 분석합니다.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            """
            <div class="feature-card">
                <h4>글로벌-지정 시장 비교</h4>
                <p>글로벌 대표지수 대비 사용자 지정 시장의 상대 강도와 내부 반응을 비교합니다.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()
    st.subheader("분석 방식 선택")

    b1, b2 = st.columns(2)
    with b1:
        if st.button("① 글로벌 시장 흐름 선택", use_container_width=True):
            st.session_state.analysis_mode = "global"
            st.session_state.uploaded_analysis = None
            st.session_state.uploaded_clean_df = pd.DataFrame()
            st.session_state.upload_validation = []
    with b2:
        if st.button("② 사용자 지정 시장 분석 선택", use_container_width=True):
            st.session_state.analysis_mode = "specific"
            st.session_state.upload_source = "sample"
            st.session_state.uploaded_analysis = None
            st.session_state.uploaded_clean_df = pd.DataFrame()
            st.session_state.upload_validation = []

    selected_mode = st.session_state.analysis_mode
    st.markdown(
        """
        <div class="choice-guide">
            먼저 아래 두 버튼 중 하나를 선택하세요. 선택한 방식에 따라 사용자 지정 시장 분석 탭과 비교 분석 탭의 활성화 상태가 달라집니다.
        </div>
        """,
        unsafe_allow_html=True,
    )

    mode_col1, mode_col2 = st.columns(2)
    with mode_col1:
        mode_class = "mode-card-active" if selected_mode == "global" else "mode-card-inactive"
        st.markdown(
            f"""
            <div class="{mode_class}">
                글로벌 시장 흐름
                <div class="mode-caption">내장 글로벌 자산 데이터 기준</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with mode_col2:
        mode_class = "mode-card-active" if selected_mode == "specific" else "mode-card-inactive"
        st.markdown(
            f"""
            <div class="{mode_class}">
                사용자 지정 시장 분석
                <div class="mode-caption">샘플 데이터 또는 사용자 CSV 기준</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if selected_mode == "global":
        st.info("현재는 내장 글로벌 자산 데이터를 기준으로 시장 흐름을 요약합니다. 사용자 지정 시장 분석과 비교 분석은 사용자 지정 시장 분석을 선택하면 활성화됩니다.")
    else:
        st.success("사용자 지정 시장 분석은 샘플 데이터로 바로 체험하거나, 사용자 CSV를 업로드해 실행할 수 있습니다. 사용자 지정 시장 분석 탭에서 샘플 데이터와 사용자 데이터 중 하나를 선택하세요.")

    st.divider()
    st.subheader("현재 글로벌 시장 요약")

    current_regime = regime_result["global_regime"]
    passed_count, total_count, available_core, total_core = regime_support_counts(regime_result)

    with st.container(border=True):
        st.markdown("##### 글로벌 시장 분류")
        st.markdown(f"### {regime_name(current_regime)}")
        st.write(REGIME_DESCRIPTION.get(current_regime, ""))

        info_col1, info_col2 = st.columns(2)
        with info_col1:
            st.caption(f"분류 근거: {total_count}개 조건 중 {passed_count}개 충족")
        with info_col2:
            st.caption(f"데이터 충족: 주요 지표 {total_core}개 중 {available_core}개 계산 가능")
        st.caption(f"보조 신호: {auxiliary_signal_summary(regime_result)}")

    st.markdown("#### 핵심 인사이트")
    for msg in global_insights:
        st.info(msg)

    st.markdown("#### 주요 자산 수익률 요약")
    summary_window = st.selectbox("수익률 기간", [5, 20, 60], index=1, key="summary_return_window")
    fig = build_return_bar(
        global_latest[global_latest["ticker"].isin(CORE_PREVIEW_TICKERS)],
        summary_window,
        f"주요 자산 {summary_window}일 수익률",
    )
    if fig:
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning(f"{summary_window}일 수익률을 계산할 수 있는 데이터가 부족합니다.")

    st.markdown("#### 글로벌 자산 흐름 미리보기")
    line_fig = build_normalized_line(global_df, "주요 글로벌 자산 정규화 흐름", CORE_PREVIEW_TICKERS)
    if line_fig:
        st.plotly_chart(line_fig, use_container_width=True)

    st.caption("본 대시보드는 시장 상태와 주요 신호를 요약하는 도구이며, 투자 추천이나 매수·매도 판단을 제공하지 않습니다.")


# =========================================================
# Tab 2: Global analysis
# =========================================================

with tabs[1]:
    st.subheader("글로벌 분석")
    st.caption("선택한 기간 기준으로 주식, 달러·환율, 금리, 변동성, 원자재 신호를 요약하고 현재 시장 분류의 판단 근거를 확인합니다.")

    st.markdown("#### 글로벌 신호 요약")
    st.caption("각 카드는 선택 기간의 핵심 지표를 해석한 요약입니다. 상세 수익률 비교는 아래 차트에서 확인할 수 있습니다.")
    signal_window = st.selectbox("신호 해석 기간", [5, 20, 60], index=1, key="global_signal_window")
    sig_cols = st.columns(2)
    for idx, (title, status, desc, kind) in enumerate(generate_global_signal_cards(regime_result, signal_window)):
        with sig_cols[idx % 2]:
            render_html_card(title, status, desc, kind)

    asset_groups = sorted(global_df["asset_group"].dropna().unique().tolist())
    selected_groups = st.multiselect("자산군 필터", asset_groups, default=asset_groups)
    filtered_global = global_df[global_df["asset_group"].isin(selected_groups)] if selected_groups else global_df

    line_fig = build_normalized_line(filtered_global, "글로벌 자산 정규화 라인 차트")
    if line_fig:
        st.plotly_chart(line_fig, use_container_width=True)
    else:
        st.warning("정규화 라인 차트를 표시할 데이터가 부족합니다.")

    window = st.selectbox("수익률 기간 선택", [5, 20, 60], index=1, key="global_return_window")
    latest_filtered = latest_by_ticker(filtered_global)
    bar_fig = build_return_bar(latest_filtered, window, f"자산별 {window}일 수익률")
    if bar_fig:
        st.plotly_chart(bar_fig, use_container_width=True)
    else:
        st.warning(f"{window}일 수익률을 계산할 수 없습니다.")

    st.markdown("#### 현재 시장 분류 판단 근거")
    current_regime = regime_result["global_regime"]
    if current_regime == "Mixed":
        st.info("현재 시장 분류: 혼조. 주요 분류 조건의 충족률이 기준에 도달하지 않아 단일 분류로 해석하지 않습니다.")
    else:
        st.info(f"현재 시장 분류: {regime_name(current_regime)}. 아래 조건은 현재 분류를 판단한 주요 근거입니다.")
        cur_conditions = regime_result["condition_tables"].get(current_regime, [])
        if cur_conditions:
            st.dataframe(pd.DataFrame(cur_conditions), use_container_width=True, hide_index=True)

    aux_rows = auxiliary_signal_conditions(regime_result)
    if aux_rows:
        st.markdown("#### 보조 신호")
        st.caption("보조 신호는 대표 시장 분류를 대체하지 않고, 현재 시장의 위험 강도를 보완해 설명합니다.")
        st.dataframe(pd.DataFrame(aux_rows), use_container_width=True, hide_index=True)

    with st.expander("다른 시장 분류 조건 확인"):
        for regime, rows in regime_result["condition_tables"].items():
            if regime == current_regime:
                continue
            st.markdown(f"##### {regime_name(regime)}")
            if rows:
                st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
            else:
                st.caption("계산 가능한 조건이 없습니다.")

    st.markdown("#### 자산별 최신 지표")
    display_cols = ["date", "ticker", "asset_name", "asset_group", "close", "return_5d", "return_20d", "return_60d", "volatility_20d"]
    table = global_latest[[c for c in display_cols if c in global_latest.columns]].copy()
    for c in ["return_5d", "return_20d", "return_60d", "volatility_20d"]:
        if c in table.columns:
            table[c] = table[c].apply(lambda x: None if pd.isna(x) else round(x * 100, 2))
    st.dataframe(table, use_container_width=True, hide_index=True)


# =========================================================
# Tab 3: Upload analysis
# =========================================================

with tabs[2]:
    st.subheader("사용자 지정 시장 분석")
    st.caption("샘플 데이터로 기능을 바로 체험하거나, 사용자 CSV를 업로드해 관심 시장·섹터·테마 반응을 분석할 수 있습니다.")

    if st.session_state.analysis_mode != "specific":
        st.info("현재는 글로벌 시장 흐름 모드입니다. 시장 요약 탭에서 '사용자 지정 시장 분석'을 선택하면 샘플 데이터 체험 또는 CSV 업로드 분석이 활성화됩니다.")
        raw_upload = None
    else:
        source = st.radio(
            "분석 방식",
            ["샘플 데이터로 체험", "내 CSV 업로드"],
            index=0 if st.session_state.upload_source == "sample" else 1,
            horizontal=True,
        )
        new_source = "sample" if source == "샘플 데이터로 체험" else "upload"
        if new_source != st.session_state.upload_source:
            st.session_state.uploaded_analysis = None
            st.session_state.uploaded_clean_df = pd.DataFrame()
            st.session_state.upload_validation = []
        st.session_state.upload_source = new_source

        raw_upload = None
        if st.session_state.upload_source == "sample":
            try:
                raw_upload = load_csv(str(SAMPLE_UPLOAD_PATH))
                st.success("샘플 데이터가 로드되었습니다. 이 데이터로 컬럼 매핑, 검증, 시장 분석 흐름을 체험할 수 있습니다.")
            except FileNotFoundError:
                st.error("sample_data/sample_uploaded_market.csv 파일을 찾을 수 없습니다.")
        else:
            uploaded_file = st.file_uploader("CSV 파일 업로드", type=["csv"])
            if uploaded_file is not None:
                raw_upload = pd.read_csv(uploaded_file, encoding="utf-8-sig")
            else:
                st.session_state.uploaded_analysis = None
                st.session_state.uploaded_clean_df = pd.DataFrame()
                st.session_state.upload_validation = []
                st.info("CSV 파일을 업로드하면 컬럼 매핑과 검증을 진행할 수 있습니다.")

    if raw_upload is not None and not raw_upload.empty:
        st.markdown("#### 원본 데이터 미리보기")
        st.dataframe(raw_upload.head(20), use_container_width=True)

        st.markdown("#### 컬럼 매핑")
        auto_mapping = auto_map_columns(raw_upload.columns)
        mapping = {}
        options = ["사용 안 함"] + list(raw_upload.columns)

        map_cols = st.columns(3)
        std_cols = ["date", "close", "ticker", "indicator_name", "market_region", "analysis_group", "sector", "theme", "style", "indicator_type"]
        for i, std_col in enumerate(std_cols):
            with map_cols[i % 3]:
                default = auto_mapping.get(std_col)
                default_idx = options.index(default) if default in options else 0
                selected = st.selectbox(std_col, options, index=default_idx, key=f"map_{std_col}")
                mapping[std_col] = None if selected == "사용 안 함" else selected

        st.caption("날짜·숫자 형식은 기본 자동 변환 규칙을 우선 적용합니다. 변환 실패 행은 검증 결과에서 확인할 수 있습니다.")

        preview_std, validation_messages, clean_upload, disabled = standardize_upload_df(raw_upload, mapping)

        st.markdown("#### 검증 결과")
        for level, msg in validation_messages:
            if level == "success":
                st.success(msg)
            elif level == "warning":
                st.warning(msg)
            else:
                st.error(msg)

        st.markdown("#### 최종 매핑 표")
        mapping_table = pd.DataFrame(
            [{"표준 컬럼": k, "매핑된 원본 컬럼": v if v else "-", "필수 여부": "필수" if k in ["date", "close"] else "권장/선택"} for k, v in mapping.items()]
        )
        st.dataframe(mapping_table, use_container_width=True, hide_index=True)

        st.markdown("#### 전처리 미리보기")
        if not preview_std.empty:
            preview_cols = [c for c in ["date_raw", "date", "close_raw", "close", "ticker", "indicator_name"] if c in preview_std.columns]
            st.dataframe(preview_std[preview_cols].head(20), use_container_width=True, hide_index=True)

        st.markdown("#### 분석 활성화 상태")
        capability_cards = build_analysis_capability_cards(clean_upload, disabled)
        cap_cols = st.columns(3)
        for idx, (title, active, desc) in enumerate(capability_cards):
            with cap_cols[idx % 3]:
                render_html_card(title, "활성화" if active else "비활성화", desc, "good" if active else "muted")

        if disabled:
            st.markdown("#### 비활성화 사유")
            for msg in disabled:
                st.warning(msg)

        can_analyze = not any(level == "error" for level, _ in validation_messages) and not clean_upload.empty

        # 샘플 데이터는 체험 흐름을 위해 자동 분석 상태로 저장
        if can_analyze and st.session_state.analysis_mode == "specific" and st.session_state.upload_source == "sample":
            analysis = analyze_uploaded_market(clean_upload)
            st.session_state.uploaded_analysis = analysis
            st.session_state.uploaded_clean_df = clean_upload
            st.session_state.upload_validation = validation_messages
            st.success(
                "샘플 데이터 분석이 자동으로 완료되었습니다. 비교 분석 탭에서 글로벌 시장 흐름과의 비교를 확인할 수 있습니다."
            )

        # 사용자 CSV는 명시적으로 분석 실행 버튼을 눌렀을 때 저장
        elif st.button("사용자 지정 시장 분석 실행", disabled=not can_analyze, use_container_width=True):
            analysis = analyze_uploaded_market(clean_upload)
            st.session_state.uploaded_analysis = analysis
            st.session_state.uploaded_clean_df = clean_upload
            st.session_state.upload_validation = validation_messages
            st.success(
                "사용자 지정 시장 데이터 분석이 완료되었습니다. 비교 분석 탭에서 글로벌 시장 흐름과의 비교를 확인할 수 있습니다."
            )

        if not clean_upload.empty:
            st.markdown("#### 사용자 지정 시장 분석 결과")
            analysis_preview = analyze_uploaded_market(clean_upload)
            available_windows = get_available_windows(clean_upload)
            default_idx = available_windows.index(20) if 20 in available_windows else 0
            up_window = st.selectbox("분석 기간 선택", available_windows, index=default_idx, key="upload_return_window")

            market_ret = analysis_preview.get(f"market_return_{up_window}d", np.nan)
            mdesc = f"{analysis_preview.get('market_name', '-')}은 {up_window}일 기준 {safe_pct(market_ret)}입니다."
            render_html_card("시장 대표 흐름", direction_label(market_ret), mdesc, "warn" if direction_label(market_ret) == "약세" else "good" if direction_label(market_ret) == "강세" else "default")

            card_cols = st.columns(2)
            group_names = {"sector": "섹터 반응", "theme": "테마 반응", "style": "스타일 반응"}
            for idx, group_col in enumerate(["sector", "theme", "style"]):
                summary = group_reaction_summary(analysis_preview, group_col, up_window)
                with card_cols[idx % 2]:
                    if summary:
                        keyword = infer_internal_keyword(group_col, summary)
                        desc = (
                            f"상위: {group_name(summary['top_name'])} {safe_pct(summary['top_return'])}<br>"
                            f"하위: {group_name(summary['bottom_name'])} {safe_pct(summary['bottom_return'])}<br>"
                            f"대표지표 대비: {pp(summary['top_relative'])}"
                        )
                        render_html_card(
                            group_names[group_col],
                            keyword,
                            desc,
                            card_kind_from_keyword(keyword, summary.get("top_relative")),
                        )
                    else:
                        render_html_card(group_names[group_col], "비활성화", f"{group_col} 정보 또는 {up_window}일 수익률이 부족합니다.", "muted")

            for msg in analysis_preview.get("insights", []):
                st.info(msg)

            up_line = build_normalized_line(clean_upload, "사용자 지정 시장 데이터 흐름")
            if up_line:
                st.plotly_chart(up_line, use_container_width=True)

            up_latest = latest_by_ticker(clean_upload)
            up_bar = build_return_bar(up_latest.rename(columns={"indicator_name": "asset_name", "analysis_group": "asset_group"}), up_window, f"사용자 지정 시장 데이터 {up_window}일 수익률")
            if up_bar:
                st.plotly_chart(up_bar, use_container_width=True)

            for group_col, title in [("sector", "섹터별 수익률"), ("theme", "테마별 수익률"), ("style", "스타일별 수익률")]:
                summary = group_reaction_summary(analysis_preview, group_col, up_window)
                fig = build_group_bar(summary, group_col, up_window, f"{title} · {up_window}일 기준")
                if fig:
                    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# Tab 4: Comparison
# =========================================================

with tabs[3]:
    st.subheader("비교 분석")
    st.markdown("#### 글로벌 흐름과 사용자 지정 시장 반응 비교")
    st.caption("글로벌 시장 분류와 사용자 지정 시장 대표 지표를 기준으로 동조·상반·상대 강도·내부 반응을 함께 확인합니다.")

    if st.session_state.analysis_mode != "specific":
        st.info("현재는 글로벌 시장 흐름 모드입니다. 비교 분석은 시장 요약 탭에서 '사용자 지정 시장 분석'을 선택한 뒤 사용할 수 있습니다.")
        uploaded_analysis = None
    elif st.session_state.upload_source == "upload" and st.session_state.get("uploaded_clean_df", pd.DataFrame()).empty:
        st.info("내 CSV 업로드 분석을 선택했습니다. 사용자 지정 시장 데이터 분석 탭에서 CSV 파일을 업로드하고 분석을 실행하면 비교 분석이 활성화됩니다.")
        uploaded_analysis = None
    else:
        uploaded_analysis = st.session_state.get("uploaded_analysis")
        if uploaded_analysis is None and not st.session_state.get("uploaded_clean_df", pd.DataFrame()).empty:
            uploaded_analysis = analyze_uploaded_market(st.session_state.uploaded_clean_df)

    if not uploaded_analysis:
        if st.session_state.analysis_mode == "specific" and st.session_state.upload_source == "sample":
            st.info("샘플 데이터 분석이 완료되면 글로벌 시장 분류와 사용자 지정 시장 반응을 비교할 수 있습니다. 사용자 지정 시장 데이터 분석 탭에서 샘플 데이터 로드 상태를 확인하세요.")
    else:
        comparison = compare_global_uploaded(regime_result, uploaded_analysis)

        st.markdown("#### 비교 요약")
        c1, c2, c3 = st.columns(3)
        with c1:
            global_desc = REGIME_DESCRIPTION.get(comparison["global_regime"], "")
            aux_text = auxiliary_signal_summary(regime_result)
            if aux_text != "보조 신호 없음":
                global_desc = f"{global_desc}<br>보조 신호: {aux_text}"
            render_html_card("글로벌 시장 분류", regime_name(comparison["global_regime"]), global_desc, "warn" if comparison["global_regime"] in ["Risk-off", "Dollar Stress", "Rate Pressure"] else "default")
        with c2:
            direction_kind = "warn" if ("하락" in comparison["market_direction"] or "약세" in comparison["market_direction"]) else "good" if ("상승" in comparison["market_direction"] or "강세" in comparison["market_direction"]) else "default"
            render_html_card("사용자 지정 시장 방향성", comparison["market_direction"], "사용자 지정 시장 대표 지표 기준으로 산출했습니다.", direction_kind)
        with c3:
            label_value = label_name(comparison["labels"][0])
            render_html_card("비교 결론", label_value, "글로벌 흐름과 사용자 지정 시장 반응을 함께 해석한 결과입니다.", card_kind_from_keyword(label_value))

        st.markdown("#### 글로벌 대표지수 대비 상대 강도")
        st.caption("상대 강도는 사용자 지정 시장 대표 지표 수익률에서 S&P 500 수익률을 차감해 계산합니다. 양수는 글로벌 대표지수 대비 견조, 음수는 상대 약세를 의미합니다.")
        spx_returns = {w: get_latest_value(regime_result["latest"], "SPX", f"return_{w}d") for w in RETURN_WINDOWS}
        rel_rows = []
        for w in RETURN_WINDOWS:
            local_ret = uploaded_analysis.get(f"market_return_{w}d", np.nan)
            global_ret = spx_returns.get(w, np.nan)
            if not pd.isna(local_ret) and not pd.isna(global_ret):
                rel_rows.append({
                    "기간": f"{w}일",
                    "사용자 지정 시장 수익률(%)": round(local_ret * 100, 2),
                    "S&P 500 수익률(%)": round(global_ret * 100, 2),
                    "상대 강도(%p)": round((local_ret - global_ret) * 100, 2),
                })
        if rel_rows:
            rel_df = pd.DataFrame(rel_rows)
            st.dataframe(rel_df, use_container_width=True, hide_index=True)
            rel_fig = px.bar(rel_df, x="기간", y="상대 강도(%p)", title="글로벌 대표지수 대비 상대 강도")
            st.plotly_chart(rel_fig, use_container_width=True)
        else:
            st.info("상대 강도를 계산할 수 있는 공통 기간 지표가 부족합니다.")

        st.markdown("#### 비교 해석")

        label_help = {
            "risk_off_transmission": "글로벌 약세·위험회피 흐름이 사용자 지정 시장에도 반영된 상태입니다.",
            "risk_on_participation": "글로벌 강세 흐름에 사용자 지정 시장도 함께 참여한 상태입니다.",
            "rate_sensitive_growth_pressure": "금리 부담이 성장·기술 성격의 시장에 부담으로 작용한 상태입니다.",
            "dollar_stress_sensitivity": "달러 강세 부담이 사용자 지정 시장 약세와 연결된 상태입니다.",
            "market_resilience": "글로벌 약세에도 사용자 지정 시장이 상대적으로 견조한 상태입니다.",
            "internal_dispersion": "사용자 지정 시장 내부에서 섹터·테마별 차별화가 큰 상태입니다.",
            "market_divergence": "글로벌 흐름과 사용자 지정 시장 반응이 서로 다르게 나타난 상태입니다.",
        }

        label_cols = st.columns(3)
        for idx, label in enumerate(comparison["labels"]):
            with label_cols[idx % 3]:
                st.info(f"**{label_name(label)}**\n\n{label_help.get(label, '비교 분석에서 확인된 주요 해석입니다.')}")

        st.markdown("#### 비교 인사이트")
        for msg in comparison["summary"]:
            st.info(msg)

        st.markdown("#### 사용자 지정 시장 내부 반응")
        u_windows = get_available_windows(st.session_state.uploaded_clean_df)
        u_default = u_windows.index(20) if 20 in u_windows else 0
        u_window = st.selectbox("내부 반응 기준 기간", u_windows, index=u_default, key="comparison_window")

        st.caption("사용자 지정 시장 안에서 어떤 그룹이 상대적으로 강하거나 약했는지 요약합니다. 이는 매수·매도 판단이 아니라 내부 반응의 차이를 보여주는 지표입니다.")

        reaction_cols = st.columns(3)
        for idx, (group_col, title) in enumerate([("sector", "섹터 반응"), ("theme", "테마 반응"), ("style", "스타일 반응")]):
            summary = group_reaction_summary(uploaded_analysis, group_col, u_window)
            with reaction_cols[idx % 3]:
                if summary:
                    keyword = infer_comparison_keyword(regime_result["global_regime"], uploaded_analysis, group_col, summary, u_window)
                    desc = (
                        f"상위: {group_name(summary['top_name'])} {safe_pct(summary['top_return'])}<br>"
                        f"하위: {group_name(summary['bottom_name'])} {safe_pct(summary['bottom_return'])}<br>"
                        f"대표지표 대비: {pp(summary['top_relative'])}"
                    )
                    render_html_card(title, keyword, desc, card_kind_from_keyword(keyword, summary.get("top_relative")))
                else:
                    render_html_card(title, "비활성화", f"{group_col} 기준 비교에 필요한 데이터가 부족합니다.", "muted")


# =========================================================
# Tab 5: Rules
# =========================================================

with tabs[4]:
    st.subheader("규칙 확인")
    st.caption("대시보드가 어떤 조건과 규칙을 기반으로 시장을 분류하고 비교했는지 확인하는 영역입니다.")

    st.markdown("#### 현재 적용된 글로벌 시장 분류")
    st.write(f"대표 분류: **{regime_name(regime_result['global_regime'])}**")
    st.write(f"대표 분류 근거: **{regime_support_counts(regime_result)[1]}개 조건 중 {regime_support_counts(regime_result)[0]}개 충족**")
    st.write(f"보조 신호: **{auxiliary_signal_summary(regime_result)}**")
    st.write(f"데이터 충족: **주요 지표 {regime_support_counts(regime_result)[3]}개 중 {regime_support_counts(regime_result)[2]}개 계산 가능**")

    st.markdown("#### 대표 분류 후보 조건 충족률")
    primary_scores = [
        {"분류": regime_name(k), "조건 충족률(%)": None if pd.isna(regime_result["scores"].get(k)) else round(regime_result["scores"].get(k) * 100, 1)}
        for k in regime_result.get("primary_regimes", ["Risk-on", "Risk-off", "Rate Pressure", "Dollar Stress"])
    ]
    st.dataframe(pd.DataFrame(primary_scores), use_container_width=True, hide_index=True)

    st.markdown("#### 보조 신호 조건 충족률")
    aux_score = regime_result["scores"].get("Volatility Expansion", np.nan)
    aux_table = pd.DataFrame([{
        "보조 신호": regime_name("Volatility Expansion"),
        "조건 충족률(%)": None if pd.isna(aux_score) else round(aux_score * 100, 1)
    }])
    st.dataframe(aux_table, use_container_width=True, hide_index=True)

    with st.expander("전체 조건 상세 보기"):
        for regime, rows in regime_result["condition_tables"].items():
            st.markdown(f"##### {regime_name(regime)}")
            if rows:
                st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.markdown("#### 출력 제한")
    st.warning("본 대시보드는 투자 데이터를 기반으로 시장 상태와 주요 신호를 요약하는 분석 도구입니다. 출력 결과는 투자 추천, 매수·매도 판단, 목표가 예측을 의미하지 않습니다.")

    if st.session_state.get("uploaded_clean_df", pd.DataFrame()).empty:
        st.info("사용자 지정 시장 분석 결과가 없어 사용자 지정 시장 데이터 관련 규칙 확인 항목은 표시하지 않습니다.")
    else:
        st.markdown("#### 사용자 지정 시장 데이터 검증 요약")
        for level, msg in st.session_state.get("upload_validation", []):
            st.write(f"- {msg}")



import math
import streamlit as st

# ------------------------
# Page config & theme
# ------------------------
st.set_page_config(
    page_title="Methbag Kalkulator",
    page_icon="🧪",
    layout="centered"
)

# Custom CSS to prettify
st.markdown(
    """
    <style>
    html, body, [class*="css"]  {
        font-size: 1.18em; /* gjør all tekst ~18 % større */
    }

    .app-header {
        font-size: 2.3rem;   /* opp fra 2rem */
        font-weight: 800;
        margin-bottom: 0.25rem;
    }

    .app-sub {
        color: rgba(80, 85, 95, 0.9);
        margin-bottom: 1rem;
        font-size: 1.15rem;  /* var implicit ~1rem, økt ca 15 % */
    }

    .card {
        padding: 0.7rem 1rem;  /* ørlite mer luft */
        border-radius: 16px;
        border: 1px solid rgba(0,0,0,0.06);
        background: rgba(250, 250, 250, 0.9);
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    .input-hint {
        font-size: 1.05rem;      /* økt fra 0.9rem */
        color: rgba(80, 85, 95, 0.9);
    }

    .receipt {
        padding: 0.7rem 1rem;
        border-radius: 16px;
        background: #ffffff;
        border: 1px dashed rgba(0,0,0,0.15);
        font-size: 1.05rem;      /* gjør kvitteringstekst litt større */
    }

    .accent {
        background: linear-gradient(90deg, #FFF4D9 0%, #FFE8B5 100%);
        border: 1px solid #FFD27A;
    }

    .success {
        background: #F1FFF1;
        border: 1px solid #B7E4C7;
    }

    .error {
        background: #FFF2F2;
        border: 1px solid #FFB3B3;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------
# Constants (with optional override in sidebar)
# ------------------------
st.markdown('<div class="app-header">🥐 Methbag Kalkulator</div>', unsafe_allow_html=True)
st.markdown('<div class="app-sub">Regn ut pris ut fra antall – eller hvor mange Methbags du får for penger i NOK / Skitne.</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Innstillinger")
    st.caption("Standardpris per Methbag: 500 NOK eller 600 Skitne")
    allow_override = st.toggle("Endre priser manuelt", value=False)
    if allow_override:
        PRICE_NOK = st.number_input("Pris per Methbag (NOK)", min_value=1, step=1, value=500)
        PRICE_Skitne = st.number_input("Pris per Methbag (Skitne)", min_value=1, step=1, value=600)
    else:
        PRICE_NOK = 500
        PRICE_Skitne = 600
    st.divider()
    st.caption("Tips: Bruk Tab-ene under for å velge hva du vil beregne.")

# ------------------------
# Tabs for the two main flows
# ------------------------
tab_price, tab_count = st.tabs(["💰 Pris fra antall", "🥯 Antall fra penger"])

with tab_price:
    st.markdown('<div class="card accent">', unsafe_allow_html=True)
    st.subheader("Pris ut fra antall")
    st.markdown('<div class="input-hint">Skriv inn antall Methbags. Appen regner pris i både NOK og Skitne.</div>', unsafe_allow_html=True)

    cols = st.columns([1,1])
    with cols[0]:
        count = st.number_input("Antall Methbags", min_value=0, step=1, value=0, key="count_price")
    with cols[1]:
        st.write("")

    total_NOK = count * PRICE_NOK
    total_Skitne = count * PRICE_Skitne

    st.markdown('</div>', unsafe_allow_html=True)

    # Receipt-style summary
    st.markdown('<div class="receipt">', unsafe_allow_html=True)
    st.markdown("### 🧾 Kvittering")
    st.write(f"**Antall:** {int(count)} stk")
    colA, colB = st.columns(2)
    with colA:
        st.metric("Total NOK", f"{int(total_NOK):,} NOK".replace(",", " "))
    with colB:
        st.metric("Total Skitne", f"{int(total_Skitne):,} Skitne".replace(",", " "))
    st.markdown('</div>', unsafe_allow_html=True)

with tab_count:
    st.markdown('<div class="card accent">', unsafe_allow_html=True)
    st.subheader("Antall fra penger")
    st.markdown('<div class="input-hint">Skriv inn hvor mye kunden har i NOK og/eller Skitne. Vi regner helt antall Methbags (avrundes ned).</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        money_NOK = st.number_input("Sum penger (NOK)", min_value=0, step=100, value=0, key="NOK_money")
    with col2:
        money_Skitne = st.number_input("Sum penger (Skitne)", min_value=0, step=100, value=0, key="Skitne_money")

    # Individual counts
    count_NOK = math.floor(money_NOK / PRICE_NOK) if PRICE_NOK > 0 else 0
    count_Skitne = math.floor(money_Skitne / PRICE_Skitne) if PRICE_Skitne > 0 else 0
    # Combined total across currencies
    total_count = count_NOK + count_Skitne

    st.markdown('</div>', unsafe_allow_html=True)

    # Receipt-style summary
    st.markdown('<div class="receipt">', unsafe_allow_html=True)
    st.markdown("### 🧾 Oppsummering")
    cols_top = st.columns(3)
    with cols_top[0]:
        st.metric("Fra NOK", f"{int(count_NOK)} stk")
        st.caption(f"({int(money_NOK):,} NOK → {int(count_NOK)} × {PRICE_NOK} NOK)".replace(",", " "))
    with cols_top[1]:
        st.metric("Fra Skitne", f"{int(count_Skitne)} stk")
        st.caption(f"({int(money_Skitne):,} Skitne → {int(count_Skitne)} × {PRICE_Skitne} Skitne)".replace(",", " "))
    with cols_top[2]:
        st.metric("Totalt", f"{int(total_count)} stk")

    # Friendly note if partial money remains
    reste_NOK = money_NOK - count_NOK * PRICE_NOK
    reste_Skitne = money_Skitne - count_Skitne * PRICE_Skitne
    if reste_NOK or reste_Skitne:
        st.info(f"Ubrukte penger: {int(reste_NOK):,} NOK og {int(reste_Skitne):,} Skitne.".replace(",", " "))

    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.caption("Laget med ❤️ i Streamlit. Tips: Endre priser i sidepanelet om du trenger det.")

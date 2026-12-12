import streamlit as st

st.set_page_config(
    page_title="Forest Cover Type Classifier — Field Catalog",
    page_icon="🌲",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Theme (light, topographic-survey palette — matches the HTML showcase)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

    :root{
        --bg: #F2F5EE;
        --surface: #FFFFFF;
        --surface-alt: #E7EEE1;
        --ink: #1C2A20;
        --ink-soft: #55665A;
        --ink-faint: #8A9A8D;
        --forest: #2E5233;
        --forest-deep: #1B3320;
        --gold: #B6893F;
        --gold-soft: #E7D2A9;
        --line: #D7DFCF;
        --line-strong: #B9C6AF;
    }

    html, body, [class*="css"]  { font-family: 'Inter', sans-serif; }
    .stApp { background: var(--bg); color: var(--ink); }

    h1, h2, h3 { font-family: 'Fraunces', serif !important; color: var(--forest-deep) !important; }

    .eyebrow{
        font-family: 'IBM Plex Mono', monospace;
        font-size: 12px;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: var(--gold);
        font-weight: 600;
    }

    .lede{ color: var(--ink-soft); font-size: 16px; line-height: 1.6; max-width: 640px; }

    .badge-pretrained{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        margin-top: 18px;
        padding: 8px 16px;
        background: var(--surface);
        border: 1px solid var(--line-strong);
        border-radius: 999px;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 12px;
        color: var(--forest-deep);
    }
    .dot{ width: 7px; height: 7px; border-radius: 50%; background: var(--forest); display:inline-block; }

    .card{
        background: var(--surface);
        border: 1px solid var(--line-strong);
        border-radius: 8px;
        padding: 20px 22px;
        height: 100%;
    }
    .card.selected{ background: var(--forest-deep); color: #fff; }
    .card.selected .tag, .card.selected .metric-l { color: var(--gold-soft) !important; }
    .card.selected h3 { color: #fff !important; }

    .tag{
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--ink-faint);
    }

    .metric-row{ display:flex; gap: 26px; margin-top: 14px; }
    .metric-n{ font-family: 'IBM Plex Mono', monospace; font-size: 22px; font-weight: 600; }
    .metric-l{ font-family: 'IBM Plex Mono', monospace; font-size: 10px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--ink-faint); }

    .idx{ font-family: 'IBM Plex Mono', monospace; font-size: 11px; color: var(--gold); letter-spacing: 0.08em; }
    .common{ font-family: 'Fraunces', serif; font-size: 20px; color: var(--forest-deep); margin-top: 6px; }
    .habitat{ font-size: 13px; color: var(--ink-soft); margin-top: 4px; line-height: 1.5; }

    .stack span{
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        padding: 6px 11px;
        border: 1px solid var(--line-strong);
        border-radius: 999px;
        color: var(--ink-soft);
        background: var(--surface);
        margin-right: 8px;
    }

    .footnote{ font-family: 'IBM Plex Mono', monospace; font-size: 11.5px; color: var(--ink-faint); margin-top: 24px; }

    div[data-testid="stExpander"]{
        background: var(--surface);
        border: 1px solid var(--line-strong);
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Data — real figures pulled from the notebook, nothing simulated
# ---------------------------------------------------------------------------
MODELS = [
    {"name": "Neural Network", "tag": "Sequential · Keras", "acc": 77.95, "f1": 78.50, "selected": False},
    {"name": "Random Forest", "tag": "Ensemble · scikit-learn", "acc": 90.08, "f1": 90.31, "selected": True},
    {"name": "XGBoost", "tag": "Gradient Boosted · XGBoost", "acc": 79.49, "f1": 80.14, "selected": False},
]

SPECIES = [
    {"idx": "01", "cls": 0, "name": "Spruce / Fir", "habitat": "Cool, high-elevation stands across the northern slopes.",
     "precision": 0.91, "recall": 0.90, "f1": 0.91, "support": 42368},
    {"idx": "02", "cls": 1, "name": "Lodgepole Pine", "habitat": "The forest's most common stand — thrives after fire disturbance.",
     "precision": 0.93, "recall": 0.89, "f1": 0.91, "support": 56661},
    {"idx": "03", "cls": 2, "name": "Ponderosa Pine", "habitat": "Lower, drier elevations with open, park-like stands.",
     "precision": 0.90, "recall": 0.93, "f1": 0.92, "support": 7151},
    {"idx": "04", "cls": 3, "name": "Cottonwood / Willow", "habitat": "Rare riparian pockets along valley bottoms and streams.",
     "precision": 0.82, "recall": 0.91, "f1": 0.86, "support": 549},
    {"idx": "05", "cls": 4, "name": "Aspen", "habitat": "Scattered mid-elevation groves, often on disturbed ground.",
     "precision": 0.48, "recall": 0.95, "f1": 0.64, "support": 1899},
    {"idx": "06", "cls": 5, "name": "Douglas-fir", "habitat": "Mixed mid-elevation slopes, shade-tolerant and long-lived.",
     "precision": 0.76, "recall": 0.93, "f1": 0.84, "support": 3473},
    {"idx": "07", "cls": 6, "name": "Krummholz", "habitat": "Wind-stunted growth right at the treeline.",
     "precision": 0.89, "recall": 0.98, "f1": 0.93, "support": 4102},
]

PIPELINE = [
    ("01", "Survey & clean", "581k rows, 54 terrain and soil features. No nulls, no duplicates — checked before anything else."),
    ("02", "Balance classes", "SMOTE oversampling on the training split only, so rare types like Cottonwood/Willow get a fair hearing."),
    ("03", "Scale & fit", "Standardized features feed a grid-searched Random Forest — tuned across depth, split size and tree count."),
    ("04", "Score & ship", "Evaluated against an untouched 20% test set, then the winning pipeline — scaler included — is saved whole."),
]

# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------
st.markdown('<span class="eyebrow">USGS Cartographic Survey · 30×30m Cells · 581,012 Observations</span>', unsafe_allow_html=True)
st.markdown("# A field catalog for seven tree cover types")
st.markdown(
    '<p class="lede">Elevation, slope, hillshade and soil composition, read by a Random Forest '
    'classifier trained on the full Roosevelt National Forest survey. No inputs to fill in — this is '
    "the model's own reading of seven representative terrain profiles.</p>",
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="badge-pretrained"><span class="dot"></span> Pretrained &amp; loaded — nothing to configure below</div>',
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
c1.metric("Deployed model", "Random Forest")
c2.metric("Test accuracy", "90.08%")
c3.metric("Weighted F1", "90.31%")

st.write("")
st.write("")

# ---------------------------------------------------------------------------
# Model bake-off
# ---------------------------------------------------------------------------
st.markdown('<span class="eyebrow">Model bake-off</span>', unsafe_allow_html=True)
st.markdown("## Three architectures, one survey")
st.markdown(
    '<p class="lede">A Neural Network, Random Forest and XGBoost were each trained on SMOTE-balanced '
    "terrain data and scored against a held-out 20% test split.</p>",
    unsafe_allow_html=True,
)

cols = st.columns(3)
for col, m in zip(cols, MODELS):
    cls = "card selected" if m["selected"] else "card"
    flag = '<div style="text-align:right;font-family:\'IBM Plex Mono\',monospace;font-size:10px;color:var(--gold-soft);">DEPLOYED</div>' if m["selected"] else ""
    col.markdown(
        f"""
        <div class="{cls}">
            {flag}
            <span class="tag">{m['tag']}</span>
            <h3>{m['name']}</h3>
            <div class="metric-row">
                <div><div class="metric-n">{m['acc']:.2f}%</div><div class="metric-l">Accuracy</div></div>
                <div><div class="metric-n">{m['f1']:.2f}%</div><div class="metric-l">F1 weighted</div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.write("")

# ---------------------------------------------------------------------------
# Species catalog — expanders stand in for the click-to-reveal cards
# ---------------------------------------------------------------------------
st.markdown('<span class="eyebrow">The seven cover types</span>', unsafe_allow_html=True)
st.markdown("## Open a specimen to read its score")
st.markdown(
    '<p class="lede">Each entry is one of the survey\'s seven cover-type classes. Opening it reveals '
    "how the deployed Random Forest actually performed on that class across the test set.</p>",
    unsafe_allow_html=True,
)

grid_cols = st.columns(2)
for i, s in enumerate(SPECIES):
    col = grid_cols[i % 2]
    with col:
        with st.expander(f"SPECIMEN {s['idx']} · {s['name']}"):
            st.markdown(
                f"""
                <span class="idx">CLASS {s['cls']}</span>
                <div class="habitat">{s['habitat']}</div>
                """,
                unsafe_allow_html=True,
            )
            m1, m2, m3 = st.columns(3)
            m1.metric("Precision", f"{s['precision']*100:.0f}%")
            m2.metric("Recall", f"{s['recall']*100:.0f}%")
            m3.metric("F1-score", f"{s['f1']*100:.0f}%")
            st.progress(s["f1"])
            st.caption(f"Test samples: {s['support']:,}")

st.markdown(
    '<p class="footnote">Precision / recall / F1 above are real test-set figures for the deployed '
    "Random Forest, not live inference — this catalog ships pretrained, with no field to enter your "
    "own coordinates.</p>",
    unsafe_allow_html=True,
)

st.write("")
st.write("")

# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------
st.markdown('<span class="eyebrow">How the reading was taken</span>', unsafe_allow_html=True)
st.markdown("## From raw survey rows to a deployed pipeline")

cols = st.columns(4)
for col, (num, title, desc) in zip(cols, PIPELINE):
    col.markdown(
        f"""
        <div style="border-top:2px solid var(--forest); padding-top:14px;">
            <div class="idx">{num}</div>
            <h3 style="font-size:17px; margin-top:6px;">{title}</h3>
            <div class="habitat">{desc}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.divider()

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="stack">
        <span>scikit-learn</span>
        <span>imbalanced-learn · SMOTE</span>
        <span>XGBoost</span>
        <span>TensorFlow / Keras</span>
        <span>pandas</span>
        <span>Streamlit</span>
    </div>
    <p class="footnote">Forest Cover Type dataset, UCI / USGS. Built as a portfolio piece —
    add your repository link and headshot before sharing.</p>
    """,
    unsafe_allow_html=True,
)

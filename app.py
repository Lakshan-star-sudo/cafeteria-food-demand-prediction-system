import streamlit as st
import pandas as pd
import joblib
import math
from pathlib import Path
import plotly.express as px

# ============================================================
# PAGE SETUP
# ============================================================

st.set_page_config(
    page_title="Smart Cafeteria Demand Forecasting",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# STYLE
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #f6f8fc 0%, #eef2f9 100%);
}

.block-container {
    padding-top: 1.1rem;
    padding-bottom: 2rem;
    padding-left: 1.2rem;
    padding-right: 1.2rem;
    max-width: 100%;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a2e 0%, #1b2b4a 100%);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #f1f5f9 !important;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div,
[data-testid="stSidebar"] input {
    background-color: #24365a !important;
    border-radius: 10px !important;
    border: 1px solid #34486f !important;
    color: #f1f5f9 !important;
}

[data-testid="stSidebar"] button[kind="primary"] {
    background: linear-gradient(135deg, #ff8a3d, #ff5f6d) !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 0.7rem 0 !important;
    box-shadow: 0 6px 16px rgba(255, 95, 109, 0.35);
    transition: transform 0.15s ease;
}

[data-testid="stSidebar"] button[kind="primary"]:hover {
    transform: translateY(-2px);
}

/* ---------- METRICS ---------- */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e7ecf5;
    border-radius: 18px;
    padding: 20px 18px;
    box-shadow: 0 4px 18px rgba(15, 23, 42, 0.06);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.09);
}

[data-testid="stMetricLabel"] {
    font-weight: 600;
    color: #64748b;
}

[data-testid="stMetricValue"] {
    font-weight: 800;
    color: #14213d;
}

/* ---------- CONTAINERS / CARDS ---------- */

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 18px !important;
    box-shadow: 0 3px 14px rgba(15, 23, 42, 0.05);
    background: white;
}

/* ---------- DATAFRAMES ---------- */

div[data-testid="stDataFrame"] {
    border: 1px solid #e7ecf5;
    border-radius: 14px;
    overflow: hidden;
}

/* ---------- TABS ---------- */

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #eef2f9;
    padding: 6px;
    border-radius: 14px;
}

.stTabs [data-baseweb="tab"] {
    height: 46px;
    border-radius: 10px;
    padding-left: 18px;
    padding-right: 18px;
    font-weight: 600;
    color: #475569;
}

.stTabs [aria-selected="true"] {
    background: white !important;
    color: #14213d !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
}

/* ---------- HERO ---------- */

.hero {
    padding: 8px 4px 22px 4px;
}

.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #ff8a3d, #ff5f6d);
    color: white;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.hero-title {
    font-family: 'Poppins', sans-serif;
    font-size: 38px;
    font-weight: 800;
    color: #14213d;
    margin: 0;
}

.hero-subtitle {
    color: #64748b;
    font-size: 16px;
    margin-top: 6px;
}

.small-text {
    color: #64748b;
    font-size: 13px;
}

/* ---------- SECTION HEADERS ---------- */

h2, h3 {
    font-family: 'Poppins', sans-serif;
    color: #14213d;
}

/* ---------- ALERT BOXES ---------- */

div[data-testid="stAlert"] {
    border-radius: 14px;
}

/* ---------- FORCE READABLE TEXT IN MAIN CONTENT ----------
   Streamlit's dark base theme makes body/heading text white
   by default. Our main content area uses a light background,
   so text must be forced dark here (sidebar stays untouched,
   it already forces its own white text above). */

section[data-testid="stMain"] h1,
section[data-testid="stMain"] h2,
section[data-testid="stMain"] h3,
section[data-testid="stMain"] h4,
section[data-testid="stMain"] h5,
section[data-testid="stMain"] h6 {
    color: #14213d !important;
}

section[data-testid="stMain"] div[data-testid="stMarkdownContainer"],
section[data-testid="stMain"] div[data-testid="stMarkdownContainer"] p,
section[data-testid="stMain"] div[data-testid="stMarkdownContainer"] li,
section[data-testid="stMain"] div[data-testid="stMarkdownContainer"] strong {
    color: #334155 !important;
}

section[data-testid="stMain"] div[data-testid="stCaptionContainer"],
section[data-testid="stMain"] [data-testid="stCaptionContainer"] p {
    color: #64748b !important;
}

/* Alert boxes (st.info / st.success) keep readable text on their tint */
section[data-testid="stMain"] div[data-testid="stAlert"] p,
section[data-testid="stMain"] div[data-testid="stAlert"] div[data-testid="stMarkdownContainer"] {
    color: inherit !important;
}

/* Hero text stays on its own explicit colors (defined above) even
   though it sits inside stMarkdownContainer */
.hero-title, .hero-title * {
    color: #14213d !important;
}

.hero-subtitle, .hero-subtitle * {
    color: #64748b !important;
}

.hero-badge, .hero-badge * {
    color: #ffffff !important;
}


/* ---------- RESPONSIVE / SCREEN FIT ---------- */

[data-testid="stSidebar"] {
    min-width: 260px !important;
    max-width: 280px !important;
}

.hero-title {
    font-size: clamp(26px, 3vw, 38px) !important;
}

.hero-subtitle {
    font-size: clamp(13px, 1.4vw, 16px) !important;
}

[data-testid="stMetric"] {
    padding: 14px 12px !important;
}

[data-testid="stMetricLabel"] {
    font-size: 12px !important;
}

[data-testid="stMetricValue"] {
    font-size: 24px !important;
}

div[data-testid="stDataFrame"] {
    width: 100% !important;
}

.stTabs [data-baseweb="tab"] {
    padding-left: 12px !important;
    padding-right: 12px !important;
    font-size: 13px !important;
}

@media (max-width: 1200px) {
    .block-container {
        padding-left: 0.8rem !important;
        padding-right: 0.8rem !important;
    }

    [data-testid="stSidebar"] {
        min-width: 240px !important;
        max-width: 250px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 21px !important;
    }

    .stTabs [data-baseweb="tab"] {
        padding-left: 8px !important;
        padding-right: 8px !important;
        font-size: 12px !important;
    }
}

@media (max-width: 900px) {
    [data-testid="stSidebar"] {
        min-width: 220px !important;
        max-width: 230px !important;
    }

    .hero {
        padding-bottom: 12px !important;
    }

    .hero-badge {
        font-size: 10px !important;
    }
}


/* ---------- REMOVE STREAMLIT TOP HEADER ---------- */
[data-testid="stHeader"] {
    display: none !important;
}

header[data-testid="stHeader"] {
    display: none !important;
}

/* Keep content safely inside the viewport */
.block-container {
    padding-top: 1.4rem !important;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD MODEL
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "cafeteria_food_demand_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "cafeteria_food_demand_model.pkl was not found. "
        "Put the model file in the same folder as app.py."
    )
    st.stop()

# ============================================================
# FOOD ITEMS
# ============================================================

main_items = [
    "Rice & Curry",
    "Fried Rice",
    "Noodles",
    "Kottu"
]

short_eat_items = [
    "Egg Roti",
    "Paratha",
    "Chicken Roll",
    "Vegetable Roll",
    "Samosa",
    "Patties",
    "Bun"
]

snack_items = [
    "Murukku",
    "Biscuits",
    "Chips",
    "Toffee / Sweets"
]

beverage_items = [
    "Tea",
    "Coffee",
    "Water",
    "Soft Drink"
]

all_items = (
    main_items
    + short_eat_items
    + snack_items
    + beverage_items
)

# ============================================================
# STOCK CONFIGURATION
# ============================================================

stock_config = {
    "Rice & Curry": ("portions", 1, "portions"),
    "Fried Rice": ("portions", 1, "portions"),
    "Noodles": ("portions", 1, "portions"),
    "Kottu": ("portions", 1, "portions"),

    "Egg Roti": ("pieces", 1, "pieces"),
    "Paratha": ("pieces", 1, "pieces"),
    "Chicken Roll": ("pieces", 1, "pieces"),
    "Vegetable Roll": ("pieces", 1, "pieces"),
    "Samosa": ("pieces", 1, "pieces"),
    "Patties": ("pieces", 1, "pieces"),
    "Bun": ("pieces", 1, "pieces"),

    # Configurable assumption:
    # approximately 20 servings from one container/bottle
    "Murukku": ("servings", 20, "containers"),

    "Biscuits": ("packets", 1, "packets"),
    "Chips": ("packets", 1, "packets"),
    "Toffee / Sweets": ("pieces", 1, "pieces"),

    "Tea": ("cups", 1, "cups"),
    "Coffee": ("cups", 1, "cups"),
    "Water": ("bottles", 1, "bottles"),
    "Soft Drink": ("bottles", 1, "bottles")
}

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_category(item):
    if item in main_items:
        return "Main Meal"

    if item in short_eat_items:
        return "Short Eat"

    if item in snack_items:
        return "Snack"

    return "Beverage"


def get_defaults(service_time):

    if service_time in [
        "7:30 AM – 9:00 AM",
        "9:00 AM – 11:00 AM"
    ]:
        return 2, 150

    if service_time in [
        "11:00 AM – 1:00 PM",
        "1:00 PM – 2:00 PM"
    ]:
        return 3, 350

    return 2, 200


def convert_stock(item, quantity):

    display_unit, items_per_stock, stock_unit = stock_config[item]

    if items_per_stock == 1:
        return f"{quantity} {display_unit}"

    containers = math.ceil(quantity / items_per_stock)

    return f"{containers} {stock_unit}"


# Survey distribution from the 527 final responses.
# The cafeteria owner does NOT manually choose purchase frequency.
SURVEY_FREQUENCY_COUNTS = {
    "Never": 59,
    "Rarely": 104,
    "Sometimes": 180,
    "Often": 88,
    "Almost every campus day": 96
}

TOTAL_SURVEY_RESPONSES = sum(SURVEY_FREQUENCY_COUNTS.values())

SURVEY_FREQUENCY_WEIGHTS = {
    key: value / TOTAL_SURVEY_RESPONSES
    for key, value in SURVEY_FREQUENCY_COUNTS.items()
}

# Approximate share of campus days on which each frequency group purchases.
# Used only to estimate the number of cafeteria customers from the survey.
FREQUENCY_USAGE_RATES = {
    "Never": 0.00,
    "Rarely": 0.25,
    "Sometimes": 0.50,
    "Often": 0.75,
    "Almost every campus day": 0.95
}

AUTO_USAGE_RATE = sum(
    SURVEY_FREQUENCY_WEIGHTS[freq] * FREQUENCY_USAGE_RATES[freq]
    for freq in SURVEY_FREQUENCY_WEIGHTS
)


def build_prediction_rows(
    campus_day_type,
    purchase_time
):

    # Internal operational defaults.
    # These are hidden from the cafeteria owner.
    campus_days = 4

    items_per_visit, spending_num = get_defaults(
        purchase_time
    )

    unavailable_action = (
        "Choose another item from the same category"
    )

    rows = []

    # For each food item, evaluate the model across every purchase-frequency
    # group and later combine the probabilities using the real survey weights.
    for item in all_items:

        for purchase_frequency, frequency_weight in SURVEY_FREQUENCY_WEIGHTS.items():

            rows.append({
                "Campus_Days": campus_days,
                "Purchase_Frequency": purchase_frequency,
                "Campus_Day_Type": campus_day_type,
                "Purchase_Time": purchase_time,
                "Items_Per_Visit_Num": items_per_visit,
                "Spending_Num": spending_num,
                "Unavailable_Action": unavailable_action,
                "Food_Item": item,
                "Food_Category": get_category(item),
                "Frequency_Weight": frequency_weight
            })

    return (
        pd.DataFrame(rows),
        items_per_visit,
        spending_num
    )


def demand_level(value, category_max):

    if category_max <= 0:
        return "Normal"

    ratio = value / category_max

    if ratio >= 0.80:
        return "High"

    if ratio >= 0.55:
        return "Medium"

    return "Normal"


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero">
    <span class="hero-badge">ML-Powered Forecasting</span>
    <p class="hero-title">🍽️ Smart Cafeteria Demand Forecasting</p>
    <p class="hero-subtitle">
        Plan preparation and inventory with machine-learning based demand predictions
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("## 📋 Today's Forecast")

st.sidebar.caption(
    "Enter today's operating conditions."
)

expected_students = st.sidebar.number_input(
    "Expected Students on Campus",
    min_value=10,
    max_value=2000,
    value=250,
    step=10
)

campus_day_type = st.sidebar.selectbox(
    "Campus Day Type",
    [
        "Normal lecture day",
        "Practical / laboratory day",
        "Assignment / project work day",
        "Examination day",
        "Other academic day"
    ]
)

purchase_time = st.sidebar.selectbox(
    "Service Time",
    [
        "7:30 AM – 9:00 AM",
        "9:00 AM – 11:00 AM",
        "11:00 AM – 1:00 PM",
        "1:00 PM – 2:00 PM",
        "2:00 PM – 3:00 PM",
        "3:00 PM – 4:00 PM"
    ],
    index=2
)

st.sidebar.markdown("---")

predict_button = st.sidebar.button(
    "🔮 Generate Forecast",
    type="primary",
    use_container_width=True
)

st.sidebar.caption(
    "Enter today's operating conditions and generate the forecast."
)

# ============================================================
# INITIAL LANDING PAGE
# ============================================================

if not predict_button:

    with st.container(border=True):

        st.subheader("Plan today's cafeteria operation")

        st.write(
            "Generate preparation and stock recommendations using "
            "expected campus activity and the trained machine learning model."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### 🍛 Meal Planning")
            st.write(
                "Estimate portions required for the main meals."
            )

        with col2:
            st.markdown("### 📦 Inventory Planning")
            st.write(
                "Estimate pieces, packets, bottles and stock requirements."
            )

        with col3:
            st.markdown("### 🤖 ML Forecasting")
            st.write(
                "Use learned student purchasing patterns to estimate item demand."
            )

    st.info(
        "Enter expected students, campus day type and service time in the sidebar, then click "
        "**Generate Forecast**."
    )

    st.stop()

# ============================================================
# CREATE PREDICTION
# ============================================================

prediction_scenarios, avg_items_per_visit, avg_spending = (
    build_prediction_rows(
        campus_day_type,
        purchase_time
    )
)

# Frequency_Weight is used by our aggregation logic, not by the ML pipeline.
model_input = prediction_scenarios.drop(
    columns=["Frequency_Weight"]
)

prediction_scenarios["Predicted_Probability"] = (
    model.predict_proba(model_input)[:, 1]
)

prediction_scenarios["Weighted_Probability"] = (
    prediction_scenarios["Predicted_Probability"]
    * prediction_scenarios["Frequency_Weight"]
)

# One final probability per food item, automatically combining
# all purchase-frequency groups according to the real survey distribution.
prediction_df = (
    prediction_scenarios
    .groupby(
        ["Food_Item", "Food_Category"],
        as_index=False
    )
    .agg(
        Selection_Probability=(
            "Weighted_Probability",
            "sum"
        )
    )
)

# The owner only enters expected attendance.
# The expected cafeteria customer count is estimated automatically.
expected_customers = round(
    expected_students * AUTO_USAGE_RATE
)

# Total purchase capacity for this service period.
total_expected_items = (
    expected_customers
    * avg_items_per_visit
)

# Distribute expected total item count according to
# item-level ML probabilities.
probability_sum = (
    prediction_df["Selection_Probability"].sum()
)

prediction_df["Estimated_Demand"] = (
    prediction_df["Selection_Probability"]
    / probability_sum
    * total_expected_items
).round().astype(int)

prediction_df["Probability_%"] = (
    prediction_df["Selection_Probability"]
    * 100
).round(1)

prediction_df["Recommended_Stock"] = (
    prediction_df.apply(
        lambda row: convert_stock(
            row["Food_Item"],
            row["Estimated_Demand"]
        ),
        axis=1
    )
)

prediction_df = prediction_df.sort_values(
    "Estimated_Demand",
    ascending=False
).reset_index(drop=True)

total_demand = int(
    prediction_df["Estimated_Demand"].sum()
)

category_totals = (
    prediction_df
    .groupby("Food_Category")["Estimated_Demand"]
    .sum()
    .to_dict()
)

main_meal_total = category_totals.get(
    "Main Meal",
    0
)

short_eat_total = category_totals.get(
    "Short Eat",
    0
)

snack_total = category_totals.get(
    "Snack",
    0
)

beverage_total = category_totals.get(
    "Beverage",
    0
)

estimated_revenue = (
    expected_customers
    * avg_spending
)

# ============================================================
# SUMMARY METRICS
# ============================================================

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric(
        "👥 Expected Students",
        f"{expected_students:,}"
    )

with m2:
    st.metric(
        "🧑‍🍳 Customers",
        f"{expected_customers:,}"
    )

with m3:
    st.metric(
        "🍛 Main Meals",
        f"{main_meal_total:,}"
    )

with m4:
    st.metric(
        "🛒 Total Items",
        f"{total_demand:,}"
    )

st.markdown("")

# ============================================================
# TABS
# ============================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "🍽️ Today's Plan",
    "📊 Demand Analytics",
    "📦 Inventory Planning",
    "🤖 Model Performance"
])

# Consistent color palette for charts across the app
CHART_COLORS = [
    "#ff5f6d", "#ff8a3d", "#3d84ff", "#22c1a1",
    "#8b5cf6", "#f59e0b", "#0ea5e9", "#ec4899"
]

# ============================================================
# TAB 1 — TODAY'S PLAN
# ============================================================

with tab1:

    st.success(
        f"Forecast created for **{campus_day_type}**, "
        f"**{purchase_time}**. Approximately "
        f"**{expected_customers} cafeteria customers** are expected."
    )

    # --------------------------------------------------------
    # MAIN MEALS
    # --------------------------------------------------------

    with st.container(border=True):

        st.subheader("🍛 Main Meal Preparation")

        st.caption(
            "Recommended portions to prepare for this service period."
        )

        meals_df = prediction_df[
            prediction_df["Food_Category"] == "Main Meal"
        ][
            [
                "Food_Item",
                "Estimated_Demand",
                "Recommended_Stock"
            ]
        ].copy()

        meals_df.columns = [
            "Meal",
            "Expected Demand",
            "Prepare"
        ]

        meals_df = meals_df.sort_values(
            "Expected Demand",
            ascending=False
        )

        st.dataframe(
            meals_df,
            use_container_width=True,
            hide_index=True,
            height=210,
            column_config={
                "Expected Demand": st.column_config.ProgressColumn(
                    "Expected Demand",
                    min_value=0,
                    max_value=int(meals_df["Expected Demand"].max() or 1),
                    format="%d"
                )
            }
        )

    # --------------------------------------------------------
    # SHORT EATS
    # --------------------------------------------------------

    with st.container(border=True):

        st.subheader("🥟 Short Eats Preparation")

        st.caption(
            "Recommended number of pieces to prepare."
        )

        short_df = prediction_df[
            prediction_df["Food_Category"] == "Short Eat"
        ][
            [
                "Food_Item",
                "Estimated_Demand",
                "Recommended_Stock"
            ]
        ].copy()

        short_df.columns = [
            "Item",
            "Expected Demand",
            "Prepare"
        ]

        short_df = short_df.sort_values(
            "Expected Demand",
            ascending=False
        )

        st.dataframe(
            short_df,
            use_container_width=True,
            hide_index=True,
            height=250,
            column_config={
                "Expected Demand": st.column_config.ProgressColumn(
                    "Expected Demand",
                    min_value=0,
                    max_value=int(short_df["Expected Demand"].max() or 1),
                    format="%d"
                )
            }
        )

    colA, colB = st.columns([1, 1], gap="medium")

    # --------------------------------------------------------
    # BEVERAGES
    # --------------------------------------------------------

    with colA:

        with st.container(border=True):

            st.subheader("☕ Beverage Plan")

            beverage_df = prediction_df[
                prediction_df["Food_Category"] == "Beverage"
            ][
                [
                    "Food_Item",
                    "Estimated_Demand",
                    "Recommended_Stock"
                ]
            ].copy()

            beverage_df.columns = [
                "Beverage",
                "Expected Demand",
                "Prepare / Stock"
            ]

            beverage_df = beverage_df.sort_values(
                "Expected Demand",
                ascending=False
            )

            st.dataframe(
                beverage_df,
                use_container_width=True,
                hide_index=True,
                height=210
            )

    # --------------------------------------------------------
    # SNACKS
    # --------------------------------------------------------

    with colB:

        with st.container(border=True):

            st.subheader("📦 Packaged Stock")

            snack_df = prediction_df[
                prediction_df["Food_Category"] == "Snack"
            ][
                [
                    "Food_Item",
                    "Estimated_Demand",
                    "Recommended_Stock"
                ]
            ].copy()

            snack_df.columns = [
                "Product",
                "Expected Demand",
                "Stock Recommendation"
            ]

            snack_df = snack_df.sort_values(
                "Expected Demand",
                ascending=False
            )

            st.dataframe(
                snack_df,
                use_container_width=True,
                hide_index=True,
                height=210
            )

# ============================================================
# TAB 2 — ANALYTICS
# ============================================================

with tab2:

    st.subheader("Demand Analytics")

    # --------------------------------------------------------
    # CATEGORY METRICS
    # --------------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Main Meals",
        f"{main_meal_total:,} portions"
    )

    c2.metric(
        "Short Eats",
        f"{short_eat_total:,} pieces"
    )

    c3.metric(
        "Snacks",
        f"{snack_total:,} expected units"
    )

    c4.metric(
        "Beverages",
        f"{beverage_total:,} drinks"
    )

    st.markdown("")

    # --------------------------------------------------------
    # CATEGORY DEMAND CHART
    # --------------------------------------------------------

    category_df = pd.DataFrame({
        "Category": [
            "Main Meals",
            "Short Eats",
            "Snacks",
            "Beverages"
        ],
        "Expected Demand": [
            main_meal_total,
            short_eat_total,
            snack_total,
            beverage_total
        ]
    })

    chart1, chart2 = st.columns([1, 1], gap="medium")

    with chart1:

        with st.container(border=True):

            st.markdown("#### Demand Distribution")

            fig = px.pie(
                category_df,
                names="Category",
                values="Expected Demand",
                hole=0.55,
                color_discrete_sequence=CHART_COLORS
            )

            fig.update_traces(
                textinfo="percent+label",
                textfont_size=13
            )

            fig.update_layout(
                height=330,
                margin=dict(
                    l=10,
                    r=10,
                    t=20,
                    b=10
                ),
                legend=dict(orientation="h", y=-0.1)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with chart2:

        with st.container(border=True):

            st.markdown("#### Category Demand Comparison")

            fig = px.bar(
                category_df,
                x="Category",
                y="Expected Demand",
                text="Expected Demand",
                color="Category",
                color_discrete_sequence=CHART_COLORS
            )

            fig.update_traces(
                textposition="outside",
                marker_line_width=0
            )

            fig.update_layout(
                height=330,
                xaxis_title="",
                yaxis_title="Expected units",
                showlegend=False,
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(
                    l=10,
                    r=10,
                    t=20,
                    b=10
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # --------------------------------------------------------
    # MAIN MEAL CHART
    # --------------------------------------------------------

    with st.container(border=True):

        st.markdown("#### 🍛 Main Meal Demand")

        meal_chart = prediction_df[
            prediction_df["Food_Category"] == "Main Meal"
        ].sort_values(
            "Estimated_Demand",
            ascending=False
        )

        fig = px.bar(
            meal_chart,
            x="Food_Item",
            y="Estimated_Demand",
            text="Estimated_Demand",
            color_discrete_sequence=["#ff5f6d"]
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig.update_layout(
            height=320,
            xaxis_title="",
            yaxis_title="Required portions",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------------------------------------
    # SHORT EATS + BEVERAGES
    # --------------------------------------------------------

    ca, cb = st.columns([1, 1], gap="medium")

    with ca:

        with st.container(border=True):

            st.markdown("#### 🥟 Short Eat Demand")

            short_chart = prediction_df[
                prediction_df["Food_Category"] == "Short Eat"
            ].sort_values(
                "Estimated_Demand",
                ascending=True
            )

            fig = px.bar(
                short_chart,
                x="Estimated_Demand",
                y="Food_Item",
                orientation="h",
                text="Estimated_Demand",
                color_discrete_sequence=["#ff8a3d"]
            )

            fig.update_traces(marker_line_width=0)

            fig.update_layout(
                height=360,
                xaxis_title="Pieces",
                yaxis_title="",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with cb:

        with st.container(border=True):

            st.markdown("#### ☕ Beverage Demand")

            beverage_chart = prediction_df[
                prediction_df["Food_Category"] == "Beverage"
            ].sort_values(
                "Estimated_Demand",
                ascending=True
            )

            fig = px.bar(
                beverage_chart,
                x="Estimated_Demand",
                y="Food_Item",
                orientation="h",
                text="Estimated_Demand",
                color_discrete_sequence=["#3d84ff"]
            )

            fig.update_traces(marker_line_width=0)

            fig.update_layout(
                height=360,
                xaxis_title="Expected drinks",
                yaxis_title="",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # --------------------------------------------------------
    # SNACK CHART
    # --------------------------------------------------------

    with st.container(border=True):

        st.markdown("#### 📦 Snack / Packaged Item Demand")

        snack_chart = prediction_df[
            prediction_df["Food_Category"] == "Snack"
        ].sort_values(
            "Estimated_Demand",
            ascending=True
        )

        fig = px.bar(
            snack_chart,
            x="Estimated_Demand",
            y="Food_Item",
            orientation="h",
            text="Estimated_Demand",
            color_discrete_sequence=["#22c1a1"]
        )

        fig.update_traces(marker_line_width=0)

        fig.update_layout(
            height=300,
            xaxis_title="Expected customer demand",
            yaxis_title="",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ============================================================
# TAB 3 — INVENTORY
# ============================================================

with tab3:

    st.subheader("Inventory & Preparation Planning")

    inventory_df = prediction_df[
        [
            "Food_Item",
            "Food_Category",
            "Estimated_Demand",
            "Recommended_Stock"
        ]
    ].copy()

    inventory_df.columns = [
        "Item",
        "Category",
        "Expected Demand",
        "Recommended Preparation / Stock"
    ]

    # Demand status within each category
    statuses = []

    for _, row in prediction_df.iterrows():

        category = row["Food_Category"]

        category_rows = prediction_df[
            prediction_df["Food_Category"] == category
        ]

        category_max = (
            category_rows["Estimated_Demand"].max()
        )

        statuses.append(
            demand_level(
                row["Estimated_Demand"],
                category_max
            )
        )

    inventory_df["Demand Level"] = statuses

    with st.container(border=True):

        st.dataframe(
            inventory_df,
            use_container_width=True,
            hide_index=True,
            height=430,
            column_config={
                "Demand Level": st.column_config.TextColumn(
                    "Demand Level",
                    help="High ≥ 80% of category max · Medium ≥ 55%"
                )
            }
        )

    # --------------------------------------------------------
    # HIGH PRIORITY PREPARATION
    # --------------------------------------------------------

    st.subheader("🔥 Priority Preparation")

    priority_items = inventory_df[
        inventory_df["Demand Level"] == "High"
    ]

    if len(priority_items) > 0:

        cols = st.columns(
            min(4, len(priority_items))
        )

        for index, (_, row) in enumerate(
            priority_items.iterrows()
        ):

            with cols[index % len(cols)]:

                st.metric(
                    row["Item"],
                    row[
                        "Recommended Preparation / Stock"
                    ],
                    "High demand"
                )
    else:
        st.caption("No items are currently flagged as high demand.")

    st.markdown("")

    # --------------------------------------------------------
    # BUSINESS SUMMARY
    # --------------------------------------------------------

    with st.container(border=True):

        st.subheader("Business Summary")

        b1, b2, b3 = st.columns(3)

        b1.metric(
            "Expected Customers",
            f"{expected_customers:,}"
        )

        b2.metric(
            "Total Expected Items",
            f"{total_demand:,}"
        )

        b3.metric(
            "Estimated Revenue",
            f"Rs. {estimated_revenue:,.0f}"
        )

        st.caption(
            "Revenue is an operational estimate based on expected "
            "customers and the typical spending level for the selected "
            "service period."
        )

# ============================================================
# TAB 4 — MODEL PERFORMANCE
# ============================================================

with tab4:

    st.subheader("Machine Learning Model Performance")

    m1, m2 = st.columns([1, 1])

    with m1:

        with st.container(border=True):

            st.markdown("### Final Model")

            st.write(
                "**Tuned Random Forest Classifier**"
            )

            st.write(
                "**Prediction target:** Whether a particular "
                "cafeteria item will be selected."
            )

            st.write(
                "**Training structure:** Student responses were "
                "converted into an item-level dataset."
            )

            st.write(
                "**Validation:** Respondents were kept separated "
                "between training and testing using grouped splitting."
            )

    with m2:

        with st.container(border=True):

            st.markdown("### Final Metrics")

            metrics_df = pd.DataFrame({
                "Metric": [
                    "Accuracy",
                    "Precision",
                    "Recall",
                    "F1 Score",
                    "ROC-AUC"
                ],
                "Score": [
                    0.5770,
                    0.4470,
                    0.6253,
                    0.5213,
                    0.6352
                ]
            })

            st.dataframe(
                metrics_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Score": st.column_config.ProgressColumn(
                        "Score",
                        min_value=0.0,
                        max_value=1.0,
                        format="%.3f"
                    )
                }
            )

    # --------------------------------------------------------
    # BEFORE / AFTER TUNING
    # --------------------------------------------------------

    with st.container(border=True):

        st.markdown(
            "### Before vs After Hyperparameter Tuning"
        )

        tuning_df = pd.DataFrame({
            "Metric": [
                "Accuracy",
                "Precision",
                "Recall",
                "F1 Score",
                "ROC-AUC"
            ],
            "Before Tuning": [
                0.6147,
                0.4762,
                0.4582,
                0.4670,
                0.6331
            ],
            "After Tuning": [
                0.5770,
                0.4470,
                0.6253,
                0.5213,
                0.6352
            ]
        })

        tuning_long = tuning_df.melt(
            id_vars="Metric",
            var_name="Stage",
            value_name="Score"
        )

        fig = px.bar(
            tuning_long,
            x="Metric",
            y="Score",
            color="Stage",
            barmode="group",
            text_auto=".2f",
            color_discrete_sequence=["#94a3b8", "#ff5f6d"]
        )

        fig.update_traces(marker_line_width=0)

        fig.update_layout(
            height=340,
            yaxis_title="Score",
            xaxis_title="",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=1.12, title="")
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.info(
            "Although overall accuracy decreased after tuning, "
            "recall increased substantially and F1 score improved. "
            "This makes the tuned model more useful for identifying "
            "food items that are actually likely to be demanded."
        )

# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "Smart Cafeteria Demand Forecasting System | "
    "Machine Learning Coursework"
)

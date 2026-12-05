import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="News Intelligence",
    page_icon="📰",
    layout="wide"
)

ARTIFACTS = Path(__file__).resolve().parent / "artifacts"


# Läs in modell och data
@st.cache_resource
def load_model():
    return joblib.load(ARTIFACTS / "reader_model.joblib")


@st.cache_data
def load_data():
    readers = pd.read_parquet(ARTIFACTS / "readers.parquet")
    profiles = pd.read_csv(
        ARTIFACTS / "cluster_profiles.csv",
        index_col=0
    )
    return readers, profiles


bundle = load_model()
readers, profiles = load_data()

model = bundle["model"]
scaler_baseline = bundle["scaler_baseline"]
scaler_content = bundle["scaler_content"]
baseline_features = bundle["baseline_features"]
category_columns = bundle["category_columns"]
log_cols = bundle["log_cols"]
segment_names = bundle["segment_names"]


# Svenska kategorinamn
category_names = {
    "clickshare_nyheder": "Nyheter",
    "clickshare_sport": "Sport",
    "clickshare_underholdning": "Underhållning",
    "clickshare_krimi": "Kriminalnyheter",
    "clickshare_ovrigt": "Övrigt"
}


# Affärsrekommendationer per segment
recommendations = {
    0: "Undersök vilka underkategorier som driver intresset och testa mer relevanta innehållsrekommendationer.",
    1: "Testa riktade prenumerationserbjudanden i samband med relevant nyhetsinnehåll.",
    2: "Stärk återkommande besök genom sportbevakning, liverapportering och relevanta sportnyheter.",
    3: "Testa relaterade artiklar och rekommendationer inom underhållning för att öka engagemanget.",
    4: "Erbjud uppföljningar och fördjupningar inom kriminaljournalistik.",
    5: "Prioritera lojalitet, prenumerationsvärde och åtgärder för att behålla engagerade läsare."
}


# Klassificering med tränad modell
def predict_segment(data):
    engagement = data[baseline_features].copy()
    engagement[log_cols] = np.log1p(
        engagement[log_cols]
    )

    engagement_scaled = scaler_baseline.transform(
        engagement
    )

    content_scaled = scaler_content.transform(
        data[category_columns]
    )

    X = pd.DataFrame(
        np.column_stack([
            engagement_scaled,
            content_scaled
        ]),
        columns=baseline_features + category_columns
    )

    return int(model.predict(X)[0])


# Visa resultat
def show_result(reader, segment):

    profile = profiles.loc[segment]

    st.divider()
    st.subheader("Identifierat läsarsegment")
    st.header(segment_names[segment])

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Segmentets storlek",
        f"{int(profile['antal_anvandare']):,}"
    )

    col2.metric(
        "Andel av läsarna",
        f"{profile['andel_anvandare']:.1f} %"
    )

    col3.metric(
        "Prenumerationsgrad i segmentet",
        f"{profile['subscriber_pct']:.1f} %"
    )

    st.subheader("Läsarens engagemang")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Antal klick",
        int(reader["total_clicks"])
    )

    col2.metric(
        "Genomsnittlig lästid",
        f"{reader['avg_read_time']:.1f} s"
    )

    col3.metric(
        "Klick per session",
        f"{reader['clicks_per_session']:.2f}"
    )

    col4.metric(
        "Aktiva dagar",
        int(reader["active_days"])
    )

    st.subheader("Innehållspreferenser")

    comparison = pd.DataFrame({
        "Kategori": [
            category_names.get(c, c)
            for c in category_columns
        ],
        "Läsaren": [
            reader[c] * 100
            for c in category_columns
        ],
        "Segmentets genomsnitt": [
            profile[c]
            for c in category_columns
        ]
    })

    fig = px.bar(
        comparison,
        x="Kategori",
        y=["Läsaren", "Segmentets genomsnitt"],
        barmode="group",
        color_discrete_sequence=[
            "#4472A8",
            "#A8BFD8"
        ],
        labels={
            "value": "Andel klick (%)",
            "variable": ""
        }
    )

    fig.update_layout(
        yaxis_range=[0, 100],
        legend_title_text=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Affärsrekommendation")
    st.info(recommendations[segment])

    st.caption(
        "Rekommendationen är en hypotes baserad på "
        "segmentets egenskaper och bör utvärderas "
        "genom exempelvis A/B-testning."
    )


# Appens gränssnitt
st.title("News Intelligence")

st.markdown(
    "Identifiera läsarsegment och skapa underlag "
    "för mer relevanta innehålls- och "
    "prenumerationsstrategier."
)

tab1, tab2 = st.tabs([
    "Befintlig läsare",
    "Simulera läsare"
])


# Flik 1: Befintlig läsare
with tab1:

    st.subheader("Klassificera en befintlig läsare")

    user_id = st.selectbox(
        "Välj användar-ID",
        readers["user_id"].sort_values().tolist()
    )

    selected_reader = readers.loc[
        readers["user_id"] == user_id
    ].iloc[0]

    segment = predict_segment(
        selected_reader.to_frame().T.astype({
            c: float
            for c in baseline_features + category_columns
        })
    )

    show_result(selected_reader, segment)


# Flik 2: Simulera läsare
with tab2:

    st.subheader("Simulera en ny läsarprofil")

    st.caption(
        "Ange ett hypotetiskt läsbeteende under "
        "en observationsperiod på åtta dagar."
    )

    col1, col2 = st.columns(2)

    with col1:

        total_clicks = st.slider(
            "Antal klick",
            1, 224, 25
        )

        avg_read_time = st.slider(
            "Genomsnittlig lästid (sekunder)",
            1, 1791, 55
        )

    with col2:

        active_days = st.slider(
            "Aktiva dagar",
            1, 8, 5
        )

        total_sessions = st.number_input(
            "Antal sessioner",
            min_value=1,
            max_value=224,
            value=13,
            step=1
        )

    clicks_per_session = total_clicks / total_sessions

    st.metric(
        "Beräknat antal klick per session",
        f"{clicks_per_session:.2f}"
    )

    st.subheader("Innehållsintressen")

    st.caption(
        "Ange den relativa fördelningen mellan "
        "innehållskategorierna."
    )

    weights = {}

    for category in category_columns:

        weights[category] = st.slider(
            category_names.get(category, category),
            0, 100, 20,
            key=category
        )

    total_weight = sum(weights.values())

    if total_weight == 0:

        st.warning(
            "Minst en innehållskategori måste ha "
            "ett värde större än noll."
        )

    elif total_sessions < active_days:

        st.warning(
            "Antalet sessioner måste vara minst "
            "lika stort som antalet aktiva dagar."
        )

    elif clicks_per_session > 16:

        st.warning(
            "Klick per session överstiger "
            "modellens observerade intervall."
        )

    else:

        simulated_reader = {
            "total_clicks": total_clicks,
            "avg_read_time": avg_read_time,
            "clicks_per_session": clicks_per_session,
            "active_days": active_days
        }

        for category in category_columns:

            simulated_reader[category] = (
                weights[category] / total_weight
            )

        simulated_data = pd.DataFrame([
            simulated_reader
        ])

        segment = predict_segment(simulated_data)

        show_result(
            simulated_data.iloc[0],
            segment
        )
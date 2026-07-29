import streamlit as st
import requests
import pandas as pd


API_URL = "http://localhost:8000"


st.set_page_config(
    page_title="Loan Default Risk Early Warning System",
    layout="wide"
)


st.title("🚨 Loan Default Risk Early Warning System")


# =====================================================
# API FUNCTIONS
# =====================================================

def get_borrowers():

    response = requests.get(
        f"{API_URL}/borrowers/"
    )

    response.raise_for_status()

    return response.json()



def get_borrower_details(
    borrower_id
):

    response = requests.get(
        f"{API_URL}/borrowers/{borrower_id}"
    )

    response.raise_for_status()

    return response.json()


def analyst_query(
    borrower_id,
    question
):

    response = requests.post(
        f"{API_URL}/analyst/query",
        json={
            "borrower_id": borrower_id,
            "question": question
        }
    )

    response.raise_for_status()

    return response.json()



# =====================================================
# LOAD BORROWER DATA
# =====================================================

try:

    borrowers = get_borrowers()


except Exception:

    st.error(
        "FastAPI server is not running. Please start backend using: python run.py"
    )

    st.stop()



df = pd.DataFrame(
    borrowers
)



# =====================================================
# PORTFOLIO OVERVIEW
# =====================================================

st.subheader(
    "📊 Portfolio Risk Overview"
)


col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "Total Borrowers",
    len(df)
)


col2.metric(
    "Critical Risk",
    len(
        df[
            df["risk_category"] == "Critical"
        ]
    )
)


col3.metric(
    "High Risk",
    len(
        df[
            df["risk_category"] == "High Risk"
        ]
    )
)


col4.metric(
    "Watchlist",
    len(
        df[
            df["risk_category"] == "Watchlist"
        ]
    )
)



st.divider()



# =====================================================
# BORROWER TABLE
# =====================================================

st.subheader(
    "👥 Borrower Risk List"
)


st.dataframe(
    df,
    use_container_width=True
)



st.divider()



# =====================================================
# BORROWER DETAILS
# =====================================================

st.subheader(
    "🔍 Borrower Analysis"
)



borrower_id = st.selectbox(
    "Select Borrower",
    df["borrower_id"]
)



if borrower_id:


    details = get_borrower_details(
        borrower_id
    )


    risk = details["risk"]


    recommendation = details["recommendation"]



    # -------------------------
    # Risk Category
    # -------------------------

    st.write(
        "### Risk Category"
    )


    category = risk["risk_category"]


    if category == "Critical":

        st.error(category)


    elif category == "High Risk":

        st.warning(category)


    else:

        st.success(category)



    # -------------------------
    # Risk Score
    # -------------------------

    st.write(
        "### Risk Score"
    )


    score = risk["risk_score"]


    st.metric(
        label="Risk Score",
        value=f"{score}/100"
    )


    st.progress(
        score / 100
    )



    # -------------------------
    # Reasons
    # -------------------------

    st.write(
        "### ⚠️ Risk Factors"
    )


    for reason in risk["reasons"]:

        st.write(
            f"• {reason}"
        )



    # -------------------------
    # Recommendation
    # -------------------------

    st.write(
        "### Recommended Action"
    )


    st.info(
        recommendation["action"]
    )



    st.divider()





    # =====================================================
    # ANALYST QUERY
    # =====================================================

    st.subheader(
    "🤖 AI Risk Analyst Assistant"
    )


    question = st.text_input(
    "Ask about borrower risk",
    placeholder="Example: Why was this borrower flagged?"
    )



    if st.button(
    "Generate AI Analysis"
    ):


        if question:


            with st.spinner(
                "Analyzing..."
            ):


                result = analyst_query(
                    borrower_id,
                    question
                )


            st.write(
                "### AI Response"
            )


            st.info(
                result["answer"]
            )


        else:

            st.warning(
                "Please enter a question."
            )
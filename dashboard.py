import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Bug Severity Classifier",
    page_icon="🐞",
    layout="wide"
)

# ==========================================================
# LOAD MODEL
# ==========================================================

model = joblib.load("severity_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# ==========================================================
# HEADER
# ==========================================================

st.title("🐞 Bug Severity Classifier")

st.markdown("""
### AI-Powered Bug Severity Prediction System

Predict whether a software bug is **High**, **Medium**, or **Low**
severity using a Machine Learning model trained on GitHub Issue Reports.
""")

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("📌 Project Information")

st.sidebar.markdown("""
### 🤖 Machine Learning Model
- Logistic Regression

### 🔍 Feature Extraction
- TF-IDF Vectorizer

### 📂 Dataset
- GitHub Bug Reports

### 💻 Technologies
- Python
- Scikit-learn
- FastAPI
- Streamlit
""")

st.sidebar.metric("Model Accuracy", "75.5%")

st.sidebar.markdown("---")

st.sidebar.info("""
Developer

**Vinay Kulkarni**
""")

# ==========================================================
# TABS
# ==========================================================

tab1, tab2 = st.tabs([
    "🐞 Single Prediction",
    "📂 Batch Prediction"
])

# ==========================================================
# TAB 1
# ==========================================================

with tab1:

    left, right = st.columns([2,1])

    with left:

        st.subheader("🐞 Single Bug Prediction")

        bug_text = st.text_area(
            "Enter Bug Description",
            height=180,
            placeholder="Example: Application crashes after login..."
        )

        predict_btn = st.button(
            "Predict Severity",
            use_container_width=True
        )

    with right:

        st.info("""
### 💡 Example Bugs

• Application crashes after login

• Payment gateway failure

• Database timeout

• Typo in README

• Login page not loading
""")

    if predict_btn:

        if bug_text.strip() == "":

            st.warning("Please enter a bug description.")

        else:

            bug_vector = tfidf.transform([bug_text])

            prediction = model.predict(bug_vector)[0]

            if prediction == "High":

                st.error("🔴 HIGH SEVERITY")

                st.write(
                    "Immediate attention required.\n"
                    "This bug should be assigned to developers immediately."
                )

            elif prediction == "Medium":

                st.warning("🟡 MEDIUM SEVERITY")

                st.write(
                    "This issue should be fixed in the current sprint."
                )

            else:

                st.success("🟢 LOW SEVERITY")

                st.write(
                    "This issue can be scheduled for a future release."
                )
                
# ==========================================================
# TAB 2
# ==========================================================

with tab2:

    st.subheader("📂 Batch CSV Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        data = pd.read_csv(uploaded_file)

        # Check required column
        if "text" not in data.columns:
            st.error("❌ CSV must contain a column named 'text'.")
            st.stop()

        st.subheader("📋 Uploaded Dataset")

        st.dataframe(
            data.head(),
            use_container_width=True,
            hide_index=True
        )

        if st.button("🚀 Predict Entire CSV", use_container_width=True):

            progress = st.progress(0)

            progress.progress(20)

            text_tfidf = tfidf.transform(data["text"])

            progress.progress(60)

            predictions = model.predict(text_tfidf)

            progress.progress(100)

            data["predicted_severity"] = predictions

            st.success("✅ Prediction Completed Successfully!")

            # ======================================================
            # STATISTICS
            # ======================================================

            total = len(data)
            high = (data["predicted_severity"] == "High").sum()
            medium = (data["predicted_severity"] == "Medium").sum()
            low = (data["predicted_severity"] == "Low").sum()

            st.subheader("📊 Prediction Statistics")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("🐞 Total Bugs", total)
            c2.metric("🔴 High", high)
            c3.metric("🟡 Medium", medium)
            c4.metric("🟢 Low", low)

            # ======================================================
            # CHARTS
            # ======================================================

            left_chart, right_chart = st.columns(2)

            with left_chart:

                st.subheader("🥧 Severity Distribution")

                severity_counts = data["predicted_severity"].value_counts()

                fig, ax = plt.subplots(figsize=(5,5))

                colors = [
                    "#ff4b4b",
                    "#ffb000",
                    "#00cc66"
                ]

                explode = (0.08,0.04,0.02)

                ax.pie(
                    severity_counts,
                    labels=severity_counts.index,
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=colors,
                    explode=explode
                )

                ax.axis("equal")

                st.pyplot(fig)

            with right_chart:

                st.subheader("📊 Bug Count by Severity")

                bar_data = pd.DataFrame({
                    "Severity": ["High", "Medium", "Low"],
                    "Count": [high, medium, low]
                })

                st.bar_chart(
                    bar_data.set_index("Severity"),
                    use_container_width=True
                )

            # ======================================================
            # PERCENTAGES
            # ======================================================

            st.subheader("📈 Severity Percentages")

            percentages = (
                severity_counts / severity_counts.sum() * 100
            ).round(2)

            percent_df = pd.DataFrame({
                "Severity": percentages.index,
                "Percentage": percentages.values
            })

            st.dataframe(
                percent_df,
                use_container_width=True,
                hide_index=True
            )

            # ======================================================
            # RESULTS
            # ======================================================

            st.subheader("📋 Prediction Results")

            st.dataframe(
                data,
                use_container_width=True,
                hide_index=True
            )

            # ======================================================
            # DOWNLOAD CSV
            # ======================================================

            csv = data.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Predicted CSV",
                data=csv,
                file_name="predicted_bug_severity.csv",
                mime="text/csv",
                use_container_width=True
            )

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
"""
---
### 🐞 Bug Severity Classifier

**Developed by Vinay Kulkarni**

Built using:

- Python
- Scikit-learn
- FastAPI
- Streamlit

© 2026
"""
)
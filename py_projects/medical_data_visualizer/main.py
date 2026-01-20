import streamlit as st
from app.medical_data_visualizer import add_overweight, normalize, draw_cat_plot, draw_heat_map

st.title("Medical Data Visualizer")

# 1. File uploader
uploaded_file = st.file_uploader(
    "Upload your medical_examination.csv file",
    type=["csv"]
)

if uploaded_file is not None:
    import pandas as pd

    # Load uploaded data
    df = pd.read_csv(uploaded_file)

    # 2. Data processing
    df = add_overweight(df)
    df = normalize(df)

    # 3. Sidebar for plot selection
    st.sidebar.title("Visualizations")
    option = st.sidebar.selectbox(
        "Choose a plot:",
        ("Categorical Plot", "Correlation Heatmap")
    )

    # 4. Display plots
    if option == "Categorical Plot":
        st.subheader("Categorical Plot")
        fig = draw_cat_plot(df)
        st.pyplot(fig)

    if option == "Correlation Heatmap":
        st.subheader("Correlation Heatmap")
        fig = draw_heat_map(df)
        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to start visualizing data.")

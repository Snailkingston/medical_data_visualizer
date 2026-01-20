import streamlit as st
from utils import validate_input, calculate_stats

st.set_page_config(page_title="Mean-Variance-Std Calculator", layout="centered")

st.title("Mean, Variance & Standard Deviation Calculator")

# User Input
data_input = st.text_area(
    "Enter numbers separated by commas:",
    placeholder="e.g., 2, 5, 7, 8"
)

if st.button("Calculate"):
    numbers, error = validate_input(data_input)
    
    if error:
        st.error(error)
    else:
        mean, variance, std_dev = calculate_stats(numbers)
        
        st.subheader("Results")
        st.write(f"**Numbers:** {numbers}")
        st.write(f"**Mean:** {round(mean, 4)}")
        st.write(f"**Variance:** {round(variance, 4)}")
        st.write(f"**Standard Deviation:** {round(std_dev, 4)}")

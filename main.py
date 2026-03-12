import streamlit as st

st.title("Weather Forecast For The Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days: ", min_value=1, max_value=5)
option = st.selectbox("Select dta to view:",
                      ("temperature","sky"))
st.subheader(f"{option} for the next {days} days in {place}")
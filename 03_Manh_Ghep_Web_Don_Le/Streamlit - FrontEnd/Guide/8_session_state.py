import streamlit as st

if "counter" not in st.session_state:
    st.session_state.counter = 0

st.session_state.counter += 1

st.header(f"Hien thi so lan chay la: {st.session_state.counter} lan")
st.button("Chay lai lan nua")

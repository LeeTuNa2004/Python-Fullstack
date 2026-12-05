import streamlit as st

# Cach 1: Thuc thi tien trinh sau form
col1, col2 = st.columns([1, 2])
col1.title("Sum: ")
with st.form("addition"):
    a = st.number_input("a")
    b = st.number_input("b")
    submit1 = st.form_submit_button("add")
if submit1:
    col2.title(f"{a + b:,.2f}")

# Cach 2: Su dung callback voi session state
if 'tich' not in st.session_state:
    st.session_state.tich = ''
def tich():
    result = st.session_state.c * st.session_state.d
    st.session_state.tich = result
col3, col4 = st.columns(2)
col3.title("Tich: ")
if isinstance(st.session_state.tich, float):
    col4.title(f"{st.session_state.tich:,.2f}")
with st.form("x"):
    st.number_input("c", key = "c")
    st.number_input("d", key = "d")
    submit2 = st.form_submit_button("tich", on_click=tich)

# Cach 3: Su dung st.rerun
if 'tong' not in st.session_state:
    st.session_state.tong = ''
col5, col6 = st.columns(2)
col5.title("Tong: ")
if isinstance(st.session_state.tong, float):
    col6.title(f"{st.session_state.tong:,.2f}")
with st.form("+"):
    e = st.number_input("e")
    f = st.number_input("f")
    submit3 = st.form_submit_button("tong")
st.session_state.tong = e + f
if submit3:
    st.rerun()

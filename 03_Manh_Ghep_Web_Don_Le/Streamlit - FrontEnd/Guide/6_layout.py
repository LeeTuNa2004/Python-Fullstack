import streamlit as st

add_selectbox = st.sidebar.selectbox("Chon phuong thuc lien lac", ['Email', 'Phone', 'Fax'])

add_slider = st.sidebar.slider("Chon khoang gia tri", min_value=0.0, max_value=100.0, value=25.0)

cot_1, cot_2 = st.columns(2)
cot_1.button("Nhan vao nut!")
with cot_2:
    lua_chon = st.radio("Lua chon", ['Mau do', 'Mau xanh', 'Mau vang'])
    st.write(f"Day la '{lua_chon}'!")


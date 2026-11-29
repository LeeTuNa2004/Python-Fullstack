import streamlit as st
import numpy as np
import pandas as pd

x = st.slider('x')
st.write(x, "binh phuong la", x * x)

st.text_input("Nhap ten cua ban: ")

# Su dung st.checkbox() de hien/an du lieu
if st.checkbox("Hien thi dataframe"):
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['a', 'b', 'c']
    )
    chart_data

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})
option = st.selectbox("Chon so yeu thich", df['first column'])

# Su dung Magic command
"Lua chon la: ", option

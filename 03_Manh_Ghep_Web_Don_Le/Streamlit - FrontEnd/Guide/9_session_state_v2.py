import streamlit as st
import pandas as pd
import numpy as np

# Tao du lieu ngau nhien 1 lan duy nhat neu chua co "df" trong st.session_state
if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame(np.random.randn(20, 2), columns=["x", "y"])

# Hien thi tieu de muc tren giao dien
st.header("Chon mau: ")
# Tao cong cu chon mau voi gia tri mac dinh duoc luu vao bien color
color = st.color_picker("Mau", "#FF0000")
# Ve 1 duong ke ngang phan cach giua phan chon mau va bieu do
st.divider()
# Ve bieu do phan tan voi truc x, y tuong ung va to mau theo color tu du lieu da luu trong st.session_state
st.scatter_chart(st.session_state.df, x="x", y="y", color=color)

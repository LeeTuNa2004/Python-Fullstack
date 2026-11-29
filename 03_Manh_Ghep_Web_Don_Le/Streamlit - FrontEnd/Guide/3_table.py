import streamlit as st
import pandas as pd
import numpy as np

dataframe = pd.DataFrame(
    np.random.randn(10, 20),                            # Tao DataFrame 10 hang 20 cot tu mang so thuc ngau nhien
    columns=('col %d' % i for i in range(20))           # Ten cot chay tu "col 0" den "col 19"
)
st.dataframe(dataframe.style.highlight_max(axis=0))     # Hien thi bang tuong tac va to sang gia tri lon nhat o moi cot

st.table(dataframe)                                     # Hien thi toan bo bang duoi dang bang tinh

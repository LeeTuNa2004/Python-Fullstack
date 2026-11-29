import streamlit as st
import pandas as pd
import numpy as np

st.write("Su dung du lieu de tao mot bang")
st.write(pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
}))

# np.random.randn() tao mang 2 chieu gom 10 hang va 20 cot gom cac so ngau nhien
dataframe = np.random.randn(10, 20)
st.dataframe(dataframe)

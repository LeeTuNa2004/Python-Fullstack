import streamlit as st
import pandas as pd

# Khoi tao mot DataFrame gom 2 cot va 4 hang bang Dict
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})

# Phai dat bien 'df' dung rieng le tren 1 dong de Streamlit nhan dien do la Magic command
df      # Magic command: tu dong render DataFrame len giao dien Web

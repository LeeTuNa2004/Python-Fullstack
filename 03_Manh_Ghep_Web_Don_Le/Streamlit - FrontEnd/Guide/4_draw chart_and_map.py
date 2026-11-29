import streamlit as st
import numpy as np
import pandas as pd 

# Tao bang du lieu gom 20 hang va 3 cot ('a','b','c') tu mang so thuc ngau nhien
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)
st.line_chart(chart_data)       # Ve bieu do duong hien thi bien dong cua tung cot

# Tao 1000 cap toa do gan khu vuc (36.76, -122.4)
map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon']
)
st.map(map_data)                
# Hien thi ban do tuong tac voi cac diem du lieu theo cot vi do ('lat') va kinh do ('lon')

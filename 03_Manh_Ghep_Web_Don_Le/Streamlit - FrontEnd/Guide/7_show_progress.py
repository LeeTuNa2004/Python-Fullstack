import streamlit as st
import time

iteration = st.empty()
bar = st.progress(0)

# Dung st.progress() de hien thi tien trinh
for i in range(100):
    iteration.text(f"Iteration {i+1}")
    bar.progress(i + 1)
    time.sleep(0.1)

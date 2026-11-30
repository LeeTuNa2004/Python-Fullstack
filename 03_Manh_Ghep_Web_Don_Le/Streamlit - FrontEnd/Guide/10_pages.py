import streamlit as st

# Dinh nghia cac trang bang st.Page()
main_page = st.Page("10_1_main_page.py", title="Main Page")
page_2 = st.Page("10_2_page_2.py", title="Page 2")
page_3 = st.Page("10_3_page_3.py", title="Page 3")

# Thiet lap dieu huong bang st.navigation()
pg = st.navigation([main_page, page_2, page_3])

# Chay trang da chon
pg.run()

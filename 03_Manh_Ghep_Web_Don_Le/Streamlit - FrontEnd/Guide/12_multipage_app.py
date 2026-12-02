import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/hello.py", title="Hello"),
        st.Page("app_pages/plotting_demo.py", title="Plotting demo"),
        st.Page("app_pages/dataframe_demo.py", title="DataFrame demo")
    ]
)
page.run()

import streamlit  as st
import pandas as pd

st.title("Upload file CSV & Doc bang Pandas")

file_uploader = st.file_uploader("Upload CSV", type=[".csv"])
if file_uploader is not None:
    try:
        # Doc file CSV bang Pandas
        df = pd.read_csv(file_uploader)
        st.success("Da doc thanh cong file CSV.")
        st.subheader("Du lieu trong file: ")
        st.dataframe(df)
    except Exception as e:
        st.error(f"Loi: {e}")
else:
    st.warning("Hay Upload file CSV truoc!")

import streamlit as st
import pandas as pd

df = pd.read_csv("comics.csv")

if "read_list" not in st.session_state:
    st.session_state.read_list = []

st.title("📖 Your Reading History")

# if no history
if len(st.session_state.read_list) == 0:
    st.info("You have not marked any comics as read yet.")

# show history
else:

    st.divider()

    cols = st.columns(3)

    for i, rec in enumerate(st.session_state.read_list):

        with cols[i % 3]:

            if st.button(rec, use_container_width=True, key=f"history_{i}"):

                st.session_state.selected_comic = rec
                st.switch_page("pages/1_Comic_Details.py")
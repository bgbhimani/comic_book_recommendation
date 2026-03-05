import streamlit as st
import pandas as pd
from recommender import recommend_from_history_wt_knn as recommend_from_list, recommend as recommend_from_title

df = pd.read_csv("comics.csv")

if "read_list" not in st.session_state:
    st.session_state.read_list = []

if "selected_comic" not in st.session_state:
    st.warning("Please select a comic from Home page")
    st.stop()

title = st.session_state.selected_comic

t_str = str(title).strip()
comic_df = df[df["Title"].str.strip() == t_str]

if comic_df.empty:
    comic_df = df[df["Title"].str.lower().str.contains(t_str.lower(), na=False)]

if comic_df.empty:
    st.error("Comic not found in dataset.")
    st.stop()

comic = comic_df.iloc[0]

st.title(f":red[{comic['name']}]")

col1, col2 = st.columns([1, 2])
with col1:
    st.write("**:blue[Writer:]** ", comic["Writer"])
    st.write(":blue[Artist:] ", comic["Artist"])
    st.write(":blue[Publisher:] ", comic["Studio/Publisher"])
    st.write(":blue[Genre:] ", comic["Genre"])
with col2:
    st.write(":blue[Rating:] ", comic["Rating (out of 10)"])
    st.write(":blue[Language:] ", comic["Language"])
    st.write(":blue[Age Rating:] ", comic["Age Rating"])
    st.write(":blue[Release Year:] ", comic["Release Year"])

# mark as read
if st.button(":yellow[Mark as Read]"):
    if title not in st.session_state.read_list:
        st.session_state.read_list.append(title)
        st.balloons()


# ---------------- RECOMMENDATIONS ---------------- #

st.subheader("Recommended Comics")

recommendations = recommend_from_title(title)

cols = st.columns(3)

for i, rec in enumerate(recommendations):

    with cols[i % 3]:

        if st.button(rec, use_container_width=True, key=f"rec_{i}"):

            st.session_state.selected_comic = rec
            st.rerun()


# ---------------- PERSONALIZED ---------------- #

if len(st.session_state.read_list) > 0:
    st.divider()
    st.header("⭐ Personalized For You")
    personal = recommend_from_list(st.session_state.read_list)
    cols = st.columns(3)
    for i, rec in enumerate(personal):
        with cols[i % 3]:
            if st.button(f'{rec}', use_container_width=True, key=f"personal_{i}"):
                st.session_state.selected_comic = rec
                st.rerun()
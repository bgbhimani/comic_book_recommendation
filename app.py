import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Comic Recommender",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

df = pd.read_csv("comics.csv")
st.title("📚 Comic Book Recommendation System")
if "selected_comic" not in st.session_state:
    st.session_state.selected_comic = None

# 🔎 Search
search = st.text_input("Search Comic Title")
if search:
    filtered_df = df[df["Title"].str.contains(search, case=False, na=False)]
else:
    filtered_df = df

# ---------- BROWSE ALL ---------- #
st.subheader("Browse Comics")
filtered_df = filtered_df.sort_values(["Rating (out of 10)", "Release Year"], ascending=False)
browse = filtered_df.head(20).to_dict("records")
for i in range(0, len(browse), 4):
    cols = st.columns(4)
    for j, col in enumerate(cols):
        if i + j < len(browse):
            row = browse[i + j]
            with col:
                if st.button(
                    f':green[{row["name"]}] {row["Rating (out of 10)"]}⭐',
                    key=f'browse_{row["comic_id"]}',
                    use_container_width=True,
                ):
                    st.session_state.selected_comic = row["Title"]
                    st.switch_page("pages/1_Comic_Details.py")

# ---------- MARVEL SECTION ---------- #

st.subheader(f"Marvel Comics ")
marvel = df[df["Studio/Publisher"].str.contains("Marvel", case=False, na=False)]
marvel = marvel.sort_values(["Rating (out of 10)", "Release Year"], ascending=False)
marvel_list = marvel.head(20).to_dict("records")

for i in range(0, len(marvel_list), 4):
    cols = st.columns(4)
    for j, col in enumerate(cols):
        if i + j < len(marvel_list):
            row = marvel_list[i + j]
            with col:
                if st.button(
                    f':red[{row["name"]}] {row["Rating (out of 10)"]}⭐',
                    key=f'marvel_{row["comic_id"]}',
                    use_container_width=True,
                ):
                    st.session_state.selected_comic = row["Title"]
                    st.switch_page("pages/1_Comic_Details.py")


# ---------- DC SECTION ---------- #

st.subheader("DC Comics")
dc = df[df["Studio/Publisher"].str.contains("dc", case=False, na=False)]
dc = dc.sort_values(["Rating (out of 10)", "Release Year"], ascending=False)
dc_list = dc.head(20).to_dict("records")
for i in range(0, len(dc_list), 4):
    cols = st.columns(4)
    for j, col in enumerate(cols):
        if i + j < len(dc_list):
            row = dc_list[i + j]
            with col:
                if st.button(
                    f':grey[{row["name"]}] {row["Rating (out of 10)"]}⭐',
                    key=f'dc_{row["comic_id"]}',
                    use_container_width=True,
                ):
                    st.session_state.selected_comic = row["Title"]
                    st.switch_page("pages/1_Comic_Details.py")


st.subheader("Find Year wise")

col5, col6 = st.columns(2)
with col5:
    col2, col3, col4, col1,col0 = st.columns(5)
    with col2:
        if st.button(":red[1990-2000]", key="1990-2000",use_container_width=True):
            filtered_df = df[df["Release Year"].between(1990, 2000)]
    with col3:
        if st.button(":red[2000-2010]", key="2000-2010",use_container_width=True):
            filtered_df = df[df["Release Year"].between(2000, 2010)]
    with col4:
        if st.button(":red[2010-2020]", key="2010-2020",use_container_width=True):
            filtered_df = df[df["Release Year"].between(2010, 2020)]
    with col1:
        if st.button(":red[2020-2023]", key="2020-2023",use_container_width=True):
            filtered_df = df[df["Release Year"].between(2020, 2023)]
    with col0:
        if st.button(":red[All]", key="All",use_container_width=True):
            filtered_df = df


# filtered_df = df[df["Release Year"] >= 2000]
filtered_df = filtered_df.sort_values(["Rating (out of 10)", "Release Year"], ascending=False)
browse = filtered_df.head(20).to_dict("records")
for i in range(0, len(browse), 4):
    cols = st.columns(4)
    for j, col in enumerate(cols):
        if i + j < len(browse):
            row = browse[i + j]
            with col:
                if st.button(
                    f':blue[{row["name"]}] {row["Rating (out of 10)"]}⭐',
                    key=f'year_{row["comic_id"]}',
                    use_container_width=True,
                ):
                    st.session_state.selected_comic = row["Title"]
                    st.switch_page("pages/1_Comic_Details.py")


st.subheader("Whole Dataset")

st.dataframe(df[["Title", "Writer", "Artist", "Studio/Publisher", "Genre", "Release Year", "Rating (out of 10)"]])

import streamlit as st

FONTS = ["Pacifico", "Lobster", "Dancing Script", "Great Vibes",
         "Playfair Display", "Fredoka", "Mountains of Christmas", "Caveat"]

families = "&".join("family=" + f.replace(" ", "+") for f in FONTS)
st.markdown(
    f"<style>@import url('https://fonts.googleapis.com/css2?{families}&display=swap');</style>",
    unsafe_allow_html=True)

for f in FONTS:
    st.markdown(
        f"""<div style="font-family:'{f}'; font-size:44px">Wordigo
        <span style="font-size:16px; font-family:sans-serif">{f}</span></div>""",
        unsafe_allow_html=True)

import base64
from pathlib import Path

@st.cache_data
def image_to_base64(file_name):
    path = Path(__file__).parent / "image" / file_name
    return base64.b64encode(path.read_bytes()).decode()

img = image_to_base64("ornaments_small.png")

st.markdown(
    f"""<style>
    .stApp {{
        background-color: #FFF6EA;
        background-image: linear-gradient(rgba(255,255,255,0.6), rgba(255,255,255,0.6)),
                          url("data:image/png;base64,{img}");
        background-size: auto, 160px;
        background-repeat: no-repeat, repeat;
        background-attachment: fixed;
    }}
    header {{visibility: hidden;}}
    [data-testid="stToolbar"] {{display: none;}}
    </style>""",
    unsafe_allow_html=True)

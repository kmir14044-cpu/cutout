import streamlit as st
from rembg import remove, new_session
from PIL import Image
import io

st.set_page_config(page_title="Cutout", page_icon="✂️", layout="centered")

st.markdown("""
<style>
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1.5rem; max-width: 860px; }
    .brand { font-size: 20px; font-weight: 700; color: #534AB7; }
    .nav { display: flex; align-items: center; justify-content: space-between; padding-bottom: 1rem; border-bottom: 1px solid #eee; margin-bottom: 2rem; }
    .nav-links { display: flex; gap: 1.5rem; }
    .nav-links a { font-size: 13px; color: #888; text-decoration: none; }
    .nav-links a.active { color: #534AB7; font-weight: 600; }
    .page-title { font-size: 22px; font-weight: 700; margin-bottom: 4px; }
    .page-sub { font-size: 14px; color: #888; margin-bottom: 1.5rem; }
    .stButton > button {
        background: #534AB7 !important; color: white !important;
        border: none !important; border-radius: 10px !important;
        font-weight: 600 !important; width: 100%;
    }
    .stDownloadButton > button {
        border-radius: 10px !important; width: 100%;
        border: 1.5px solid #534AB7 !important; color: #534AB7 !important;
    }
    .tool-card {
        border: 1px solid #eee; border-radius: 12px;
        padding: 14px 16px; margin-bottom: 10px;
        display: flex; align-items: center; gap: 12px; cursor: pointer;
    }
    .tool-card:hover { border-color: #534AB7; }
    .tool-icon { font-size: 22px; }
    .tool-name { font-size: 14px; font-weight: 600; }
    .tool-desc { font-size: 12px; color: #888; }
    .badge-new { font-size: 10px; background: #EEEDFE; color: #534AB7; padding: 2px 8px; border-radius: 20px; margin-left: 6px; }
    .badge-soon { font-size: 10px; background: #f0f0f0; color: #aaa; padding: 2px 8px; border-radius: 20px; margin-left: 6px; }
</style>
""", unsafe_allow_html=True)

# ── Nav ──────────────────────────────────────────────
st.markdown("""
<div class="nav">
    <span class="brand">✂️ Cutout</span>
    <div class="nav-links">
        <a href="#" class="active">Tools</a>
        <a href="#">Examples</a>
        <a href="#">Pricing</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Sidebar: tool selector ────────────────────────────
with st.sidebar:
    st.markdown("### Tools")
    tool = st.radio("", [
        "✂️  Background remover",
        "🌅  Background replacer",   # coming soon
        "✨  Image enhancer",         # coming soon
        "📦  Bulk processor",         # coming soon
    ], index=0)

# ── Model loader ─────────────────────────────────────
@st.cache_resource
def load_model():
    return new_session("u2net")

# ── Pages ─────────────────────────────────────────────

def page_bg_remover():
    st.markdown('<div class="page-title">Background remover</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Upload a photo — get a clean transparent PNG instantly.</div>', unsafe_allow_html=True)

    try:
        session = load_model()
    except Exception as e:
        st.error(f"Model failed to load: {e}")
        return

    uploaded_file = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        col1, col2 = st.columns(2)

        with col1:
            st.caption("Original")
            st.image(image, use_container_width=True)
            process = st.button("Remove background")

        with col2:
            st.caption("Result")
            if process:
                with st.spinner("Removing background..."):
                    result = remove(image, session=session)
                    buf = io.BytesIO()
                    result.save(buf, format="PNG")
                    output_bytes = buf.getvalue()
                st.image(result, use_container_width=True)
                st.download_button("Download PNG", data=output_bytes, file_name="cutout.png", mime="image/png")
            else:
                st.markdown("<div style='height:220px;background:#f5f5f5;border-radius:12px;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:14px;'>Result appears here</div>", unsafe_allow_html=True)


def page_coming_soon(name):
    st.markdown(f'<div class="page-title">{name}</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">This feature is coming soon.</div>', unsafe_allow_html=True)
    st.info("We're working on it! Check back soon.")


# ── Router ────────────────────────────────────────────
if "Background remover" in tool:
    page_bg_remover()
elif "Background replacer" in tool:
    page_coming_soon("Background replacer")
elif "Image enhancer" in tool:
    page_coming_soon("Image enhancer")
elif "Bulk processor" in tool:
    page_coming_soon("Bulk processor")

st.markdown('<div style="text-align:center;color:#ccc;font-size:12px;margin-top:3rem;padding-top:1rem;border-top:1px solid #eee;">Cutout · Free · Private · No data stored</div>', unsafe_allow_html=True)
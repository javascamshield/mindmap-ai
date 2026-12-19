"""MindMap AI web app:  python -m streamlit run app.py

Landing: tiny robot (Mindy) greets you. Tap her -> dashboard. She stays in the
bottom-left corner and changes expression while you upload a PDF.
"""
import streamlit as st
import streamlit.components.v1 as components
from mindmap_ai.extract import read_any, clean_text
from mindmap_ai.pipeline import generate_mindmap
from mindmap_ai import export, robot

st.set_page_config(page_title="MindMap AI · Mindy", page_icon="🤖", layout="centered",
                   initial_sidebar_state="collapsed")
st.markdown(robot.CSS, unsafe_allow_html=True)

def show_map(html, height=720):
    if hasattr(st, "iframe"):            # newer Streamlit
        st.iframe(html, height=height)
    else:                                # older Streamlit
        components.html(html, height=height, scrolling=False)


ss = st.session_state
ss.setdefault("page", "home")
ss.setdefault("result", None)

# ------------------------------------------------------------------ landing
if ss.page == "home":
    st.markdown(robot.landing(), unsafe_allow_html=True)
    if st.button("Open Mindy's dashboard", key="open_btn"):   # invisible button laid over the robot
        ss.page = "dash"
        st.rerun()
    st.stop()

# ---------------------------------------------------------------- dashboard
dock = st.empty()            # robot in the bottom-left corner; updated as things happen

top = st.columns([6, 1.3])
top[0].markdown('<div class="dash-title">Mindy\'s Dashboard</div>'
                '<div class="dash-sub">Upload a PDF and I\'ll draw it as a mind map.</div>',
                unsafe_allow_html=True)
if top[1].button("🏠 Home"):
    ss.page, ss.result = "home", None
    st.rerun()

with st.container(border=True):
    f = st.file_uploader("Upload your PDF", type=["pdf", "txt", "md"], label_visibility="collapsed")
    with st.expander("…or paste notes instead"):
        notes = st.text_area("Notes", height=140, label_visibility="collapsed",
                             placeholder="Type or paste your notes here")
    go = st.button("✨ Make my mind map", type="primary", use_container_width=True,
                   disabled=not (f or notes.strip()))

mood, text = "happy", None
if go:
    dock.markdown(robot.dock("thinking"), unsafe_allow_html=True)
    try:
        if f:
            body, name = read_any(f.name, f.getvalue()), f.name.rsplit(".", 1)[0]
        else:
            body, name = clean_text(notes), "notes"
        with st.spinner("Mindy is working…"):
            tree, _ = generate_mindmap(body, mode="auto")
        ss.result = {"tree": tree, "name": name}
        mood = "done"
    except Exception as e:
        ss.result = None
        mood, text = "sad", f"Oops… {str(e)[:110]}"
elif f or notes.strip():
    mood = "ready"
elif ss.result:
    mood = "done"

dock.markdown(robot.dock(mood, text), unsafe_allow_html=True)

if ss.result:
    tree, name = ss.result["tree"], ss.result["name"]
    html = export.to_html(tree)
    show_map(html)
    c1, c2, c3 = st.columns(3)
    c1.download_button("⬇ HTML (full screen)", html, f"{name}.html", "text/html")
    c2.download_button("⬇ Markdown", export.to_markdown(tree), f"{name}.md")
    c3.download_button("⬇ JSON", export.to_json(tree), f"{name}.json")

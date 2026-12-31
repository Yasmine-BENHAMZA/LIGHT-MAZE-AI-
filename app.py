
import streamlit as st

st.set_page_config(
    page_title="Light Maze AI",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 LIGHT MAZE AI")

st.subheader("An intelligent agent navigating through darkness")

st.markdown("""
Welcome to Light Maze AI.

Explore the maze, manage your energy,
and discover how intelligent search algorithms
can find a path to the exit.
""")

st.divider()

st.info("Project initialization successful!")

st.write("Our six search algorithms:")
st.write("BFS · DFS · DLS · IDS · A* · Bidirectional Search")

# pip install -r requirements.txt

from __future__ import annotations

import streamlit as st

from modules.data import load_demo_data
from modules.theme import apply_theme
from modules.ui import app_shell, persona_selector
from modules.views.tribbu import render_tribbu_workspace
from modules.views.user import render_user_workspace


st.set_page_config(
    page_title="Tribbu | Almussafes",
    page_icon="T",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def main() -> None:
    apply_theme()
    data = load_demo_data()
    app_shell()

    workspace = st.radio(
        "Elige el espacio de la demo",
        ["Usuario", "Equipo Tribbu"],
        horizontal=True,
        label_visibility="collapsed",
        key="workspace_selector",
    )

    persona = persona_selector(workspace)

    if workspace == "Usuario":
        render_user_workspace(data, persona)
    else:
        render_tribbu_workspace(data, persona)


if __name__ == "__main__":
    main()

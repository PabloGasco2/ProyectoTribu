from __future__ import annotations

import pandas as pd
import streamlit as st


def badge(text: str, variant: str = "pink") -> str:
    css = {
        "pink": "badge",
        "purple": "badge badge-purple",
        "blue": "badge badge-blue",
        "orange": "badge badge-orange",
    }.get(variant, "badge")
    return f"<span class='{css}'>{text}</span>"


def app_shell() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>Tribbu | Almussafes</h1>
            <p>MVP de movilidad compartida para trabajadores del área industrial: coche compartido, matching inteligente, parking, motos, lockers e indicadores de impacto.</p>
            <div class="top-strip">
                <span class="pill-dark">Demo operativa</span>
                <span class="pill-dark">Datos simulados realistas</span>
                <span class="pill-dark">Sin backend externo</span>
                <span class="pill-dark">Lista para reunión comercial</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def persona_selector(workspace: str) -> str:
    if workspace == "Usuario":
        persona = st.radio(
            "Tipo de usuario",
            ["Pasajero", "Conductor"],
            horizontal=True,
            key="persona_usuario",
        )
        copy = (
            "Flujo centrado en buscar, reservar y combinar coche, parking, moto y lockers."
            if persona == "Pasajero"
            else "Flujo centrado en publicar rutas, gestionar plazas e incentivar alta ocupación."
        )
    else:
        persona = "Equipo Tribbu"
        copy = "Vista de gestión para monitorizar oferta, demanda, operación, impacto y oportunidades comerciales del piloto."

    st.markdown(
        f"""
        <div class="persona-banner">
            <div class="persona-kicker">Espacio activo</div>
            <div class="persona-title">{workspace} · {persona}</div>
            <div class="persona-copy">{copy}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    return persona


def page_title(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div style="margin: 8px 0 16px 0;">
            <div class="persona-kicker">Tribbu Almussafes</div>
            <h2 style="margin: 2px 0 4px 0;">{title}</h2>
            <div class="muted">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str, help_text: str | None = None) -> None:
    helper = f"<div class='muted'>{help_text}</div>" if help_text else ""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            {helper}
        </div>
        """,
        unsafe_allow_html=True,
    )


def availability_card(
    title: str,
    used_pct: int | float,
    primary_line: str,
    secondary_line: str,
    status: str,
    variant: str = "pink",
) -> None:
    used = max(0, min(int(round(used_pct)), 100))
    st.markdown(
        f"""
        <div class="card">
            <div>{badge(status, variant)}</div>
            <div class="card-title">{title}</div>
            <p>{primary_line}</p>
            <div style="height: 10px; background: #F8D7E7; border-radius: 999px; overflow: hidden; margin: 10px 0;">
                <div style="width: {used}%; height: 10px; background: linear-gradient(90deg, #EC4899, #7C3AED); border-radius: 999px;"></div>
            </div>
            <p class="muted">{secondary_line}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def feature_card(title: str, body: str, badges: list[str] | None = None) -> None:
    tags = "".join(badge(item) for item in (badges or []))
    st.markdown(
        f"""
        <div class="card">
            <div>{tags}</div>
            <div class="card-title">{title}</div>
            <p class="muted">{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def trip_card(row: pd.Series, prefix: str, reserve: bool = True) -> None:
    tags = []
    if row["ruta_caliente"]:
        tags.append(badge("Ruta caliente", "orange"))
    if row["parking"]:
        tags.append(badge("Parking incluido"))
    if row["moto_destino"]:
        tags.append(badge("Moto disponible", "blue"))
    if row["tipo_coche"] in ["eléctrico", "híbrido"]:
        tags.append(badge("Bajas emisiones", "purple"))
    if row["ocupacion_actual"] >= 3:
        tags.append(badge("3+ ocupantes"))
    if "turno" in row:
        tags.append(badge(row["turno"], "blue"))

    st.markdown(
        f"""
        <div class="card">
            <div>{''.join(tags)}</div>
            <div class="card-title">{row['conductor']} · {row['origen']} → Almussafes</div>
            <p class="muted">
                Salida {row['hora_salida']} · Llegada {row['hora_llegada']} · {row['distancia_km']} km · {row['tipo_coche'].capitalize()}
            </p>
            <p>
                <strong>{row['plazas_disponibles']} plazas libres</strong> · <strong>{row['plazas_reservadas'] if 'plazas_reservadas' in row else row['ocupacion_actual']} reservadas</strong> · <strong>{row['precio']:.2f} €</strong> por pasajero ·
                valoración <strong>{row['valoracion']:.1f}/5</strong>
            </p>
            <p class="muted">
                Pickup: <strong>{row['punto_recogida'] if 'punto_recogida' in row else row['origen']}</strong><br>
                Zona destino: <strong>{row['zona_destino'] if 'zona_destino' in row else 'Área industrial'}</strong><br>
                CO2 evitado: <strong>{row['co2_evitado']:.1f} kg</strong> · Parking: <strong>{row['parking']}</strong>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if reserve and st.button("Reservar plaza", key=f"{prefix}_reserve_{row['id']}"):
        st.success(f"Reserva simulada enviada a {row['conductor']}. La plaza queda prebloqueada durante 5 minutos.")


def journey_card(mode: str, instruction: str, distance: float, minutes: int, parking: str) -> None:
    st.markdown(
        f"""
        <div class="soft-panel">
            <div class="card-title">Cómo llegar al punto de recogida</div>
            <div class="journey-step"><strong>1. Primer tramo:</strong> {instruction}</div>
            <div class="journey-step"><strong>2. Coche compartido:</strong> viaje directo hasta {parking}.</div>
            <div class="journey-step"><strong>3. Último tramo:</strong> moto disponible si el destino queda alejado.</div>
            <p class="muted">Modo recomendado: <strong>{mode}</strong> · Distancia al pickup: <strong>{distance:.1f} km</strong> · Tiempo estimado: <strong>{minutes} min</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

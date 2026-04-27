from __future__ import annotations

import folium
import pandas as pd
from streamlit_folium import st_folium

from modules.theme import ACCENT, AMBER, BLUE, PRIMARY, PRIMARY_DARK, SUCCESS


def render_route_map(
    trips: pd.DataFrame,
    municipalities: dict[str, tuple[float, float]],
    parkings: dict[str, dict[str, object]],
    moto_hubs: dict[str, dict[str, object]],
) -> None:
    route_map = folium.Map(location=[39.34, -0.405], zoom_start=10, tiles="CartoDB positron", control_scale=True)
    dest_lat, dest_lon = municipalities["Almussafes"]

    folium.Marker(
        [dest_lat, dest_lon],
        popup="<b>Área industrial de Almussafes</b><br>Destino laboral del piloto",
        tooltip="Área industrial de Almussafes",
        icon=folium.Icon(color="pink", icon="briefcase", prefix="fa"),
    ).add_to(route_map)

    for _, row in trips.iterrows():
        if row["ruta_caliente"]:
            color = AMBER
            label = "Ruta caliente"
            weight = 5
        elif row["moto_destino"]:
            color = BLUE
            label = "Ruta con conexión a moto"
            weight = 4
        elif row["parking"]:
            color = PRIMARY
            label = "Ruta con parking"
            weight = 4
        else:
            color = ACCENT
            label = "Ruta normal"
            weight = 3

        popup_html = f"""
        <b>{row['conductor']}</b><br>
        <b>{row['origen']} → Almussafes</b><br>
        Turno: {row.get('turno', 'Turno mañana')}<br>
        Salida: {row['hora_salida']} · Llegada: {row['hora_llegada']}<br>
        Plazas libres: {row['plazas_disponibles']} · Reservadas: {row.get('plazas_reservadas', row['ocupacion_actual'])}<br>
        Precio: {row['precio']:.2f} € · CO2 evitado: {row['co2_evitado']} kg<br>
        Zona destino: {row.get('zona_destino', 'Área industrial')}<br>
        Parking: {row['parking']}<br>
        Tipo: {label}
        """
        popup = folium.Popup(popup_html, max_width=310)

        folium.CircleMarker(
            [row["lat"], row["lon"]],
            radius=8 if row["ruta_caliente"] else 6,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.9,
            popup=popup,
            tooltip=f"{row['origen']} · {row['conductor']}",
        ).add_to(route_map)
        folium.PolyLine(
            [[row["lat"], row["lon"]], [dest_lat, dest_lon]],
            color=color,
            weight=weight,
            opacity=0.72,
            tooltip=f"{row['origen']} → Almussafes · {label}",
            popup=popup,
        ).add_to(route_map)

    for name, data in parkings.items():
        folium.Marker(
            [float(data["lat"]), float(data["lon"])],
            popup=(
                f"<b>{name}</b><br>"
                f"Ocupación: {data['ocupacion']}%<br>"
                f"Plazas libres: {data['plazas_libres']}<br>"
                f"Reservas 30 min: {data.get('reservas_30m', 0)}<br>"
                f"Accesibles libres: {data.get('accesibles_libres', 0)}<br>"
                f"Descuento alta ocupación: {data['descuento']}<br>"
                f"Motos: {data['motos']}"
            ),
            tooltip=name,
            icon=folium.Icon(color="purple", icon="parking", prefix="fa"),
        ).add_to(route_map)

    for name, data in moto_hubs.items():
        folium.CircleMarker(
            [float(data["lat"]), float(data["lon"])],
            radius=9,
            color=SUCCESS,
            fill=True,
            fill_color=SUCCESS,
            fill_opacity=0.8,
            popup=(
                f"<b>{name}</b><br>{data['zona']}<br>"
                f"Motos disponibles: {data['motos_disponibles']} / {data['motos_totales']}<br>"
                f"Reservadas: {data['reservadas']} · Mantenimiento: {data['mantenimiento']}<br>"
                f"Batería media: {data['bateria']}% · Reposición: {data['sla_reposicion']}"
            ),
            tooltip=name,
        ).add_to(route_map)

    legend = f"""
    <div style="position: fixed; bottom: 34px; left: 34px; z-index: 9999; background: white; padding: 12px 14px; border: 1px solid #F3D6E5; border-radius: 14px; box-shadow: 0 10px 24px rgba(31,41,55,.14); font-size: 13px;">
        <b>Capas del piloto</b><br>
        <span style="color:{AMBER};">●</span> Ruta caliente<br>
        <span style="color:{BLUE};">●</span> Conexión a moto<br>
        <span style="color:{PRIMARY};">●</span> Parking incluido<br>
        <span style="color:{PRIMARY_DARK};">●</span> Parkings<br>
        <span style="color:{SUCCESS};">●</span> Hubs de moto
    </div>
    """
    route_map.get_root().html.add_child(folium.Element(legend))
    st_folium(route_map, use_container_width=True, height=660, returned_objects=[])

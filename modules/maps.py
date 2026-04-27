from __future__ import annotations

import folium
import pandas as pd
import streamlit.components.v1 as components

from modules.theme import AMBER, BORDER, MUTED, PANEL, PRIMARY, PRIMARY_DARK, SUCCESS, TEXT


def render_route_map(
    trips: pd.DataFrame,
    municipalities: dict[str, tuple[float, float]],
    parkings: dict[str, dict[str, object]],
    moto_hubs: dict[str, dict[str, object]],
    map_key: str = "tribbu_route_map",
) -> None:
    route_map = folium.Map(location=[39.34, -0.405], zoom_start=10, tiles="OpenStreetMap", control_scale=True)
    dest_lat, dest_lon = municipalities["Almussafes"]
    bounds = [[dest_lat, dest_lon]]

    folium.Marker(
        [dest_lat, dest_lon],
        popup="<b>Área industrial de Almussafes</b><br>Destino laboral del piloto",
        tooltip="Área industrial de Almussafes",
        icon=folium.Icon(color="black", icon="briefcase", prefix="fa"),
    ).add_to(route_map)

    for _, row in trips.iterrows():
        bounds.append([float(row["lat"]), float(row["lon"])])
        if row["ruta_caliente"]:
            color = TEXT
            label = "Ruta caliente"
            weight = 4
        elif row["moto_destino"]:
            color = AMBER
            label = "Ruta con moto"
            weight = 3
        elif row["parking"]:
            color = PRIMARY
            label = "Ruta con parking"
            weight = 3
        else:
            color = MUTED
            label = "Ruta normal"
            weight = 3

        popup_html = f"""
        <div style="font-family: Inter, Arial; min-width: 250px;">
            <b>{row['origen']} → Almussafes</b><br>
            {row['conductor']} · {row.get('turno', 'Turno mañana')}<br><br>
            <b>Salida</b>: {row['hora_salida']} desde {row.get('punto_recogida', row['origen'])}<br>
            <b>Llegada</b>: {row['hora_llegada']} · {row.get('zona_destino', 'Área industrial')}<br>
            <b>Plazas</b>: {row['plazas_disponibles']} libres · {row.get('plazas_reservadas', row['ocupacion_actual'])} reservadas<br>
            <b>Precio</b>: {row['precio']:.2f} € · <b>CO2</b>: {row['co2_evitado']} kg<br><br>
            <b>Cómo llegar al punto de recogida</b><br>
            Desde {row['origen']}: {row.get('pickup_access_mode', 'a pie')} durante {row.get('pickup_access_km', 0.8):.1f} km ({row.get('pickup_access_minutes', 8)} min).<br>
            Después: coche compartido hasta {row['parking']}.<br>
            Tipo: {label}
        </div>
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
            opacity=0.82,
            tooltip=f"{row['origen']} → Almussafes · {label}",
            popup=popup,
        ).add_to(route_map)

    for name, data in parkings.items():
        bounds.append([float(data["lat"]), float(data["lon"])])
        folium.CircleMarker(
            [float(data["lat"]), float(data["lon"])],
            radius=8,
            color=TEXT,
            fill=True,
            fill_color=PRIMARY,
            fill_opacity=0.95,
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
        ).add_to(route_map)

    for name, data in moto_hubs.items():
        bounds.append([float(data["lat"]), float(data["lon"])])
        folium.CircleMarker(
            [float(data["lat"]), float(data["lon"])],
            radius=9,
            color=TEXT,
            fill=True,
            fill_color=PRIMARY,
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
    <div style="position: fixed; bottom: 34px; left: 34px; z-index: 9999; background: {PANEL}; padding: 12px 14px; border: 1px solid {BORDER}; border-radius: 14px; box-shadow: 0 10px 24px rgba(17,17,17,.12); font-size: 13px;">
        <b>Capas del piloto</b><br>
        <span style="color:{TEXT};">●</span> Ruta caliente<br>
        <span style="color:{AMBER};">●</span> Ruta con moto<br>
        <span style="color:{PRIMARY};">●</span> Parking incluido<br>
        <span style="color:{PRIMARY_DARK};">●</span> Parkings<br>
        <span style="color:{SUCCESS};">●</span> Hubs de moto
    </div>
    """
    route_map.get_root().html.add_child(folium.Element(legend))
    if len(bounds) > 1:
        route_map.fit_bounds(bounds, padding=(25, 25))
    map_html = route_map.get_root().render()
    components.html(map_html, height=640, scrolling=False)

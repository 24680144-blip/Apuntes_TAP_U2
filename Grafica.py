import matplotlib.pyplot as plt
import flet as ft
import flet_charts as fch 
import random

def generar_figura(titulo, color_hex, tipo="bar"):
    plt.close('all')
    
    fig, ax = plt.subplots(figsize=(4, 3))
    fig.patch.set_facecolor('#1a1c1e')
    ax.set_facecolor('#1a1c1e')
    
    labels = ["A", "B", "C", "D", "E"]
    values = [random.randint(10, 80) for _ in range(5)]

    if tipo == "bar":
        ax.bar(labels, values, color=color_hex)
    elif tipo == "scatter":
        x = [random.random() for _ in range(20)]
        y = [random.random() for _ in range(20)]
        ax.scatter(x, y, color=color_hex, s=100, alpha=0.7)
    elif tipo == "pie":
        ax.pie(values, labels=labels, colors=[color_hex, "#444444", "#666666", "#888888", "#aaaaaa"], 
               textprops={'color':"w"})
    elif tipo == "line":
        ax.plot(labels, values, color=color_hex, marker='o', linewidth=2)

    ax.set_title(titulo, color="white", weight="bold")
    ax.tick_params(colors='white')
    
    for spine in ax.spines.values():
        spine.set_color('white')
    
    plt.tight_layout()
    return fig

def main(page: ft.Page):
    page.title = "Dashboard TAP - Matplotlib & flet_charts"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#1a1c1e"
    page.padding = 20

    tablero = ft.GridView(
        expand=True,
        runs_count=2,
        spacing=20,
        run_spacing=20,
        child_aspect_ratio=1.2,
    )

    config_graficos = [
        ("Ventas Mensuales", "#42a5f5", "bar"),
        ("Correlación Datos", "#66bb6a", "scatter"),
        ("Distribución Stock", "#ef5350", "pie"),
        ("Tendencia Anual", "#ffca28", "line")
    ]

    def cargar_tablero():
        tablero.controls.clear()
        for titulo, color, tipo in config_graficos:
            fig = generar_figura(titulo, color, tipo)
            
            contenedor = ft.Container(
                content=fch.MatplotlibChart(figure=fig, expand=True), 
                bgcolor=ft.Colors.WHITE_10, 
                border_radius=12,
                padding=10,
                border=ft.Border.all(1, ft.Colors.WHITE_24), 
            )
            tablero.controls.append(contenedor)
        page.update()

    def al_refrescar(e):
        cargar_tablero()

    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.REFRESH_ROUNDED,
        bgcolor=ft.Colors.BLUE_ACCENT_700,
        on_click=al_refrescar,
        tooltip="Actualizar Datos"
    )

    cargar_tablero()

    page.add(
        ft.Row([
            ft.Icon(ft.Icons.DASHBOARD, color="blue"),
            ft.Text("Dashboard TAP - Versión 0.82.0", size=24, weight="bold"),
        ]),
        ft.Divider(color=ft.Colors.WHITE_24),
        tablero
    )

if __name__ == "__main__":
    ft.app(target=main)
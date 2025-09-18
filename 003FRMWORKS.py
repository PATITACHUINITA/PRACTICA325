import flet as ft
import math
def main (page: ft.Page ):
    # Configuracion de la ventana
    page.title = "Calculadora Simple"
    page.bgcolor = ft.Colors.BLUE_800

titulo = ft.Text(
    "Calculadora Básica",
    size=28,
    color=ft.Colors.YELLOW_100
    text_align="center",
    weight="bold"
)

num1 = ft.TextField(
    label="Numero 1",
    width=200,
    text_style=ft.TextStyle(color=ft.Colors.YELLOW_100)
)
num2 = ft.TextField(
    label="Numero 2",
    width=200,
    text_style=ft.TextStyle(color=ft.Colors.YELLOW_100)
)

resultado = ft.Text(
    value="Resultado: ",
    size=20,
    color=ft.Colors.YEllOW_100,
    text_align="center"
)
info - ft.Container(
    content-ft.Text(
        "Para el botón porcentaje: el campo de arriba es el numero base y el de abajo es el porcentaje (s)que quieres calcular,",
        size=13,
        color=ft.colors.YELLOW_100,
        text_align="center",
        italic=True,
        max_lines=2,
        Overflow="clip"
    )
    aligment=ft.aligment.contor,
    width=400,
    padding=5
)
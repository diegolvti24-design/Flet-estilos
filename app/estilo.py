import flet as ft
def main(page:ft.Page):
    page.title="Flet - estructuras"
    page.window.min_width=900
    page.window.min_height=600

    #Manejo de estilos
    estilo_texto=ft.TextStyle(
        bgcolor="#F52768", #color de fondo
        color="#F59F27", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Verdana", 
        size=14
    )

    estilo_texto2=ft.TextStyle(
        bgcolor="#EBF527", 
        color="#BEF527",
        weight=ft.FontWeight.W_100,
        font_family="Aptos",
        size=32
    )

    estilo_texto3=ft.TextStyle(
        bgcolor="#27D6F5",
        color="#27F5C8",
        weight=ft.FontWeight.W_900,
        font_family="Times New Roman",
        size=16
    )

    #se crean los componentes
    #texto con aplicación de textos
    texto1=ft.Text("Arriba", style=estilo_texto)
    texto2=ft.Text("Medio", style=estilo_texto2) #crea otros estilos para texto2
    texto3=ft.Text ("Abajo", style=estilo_texto3) #crea otros estilos para texto3
    page.add(texto1,texto2,texto3)

ft.app(target=main)
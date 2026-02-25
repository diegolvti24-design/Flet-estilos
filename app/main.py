import flet as ft

def main(page:ft.Page):
    page.title="Prueba 1"
    page.window.min_width=600
    page.window.min_height=400

    texto1=ft.Text("Hola mundo desde flet")
    page.add(texto1)
    
if __name__ == "__main__":
    ft.app(target=main)
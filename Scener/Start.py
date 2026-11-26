import flet as ft


def show_start(page, button_style, go_to_academy):
    page.controls.clear()
    page.add(
        ft.Stack(
            expand=True,
            fit=ft.StackFit.EXPAND,
            alignment=ft.Alignment.CENTER,
            controls=[
                ft.Image(src="assets/academy.png", fit=ft.BoxFit.COVER),
                ft.Container(
                    bgcolor=ft.Colors.BLACK_54,
                    padding=25,
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text("Träningsakademin", size=32),
                            ft.Text("Välkommen till ditt äventyr!"),
                            ft.Button(
                                "Starta",
                                on_click=go_to_academy,
                                style=button_style,
                            ),
                        ],
                        spacing=20,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                ),
            ],
        )
    )
    page.update()
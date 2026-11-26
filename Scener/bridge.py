import flet as ft


def show_bridge(page, button_style, cross_bridge, go_to_academy, message=""):
    page.controls.clear()
    page.add(
        ft.Stack(
            expand=True,
            fit=ft.StackFit.EXPAND,
            alignment=ft.Alignment.CENTER,
            controls=[
                ft.Image(src="assets/bridge.png", fit=ft.BoxFit.COVER),
                ft.Container(
                    bgcolor=ft.Colors.BLACK_54,
                    padding=25,
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text("Bron", size=28),
                            ft.Text("En vandrare står vid bron."),
                            ft.Text(message),
                            ft.Button(
                                "Försök gå över",
                                on_click=cross_bridge,
                                style=button_style,
                            ),
                            ft.Button(
                                "Tillbaka till akademin",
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
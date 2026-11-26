import flet as ft


def show_forest(page, button_style, go_to_ruin, go_to_bridge):
    page.controls.clear()
    page.add(
        ft.Stack(
            expand=True,
            fit=ft.StackFit.EXPAND,
            alignment=ft.Alignment.CENTER,
            controls=[
                ft.Image(src="assets/forest.png", fit=ft.BoxFit.COVER),
                ft.Container(
                    bgcolor=ft.Colors.BLACK_54,
                    padding=25,
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text("Skogen", size=28),
                            ft.Text(
                                "Du har kommit över bron och gått in i skogen."
                            ),
                            ft.Button(
                                "Gå till ruinen",
                                on_click=go_to_ruin,
                                style=button_style,
                            ),
                            ft.Button(
                                "Tillbaka till bron",
                                on_click=go_to_bridge,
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
import flet as ft


def show_academy(page, player, button_style, train, go_to_bridge, go_to_start):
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
                            ft.Text("Träningsakademin", size=28),
                            ft.Text(f"Din styrka: {player['strength']}"),
                            ft.Text(f"Träningspass: {player['counter']}"),
                            ft.Button(
                                "Träna",
                                on_click=train,
                                style=button_style,
                            ),
                            ft.Button(
                                "Gå till bron",
                                on_click=go_to_bridge,
                                style=button_style,
                            ),
                            ft.Button(
                                "Till startsidan",
                                on_click=go_to_start,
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
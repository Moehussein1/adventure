import flet as ft


def show_forest(page, player, button_style, help_traveler, go_to_ruin, go_to_bridge):
    if player["helped_traveler"]:
        text = "Du har redan hjälpt vandraren."
    else:
        text = "En skadad vandrare ber om hjälp."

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
                            ft.Text(text),
                            ft.Button(
                                "Hjälp vandraren (+5 poäng)",
                                on_click=help_traveler,
                                style=button_style,
                                disabled=player["helped_traveler"],
                            ),
                            ft.Button(
                                "Fortsätt till ruinen",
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
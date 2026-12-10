import flet as ft


def show_ruin(page, button_style, search_ruin, leave_ruin, go_to_forest):
    page.controls.clear()
    page.add(
        ft.Stack(
            expand=True,
            fit=ft.StackFit.EXPAND,
            alignment=ft.Alignment.CENTER,
            controls=[
                ft.Image(src="assets/ruin.png", fit=ft.BoxFit.COVER),
                ft.Container(
                    bgcolor=ft.Colors.BLACK_54,
                    padding=25,
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text("Ruinen", size=28),
                            ft.Text("Du hittar en gammal ruin i skogen."),
                            ft.Button(
                                "Undersök ruinen",
                                on_click=search_ruin,
                                style=button_style,
                            ),
                            ft.Button(
                                "Lämna ruinen",
                                on_click=leave_ruin,
                                style=button_style,
                            ),
                            ft.Button(
                                "Tillbaka till skogen",
                                on_click=go_to_forest,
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
import flet as ft


def show_ending(page, player, button_style, restart):
    page.controls.clear()
    page.add(
        ft.Column(
            controls=[
                ft.Text("Äventyret är slut!", size=28),
                ft.Text(f"Du fick {player['points']} poäng."),
                ft.Button(
                    "Börja om",
                    on_click=restart,
                    style=button_style,
                ),
            ],
            spacing=20,
        )
    )
    page.update()
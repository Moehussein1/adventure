import flet as ft


def show_ending(page, player, button_style, restart):
    if player["points"] >= 10:
        ending_message = "Du undersökte ruinen och hittade en skatt!"
    else:
        ending_message = "Du lämnade ruinen utan att undersöka den."

    page.controls.clear()
    page.add(
        ft.Column(
            controls=[
                ft.Text("Äventyret är slut!", size=28),
                ft.Text(ending_message),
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
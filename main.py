import flet as ft
import shop


def main(page: ft.Page):
    page.title = "Träningsakademin"
    page.padding = 30

    player = {
        "strength": 34,
        "counter": 0,
    }

    def show_start(e=None):
        page.controls.clear()
        page.add(
            ft.Column(
                controls=[
                    ft.Text("Träningsakademin", size=32),
                    ft.Text("Välkommen till ditt äventyr!"),
                    ft.Button("Starta", on_click=show_academy),
                ],
                spacing=20,
            )
        )
        page.update()

    def show_academy(e=None):
        page.controls.clear()
        page.add(
            ft.Column(
                controls=[
                    ft.Text("Träningsakademin", size=28),
                    ft.Text(f"Din styrka: {player['strength']}"),
                    ft.Text(f"Träningspass: {player['counter']}"),
                    ft.Button("Träna", on_click=train),
                    ft.Button("Till startsidan", on_click=show_start),
                ],
                spacing=20,
            )
        )
        page.update()

    def train(e):
        player["strength"], player["counter"] = shop.LearningAcademy(
            player["strength"],
            player["counter"],
        )
        show_academy()

    show_start()


ft.run(main)
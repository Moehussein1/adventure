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
                    ft.Button("Gå till bron", on_click=show_bridge),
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

    def show_bridge(e=None, message=""):
        page.controls.clear()
        page.add(
            ft.Column(
                controls=[
                    ft.Text("Bron", size=28),
                    ft.Text("En vandrare står vid bron."),
                    ft.Text(message),
                    ft.Button("Försök gå över", on_click=cross_bridge),
                    ft.Button("Tillbaka till akademin", on_click=show_academy),
                ],
                spacing=20,
            )
        )
        page.update()

    def cross_bridge(e):
        if player["strength"] >= 50:
            show_bridge(message="Du lyckas gå över bron!")
        else:
            show_bridge(message="Du är inte tillräckligt stark ännu. Träna mer!")

    show_start()


ft.run(main)
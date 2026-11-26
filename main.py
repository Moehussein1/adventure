import flet as ft
import shop
import story


def main(page: ft.Page):
    page.title = "Träningsakademin"
    page.padding = 0

    player = {
        "strength": 34,
        "counter": 0,
        "points": 0,
    }

    button_style = ft.ButtonStyle(
        bgcolor=ft.Colors.GREEN_800,
        color=ft.Colors.WHITE,
        shape=ft.RoundedRectangleBorder(radius=12),
        padding=ft.Padding.symmetric(vertical=12, horizontal=24),
        elevation=3,
        text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD),
    )

    def show_start(e=None):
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
                                    on_click=show_academy,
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

    def show_academy(e=None):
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
                                    on_click=show_bridge,
                                    style=button_style,
                                ),
                                ft.Button(
                                    "Till startsidan",
                                    on_click=show_start,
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

    def train(e):
        player["strength"], player["counter"] = shop.LearningAcademy(
            player["strength"],
            player["counter"],
        )
        show_academy()

    def show_bridge(e=None, message=""):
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
                                    on_click=show_academy,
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

    def cross_bridge(e):
        if story.can_cross_bridge(player["strength"]):
            show_forest()
        else:
            show_bridge(message="Du är inte tillräckligt stark ännu. Träna mer!")

    def show_forest(e=None):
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
                                    on_click=show_ruin,
                                    style=button_style,
                                ),
                                ft.Button(
                                    "Tillbaka till bron",
                                    on_click=show_bridge,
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

    def search_ruin(e):
        player["points"] = story.add_ruin_points(player["points"])
        show_ending()

    def show_ending(e=None):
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

    def restart(e):
        player["strength"] = 34
        player["counter"] = 0
        player["points"] = 0
        show_start()

    def show_ruin(e=None):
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
                                    "Tillbaka till skogen",
                                    on_click=show_forest,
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

    show_start()


ft.run(main)
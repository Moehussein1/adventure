import flet as ft
import shop
import story
from Scener.Start import show_start
from Scener.academy import show_academy
from Scener.bridge import show_bridge as bridge_scene
from Scener.forest import show_forest as forest_scene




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

    def open_academy(e=None):
        show_academy(
            page,
            player,
            button_style,
            train,
            open_bridge,
            open_start,
        )
    def open_bridge(e=None, message=""):
        bridge_scene(
            page,
            button_style,
            cross_bridge,
            open_academy,
            message,
        )

    def open_start(e=None):
        show_start(page, button_style, open_academy)

    def open_forest(    e=None):
        forest_scene(page, button_style, show_ruin, open_bridge)

    def train(e):
        player["strength"], player["counter"] = shop.LearningAcademy(
            player["strength"],
            player["counter"],
        )
        open_academy()

    def cross_bridge(e):
        if story.can_cross_bridge(player["strength"]):
            open_forest()
        else:
            open_bridge(message="Du är inte tillräckligt stark ännu. Träna mer!")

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
        open_start()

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
                                    on_click=open_forest,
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

    open_start()


ft.run(main)
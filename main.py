import flet as ft
import shop
import story
from Scener.Start import show_start
from Scener.academy import show_academy
from Scener.bridge import show_bridge as bridge_scene
from Scener.forest import show_forest as forest_scene
from Scener.ruin import show_ruin as ruin_scene
from Scener.ending import show_ending as ending_scene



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

    def open_forest(e=None):
        forest_scene(page, button_style, open_ruin, open_bridge)

    def open_ruin(e=None):
            ruin_scene(page, button_style, search_ruin, open_forest)

    def open_ending(e=None):
        ending_scene(page, player, button_style, restart)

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
        open_ending()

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
    open_start()


ft.run(main)
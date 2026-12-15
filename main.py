
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from random import choice

class BharatGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.player_x = 0
        self.enemy_x = 0
        self.enemy_y = 0
        self.score = 0
        self.speed = 5
        self.direction = 0
        self.over = False
        self.ready = False

        self.score_label = Label(
            text="SCORE: 0",
            font_size="24sp",
            bold=True,
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={"top": 1, "center_x": .5}
        )
        self.add_widget(self.score_label)

        self.left_btn = Button(
            text="LEFT",
            font_size="24sp",
            size_hint=(.42, None),
            height=75,
            pos_hint={"x": .04, "y": .02}
        )
        self.left_btn.bind(
            on_press=lambda *a: self.move(-1),
            on_release=lambda *a: self.move(0)
        )
        self.add_widget(self.left_btn)

        self.right_btn = Button(
            text="RIGHT",
            font_size="24sp",
            size_hint=(.42, None),
            height=75,
            pos_hint={"right": .96, "y": .02}
        )
        self.right_btn.bind(
            on_press=lambda *a: self.move(1),
            on_release=lambda *a: self.move(0)
        )
        self.add_widget(self.right_btn)

        self.restart_btn = Button(
            text="RESTART",
            font_size="22sp",
            size_hint=(.5, None),
            height=65,
            pos_hint={"center_x": .5, "center_y": .5},
            opacity=0,
            disabled=True
        )
        self.restart_btn.bind(on_press=self.restart)
        self.add_widget(self.restart_btn)

        Clock.schedule_interval(self.update, 1/60)

    def on_size(self, *args):
        if self.width > 0 and self.height > 0 and not self.ready:
            self.ready = True
            self.restart()

    def move(self, value):
        if not self.over:
            self.direction = value

    def restart(self, *args):
        self.score = 0
        self.speed = 5
        self.direction = 0
        self.over = False
        self.player_x = self.width / 2 - 22
        self.enemy_x = self.width * .30
        self.enemy_y = self.height + 100
        self.score_label.text = "SCORE: 0"
        self.restart_btn.opacity = 0
        self.restart_btn.disabled = True
        self.draw()

    def update(self, dt):
        if not self.ready or self.over:
            return

        self.player_x += self.direction * 7
        self.player_x = max(
            self.width * .20,
            min(self.player_x, self.width * .80 - 44)
        )

        self.enemy_y -= self.speed

        if self.enemy_y < -100:
            self.enemy_y = self.height + 100
            self.enemy_x = choice([
                self.width * .28,
                self.width * .60
            ])
            self.score += 1
            self.speed += .2
            self.score_label.text = f"SCORE: {self.score}"

        if (
            abs(self.player_x - self.enemy_x) < 40
            and abs(100 - self.enemy_y) < 65
        ):
            self.over = True
            self.direction = 0
            self.score_label.text = f"GAME OVER! SCORE: {self.score}"
            self.restart_btn.opacity = 1
            self.restart_btn.disabled = False

        self.draw()

    def draw(self):
        self.canvas.before.clear()

        with self.canvas.before:
            Color(.1, .5, .1)
            Rectangle(pos=self.pos, size=self.size)

            Color(.18, .18, .18)
            Rectangle(
                pos=(self.width*.18, 0),
                size=(self.width*.64, self.height)
            )

            Color(1, 1, 1)
            for y in range(0, int(self.height), 100):
                Rectangle(
                    pos=(self.width/2-3, y),
                    size=(6, 50)
                )

            Color(0, .3, 1)
            Rectangle(pos=(self.player_x, 100), size=(44, 75))
            Color(.5, .8, 1)
            Rectangle(pos=(self.player_x+7, 140), size=(30, 22))

            Color(1, .1, .1)
            Rectangle(pos=(self.enemy_x, self.enemy_y), size=(44, 75))
            Color(1, .7, .5)
            Rectangle(pos=(self.enemy_x+7, self.enemy_y+40), size=(30, 22))


class BharatCarApp(App):
    def build(self):
        return BharatGame()

BharatCarApp().run()

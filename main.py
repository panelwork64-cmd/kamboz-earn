from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class KambozEarn(App):

    def build(self):
        Window.clearcolor = (0.04, 0.06, 0.05, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        layout.add_widget(Label(
            text="[b]KAMBOZ EARN[/b]",
            markup=True,
            font_size=30,
            color=(0.2, 1, 0.4, 1)
        ))

        layout.add_widget(Label(
            text="Welcome to Kamboz Earn",
            font_size=20
        ))

        for name in ["Explore Products", "My Wallet",
                     "My Orders", "My Profile"]:
            layout.add_widget(Button(
                text=name,
                font_size=18
            ))

        return layout

KambozEarn().run()

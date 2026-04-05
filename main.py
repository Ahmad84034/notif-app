from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock

class MainLayout(BoxLayout):
    def show_notification(self):
        name = self.ids.name_input.text
        amount = self.ids.amount_input.text
        time = self.ids.time_input.text

        self.ids.notif.opacity = 1
        self.ids.notif_text.text = f"تحويل دفع لصديق: {name}"
        self.ids.notif_amount.text = f"ILS {amount}"
        self.ids.notif_time.text = time

        Clock.schedule_once(self.hide_notification, 5)

    def hide_notification(self, dt):
        self.ids.notif.opacity = 0

class MyApp(App):
    def build(self):
        return MainLayout()

MyApp().run()
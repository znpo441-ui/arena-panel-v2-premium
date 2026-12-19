
import os
import json
import platform
import webbrowser

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup


Window.clearcolor = (0.025, 0.025, 0.025, 1)


class Arena(App):

    RED = (0.85, 0.02, 0.06, 1)
    BLACK = (0.07, 0.07, 0.07, 1)
    WHITE = (1, 1, 1, 1)

    def build(self):
        self.title = "ARENA PANEL V2 PREMIUM"
        self.config_path = os.path.join(
            self.user_data_dir, "configs.json"
        )
        self.export_path = os.path.join(
            self.user_data_dir, "ARENA_CONFIGS.json"
        )

        self.configs = self.load_configs()
        self.last_config = None
        self.sm = ScreenManager()

        pages = [
            ("home", self.home),
            ("sens", self.sens),
            ("configs", self.config_page),
            ("boost", self.boost),
            ("device", self.device),
            ("premium", self.premium)
        ]

        for name, function in pages:
            self.sm.add_widget(function(name))

        self.sm.current = "home"
        return self.sm

    # ---------- GENERAL ----------

    def load_configs(self):
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}

    def save_configs(self):
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(
                self.configs, f,
                indent=4, ensure_ascii=False
            )

    def message(self, title, msg):
        content = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )
        content.add_widget(Label(text=msg))
        close = Button(
            text="OK",
            size_hint_y=None,
            height=45,
            background_normal="",
            background_color=self.RED
        )
        content.add_widget(close)

        popup = Popup(
            title=title,
            content=content,
            size_hint=(0.85, 0.4)
        )
        close.bind(on_release=popup.dismiss)
        popup.open()

    def label(self, text, height=45, size=16):
        return Label(
            text=text,
            color=self.WHITE,
            font_size=size,
            size_hint_y=None,
            height=height,
            halign="center",
            valign="middle"
        )

    def button(self, text, callback):
        b = Button(
            text=text,
            size_hint_y=None,
            height=50,
            background_normal="",
            background_color=self.RED,
            color=self.WHITE,
            font_size=15
        )
        b.bind(on_release=callback)
        return b

    def field(self, hint, value=""):
        return TextInput(
            hint_text=hint,
            text=str(value),
            multiline=False,
            size_hint_y=None,
            height=46,
            foreground_color=self.WHITE,
            background_color=self.BLACK,
            cursor_color=self.RED,
            padding=[10, 12]
        )

    def spinner(self, values, selected):
        return Spinner(
            text=selected,
            values=values,
            size_hint_y=None,
            height=46,
            background_normal="",
            background_color=self.RED,
            color=self.WHITE
        )

    def page(self, name, title):
        screen = Screen(name=name)
        scroll = ScrollView()

        box = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10,
            size_hint_y=None
        )
        box.bind(minimum_height=box.setter("height"))

        box.add_widget(self.label(
            "ARENA PANEL V2 PREMIUM", 55, 21
        ))
        box.add_widget(self.label(title, 45, 18))

        scroll.add_widget(box)
        screen.add_widget(scroll)

        return screen, box

    def go_home(self, instance):
        self.sm.current = "home"

    # ---------- HOME ----------

    def home(self, name):
        screen, box = self.page(name, "MAIN MENU")

        box.add_widget(self.label(
            "WELCOME TO ARENA", 65, 22
        ))

        items = [
            ("AUTO SENS", "sens"),
            ("CONFIG MAKER", "configs"),
            ("BOOST MODE", "boost"),
            ("DEVICE INFO", "device"),
            ("PREMIUM PANEL", "premium")
        ]

        for title, target in items:
            box.add_widget(self.button(
                title,
                lambda instance, p=target:
                setattr(self.sm, "current", p)
            ))

        box.add_widget(self.label(
            "FREE FIRE  |  FREE FIRE MAX", 55, 14
        ))
        box.add_widget(self.label(
            "Sensitivity suggestions are not guaranteed settings.",
            65, 12
        ))

        return screen

    # ---------- AUTO SENS ----------

    def sens(self, name):
        screen, box = self.page(name, "AUTO SENS")

        self.phone = self.field("Phone Model")
        self.ram = self.field("RAM (GB)", "6")
        self.storage = self.field("Storage (GB)", "128")
        self.refresh = self.field("Refresh Rate (Hz)", "60")

        for item in [
            self.phone, self.ram,
            self.storage, self.refresh
        ]:
            box.add_widget(item)

        self.game = self.spinner(
            ["Free Fire", "Free Fire MAX"],
            "Free Fire"
        )
        self.style = self.spinner(
            ["Close Range", "Long Range", "Balanced"],
            "Balanced"
        )
        self.fingers = self.spinner(
            ["2", "3", "4", "5", "6"], "3"
        )

        box.add_widget(self.label("GAME"))
        box.add_widget(self.game)
        box.add_widget(self.label("PLAY STYLE"))
        box.add_widget(self.style)
        box.add_widget(self.label("FINGERS"))
        box.add_widget(self.fingers)

        self.result = self.label(
            "Your sensitivity will appear here.",
            250, 15
        )
        box.add_widget(self.result)

        box.add_widget(self.button(
            "GENERATE SENS", self.generate
        ))

        self.config_name = self.field(
            "Config Name", "My Config"
        )
        box.add_widget(self.config_name)

        box.add_widget(self.button(
            "SAVE CONFIG", self.save_current
        ))
        box.add_widget(self.button(
            "BACK TO HOME", self.go_home
        ))

        return screen

    def generate(self, instance):
        try:
            ram = int(self.ram.text)
            storage = int(self.storage.text)
            refresh = int(self.refresh.text)
            fingers = int(self.fingers.text)

            if not (1 <= ram <= 128):
                raise ValueError
            if not (1 <= storage <= 2048):
                raise ValueError
            if not (30 <= refresh <= 360):
                raise ValueError
            if not (2 <= fingers <= 6):
                raise ValueError

            if self.style.text == "Close Range":
                base = 178
            elif self.style.text == "Long Range":
                base = 125
            else:
                base = 153

            base += min(12, (ram - 4) * 2)
            base += (fingers - 3) * 3

            if refresh >= 90:
                base += 3

            if self.game.text == "Free Fire MAX":
                base -= 4

            base = max(80, min(195, base))

            values = {
                "General": base,
                "Red Dot": base - 8,
                "2X Scope": base - 18,
                "4X Scope": base - 30,
                "Sniper Scope": base - 48,
                "Free Look": base - 20
            }

            dpi = 390 + ram * 8 + fingers * 3
            fire = 48 + fingers * 2

            self.last_config = {
                "Phone": self.phone.text,
                "RAM": ram,
                "Storage": storage,
                "Refresh Rate": refresh,
                "Game": self.game.text,
                "Style": self.style.text,
                "Fingers": fingers,
                "Sensitivity": values,
                "DPI": dpi,
                "Fire Button": fire
            }

            result = "SENSITIVITY\n\n"

            for key, value in values.items():
                result += f"{key}: {value}\n"

            result += (
                f"\nDPI: {dpi}"
                f"\nFire Button: {fire}%"
                "\n\nTest and adjust these suggestions."
            )

            self.result.text = result

        except ValueError:
            self.result.text = (
                "ERROR: Enter valid numbers.\n"
                "Check RAM, storage, refresh rate and fingers."
            )

    def save_current(self, instance):
        if not self.last_config:
            self.result.text = "Generate sensitivity first!"
            return

        name = self.config_name.text.strip()

        if not name:
            name = "My Config"

        self.configs[name] = self.last_config
        self.save_configs()
        self.result.text += "\n\nCONFIG SAVED!"

    # ---------- CONFIG MAKER ----------

    def config_page(self, name):
        screen, box = self.page(name, "CONFIG MAKER")

        self.config_list = self.label(
            "Saved configs will appear here.",
            220, 13
        )
        box.add_widget(self.config_list)

        self.selected_config = self.spinner(
            ["No configs"], "No configs"
        )
        box.add_widget(self.selected_config)

        box.add_widget(self.button(
            "REFRESH CONFIG LIST", self.refresh_configs
        ))
        box.add_widget(self.button(
            "SHOW SELECTED CONFIG", self.show_selected
        ))

        self.new_name = self.field("New config name")
        box.add_widget(self.new_name)

        box.add_widget(self.button(
            "RENAME SELECTED", self.rename_config
        ))
        box.add_widget(self.button(
            "DELETE SELECTED", self.delete_selected
        ))
        box.add_widget(self.button(
            "DELETE ALL", self.delete_configs
        ))
        box.add_widget(self.button(
            "EXPORT JSON", self.export_configs
        ))

        self.import_path = self.field(
            "JSON file path to import"
        )
        box.add_widget(self.import_path)

        box.add_widget(self.button(
            "IMPORT JSON", self.import_configs
        ))
        box.add_widget(self.button(
            "BACK TO HOME", self.go_home
        ))

        self.refresh_configs(None)
        return screen

    def refresh_configs(self, instance):
        names = list(self.configs.keys())

        if names:
            self.selected_config.values = names
            if self.selected_config.text not in names:
                self.selected_config.text = names[0]
            self.config_list.text = (
                "Saved configs: " + str(len(names))
            )
        else:
            self.selected_config.values = ["No configs"]
            self.selected_config.text = "No configs"
            self.config_list.text = "No saved configs."

    def show_selected(self, instance):
        name = self.selected_config.text

        if name not in self.configs:
            self.config_list.text = "Config not found."
            return

        self.config_list.text = json.dumps(
            self.configs[name],
            indent=2,
            ensure_ascii=False
        )

    def rename_config(self, instance):
        old = self.selected_config.text
        new = self.new_name.text.strip()

        if old not in self.configs:
            self.message("ERROR", "Select a config first.")
            return

        if not new:
            self.message("ERROR", "Enter a new name.")
            return

        if new in self.configs:
            self.message("ERROR", "That name already exists.")
            return

        self.configs[new] = self.configs.pop(old)
        self.save_configs()
        self.refresh_configs(None)
        self.selected_config.text = new
        self.message("SUCCESS", "Config renamed.")

    def delete_selected(self, instance):
        name = self.selected_config.text

        if name not in self.configs:
            self.message("ERROR", "Select a config first.")
            return

        del self.configs[name]
        self.save_configs()
        self.refresh_configs(None)
        self.message("SUCCESS", "Config deleted.")

    def delete_configs(self, instance):
        self.configs = {}
        self.save_configs()
        self.refresh_configs(None)
        self.message("SUCCESS", "All configs deleted.")

    def export_configs(self, instance):
        try:
            with open(
                self.export_path, "w", encoding="utf-8"
            ) as f:
                json.dump(
                    self.configs, f,
                    indent=4, ensure_ascii=False
                )

            self.config_list.text = (
                "Exported successfully:\n" + self.export_path
            )
        except Exception as error:
            self.config_list.text = str(error)

    def import_configs(self, instance):
        path = self.import_path.text.strip()

        if not path:
            self.message(
                "IMPORT",
                "Enter the full path of a JSON file."
            )
            return

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, dict):
                raise ValueError("Invalid config file.")

            self.configs.update(data)
            self.save_configs()
            self.refresh_configs(None)
            self.message("SUCCESS", "Configs imported.")

        except Exception as error:
            self.message("IMPORT ERROR", str(error))

    # ---------- BOOST ----------

    def boost(self, name):
        screen, box = self.page(name, "BOOST MODE")

        tips = [
            "Close unnecessary background apps.",
            "Keep enough free storage.",
            "Avoid overheating your phone.",
            "Use graphics suitable for your device.",
            "Check battery saver settings.",
            "Keep the game updated.",
            "Avoid unknown booster applications."
        ]

        for tip in tips:
            box.add_widget(self.label(
                "✓ " + tip, 55, 14
            ))

        box.add_widget(self.label(
            "These are safety tips, not guaranteed FPS boosts.",
            70, 13
        ))

        box.add_widget(self.button(
            "BACK TO HOME", self.go_home
        ))

        return screen

    # ---------- DEVICE INFO ----------

    def device(self, name):
        screen, box = self.page(name, "DEVICE INFO")

        box.add_widget(self.label(
            "Platform: " + platform.platform(),
            80, 13
        ))
        box.add_widget(self.label(
            "Python: " + platform.python_version(),
            60, 14
        ))
        box.add_widget(self.label(
            "App data folder:\n" + self.user_data_dir,
            100, 12
        ))
        box.add_widget(self.label(
            "Pydroid may not expose all Android hardware details.",
            80, 13
        ))

        box.add_widget(self.button(
            "BACK TO HOME", self.go_home
        ))

        return screen

    # ---------- PREMIUM ----------

    def premium(self, name):
        screen, box = self.page(name, "PREMIUM PANEL")

        box.add_widget(self.label(
            "ARENA PREMIUM", 60, 22
        ))
        box.add_widget(self.label(
            "PRICE: 34,000 TOMAN", 65, 20
        ))
        box.add_widget(self.label(
            "Telegram: @MMD_FFG", 50, 16
        ))

        box.add_widget(self.button(
            "CONTACT TELEGRAM",
            self.open_telegram
        ))

        box.add_widget(self.label(
            "Payment and activation are manual.",
            70, 13
        ))
        box.add_widget(self.label(
            "This version does not include online login or payment verification.",
            90, 12
        ))

        box.add_widget(self.button(
            "BACK TO HOME", self.go_home
        ))

        return screen

    def open_telegram(self, instance):
        try:
            webbrowser.open("https://t.me/MMD_FFG")
        except Exception:
            self.message(
                "TELEGRAM",
                "Open Telegram and search for @MMD_FFG."
            )


if __name__ == "__main__":
    Arena().run()

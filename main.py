from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.scatter import Scatter
from kivy.metrics import dp
from kivy.core.window import Window

# Dark theme
Window.clearcolor = (0.05, 0.05, 0.05, 1)


# 🔥 HOME SCREEN
class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        title = Label(text="📘 Formula App", font_size='24sp', size_hint_y=0.2)
        layout.add_widget(title)

        btn = Button(text="Class 11 Physics", size_hint_y=0.2)
        btn.bind(on_press=self.open_class)
        layout.add_widget(btn)

        self.add_widget(layout)

    def open_class(self, instance):
        self.manager.current = "chapter"


# 🔥 CHAPTER LIST
class ChapterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        title = Label(text="Select Chapter", font_size='22sp', size_hint_y=0.2)
        layout.add_widget(title)

        btn = Button(text="Motion", size_hint_y=0.2)
        btn.bind(on_press=self.open_chapter)
        layout.add_widget(btn)

        self.add_widget(layout)

    def open_chapter(self, instance):
        self.manager.current = "content"


# 🔥 FORMULA SCREEN (ZOOM + SCROLL LIKE LABU APP)
class ContentScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical')

        title = Label(
            text="Motion",
            size_hint_y=None,
            height=dp(60),
            font_size='22sp',
            bold=True
        )
        layout.add_widget(title)

        scroll = ScrollView()

        scatter = Scatter(
            do_rotation=False,
            do_translation=True,
            do_scale=True  # 👈 pinch zoom
        )

        formulas = """
[b]Chapter: Motion[/b]

1. Velocity = Distance divided by Time  

2. Speed = Total Distance divided by Total Time  

3. Acceleration = Change in Velocity divided by Time  

4. Final velocity = Initial velocity plus Acceleration multiplied by Time  

5. Distance = Initial velocity multiplied by Time plus half multiplied by Acceleration multiplied by Time squared  

6. Final velocity squared = Initial velocity squared plus two multiplied by Acceleration multiplied by Distance  

7. Average velocity = Total displacement divided by Total time  

8. Momentum = Mass multiplied by Velocity  

9. Force = Mass multiplied by Acceleration  

10. Work = Force multiplied by Distance  

11. Power = Work divided by Time  

12. Kinetic Energy = Half multiplied by Mass multiplied by Velocity squared  

13. Potential Energy = Mass multiplied by Gravity multiplied by Height  

14. Pressure = Force divided by Area  

15. Density = Mass divided by Volume  

16. Time period = One divided by Frequency  

17. Frequency = One divided by Time period  

18. Wave speed = Frequency multiplied by Wavelength  

19. Displacement = Final position minus Initial position  

20. Uniform motion = Equal distance in equal intervals of time  

----------------------------

[b]Important Notes:[/b]

• Velocity has direction  
• Speed does not have direction  
• Acceleration can be negative  
• Use SI units always  
"""

        content = Label(
            text=formulas,
            markup=True,
            font_size='18sp',
            size_hint=(None, None),
            text_size=(dp(350), None),
            halign='left',
            valign='top'
        )

        content.bind(texture_size=content.setter('size'))

        scatter.add_widget(content)
        scroll.add_widget(scatter)

        layout.add_widget(scroll)

        self.add_widget(layout)


# 🔥 MAIN APP
class FormulaApp(App):
    def build(self):
        sm = ScreenManager()

        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(ChapterScreen(name="chapter"))
        sm.add_widget(ContentScreen(name="content"))

        return sm


if __name__ == "__main__":
    FormulaApp().run()
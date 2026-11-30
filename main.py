from textual.app import App, ComposeResult
from textual import events, widgets, color

class Input1(widgets.Input):
    def __init__(self):
        super.__init__()

    def on_click(self) -> None:
        self.value = "it_worked?"

class MyApp(App):

    def compose(self) -> ComposeResult:
        yield(Input1())
MyApp().run()
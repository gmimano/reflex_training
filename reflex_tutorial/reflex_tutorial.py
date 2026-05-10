"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config


class State(rx.State):
    """The app state."""
    count: int = 0

    @rx.event
    def increment(self):
        self.count += 1
    
    @rx.event
    def decrement(self):
        self.count -= 1


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex!", size="9"),
            rx.text(
                "Get started by editing ",
                rx.code(f"{config.app_name}/{config.app_name}.py"),
                size="5",
            ),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            spacing="5",
            justify="center",
            min_height="45vh",
        ),
        rx.hstack(
                rx.button("Increment", on_click=State.increment),
                rx.text("Count: ", State.count),
                rx.button("Decrement", on_click=State.decrement),
            )
    )


app = rx.App()
app.add_page(index)

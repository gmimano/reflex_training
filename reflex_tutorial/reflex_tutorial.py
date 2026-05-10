"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx
import dataclasses
from rxconfig import config

@dataclasses.dataclass
class Person(rx.Model):
    name: str
    email: str
    gender: str


class State(rx.State):
    """The app state."""
    people: list[Person] = [
        Person(name="Danilo Sousa", email="danilo@example.com", gender="Male"),
    ]

    def add_people(self, form_data: dict):
        self.people.append(Person(**form_data))


def show_people(person: Person) -> rx.Component:
    return rx.table.row(
        rx.table.cell(person.name),
        rx.table.cell(person.email),
        rx.table.cell(person.gender)
    )

def form():
    return rx.dialog.root(
    rx.dialog.trigger(
        rx.button(
            rx.icon("plus", size=26),
            rx.text("Add User", size="4"),
        ),
    ),
    rx.dialog.content(
        rx.dialog.title(
            "Add New User",
        ),
        rx.dialog.description(
            "Fill the form with the user's info",
        ),
        rx.form(
            # flex is similar to vstack and used to layout the form fields
            rx.flex(
                rx.input(placeholder="User Name", name="name", required=True),
                rx.input(
                    placeholder="user@reflex.dev",
                    name="email",
                ),
                rx.select(
                    ["Male", "Female"],
                    placeholder="Male",
                    name="gender",
                ),
                rx.flex(
                    rx.dialog.close(
                        rx.button(
                            "Cancel",
                            variant="soft",
                            color_scheme="gray",
                        ),
                    ),
                    rx.dialog.close(
                        rx.button("Submit", type="submit"),
                    ),
                    spacing="3",
                    justify="end",
                ),
                direction="column",
                spacing="4",
            ),
            on_submit=State.add_people,
            reset_on_submit=False,
        ),
        # max_width is used to limit the width of the dialog
        max_width="450px",
    ),
)

def index() -> rx.Component:
    return rx.container(
        rx.heading("People List", size="9"),
        form(), # Added the form so you can actually see it!
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell("Name"),
                    rx.table.column_header_cell("Email"),
                    rx.table.column_header_cell("Gender"),
                ),
            ),
            rx.table.body(
                # Logic to iterate through your state
                rx.foreach(State.people, show_people) 
            ),
            variant="surface",
            size="3",
        ), # FIX: Added the missing closing parenthesis for rx.table.root
    )


app = rx.App()
app.add_page(index)

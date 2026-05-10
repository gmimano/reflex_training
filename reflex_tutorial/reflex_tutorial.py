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

    def add_user(self, form_data: dict):
        self.people.append(Person(**form_data))


def show_people(person: Person) -> rx.Component:
    return rx.table.row(
        rx.table.cell(person.name),
        rx.table.cell(person.email),
        rx.table.cell(person.gender)
    )

def form():
    return rx.form(
        rx.vstack(
            rx.input(placeholder="User Name", name="name", required=True),
            rx.input(
                placeholder="user@reflex.dev",
                name="email",
                required=True,
                type="email"
            ),
            rx.select(
                ["Male", "Female"],
                placeholder="Male",
                name="gender",
            ),
            rx.button("Submit", type="submit"),
        ),
        # FIX: Changed add_people to add_user to match your State class
        on_submit=State.add_user, 
        reset_on_submit=True,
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

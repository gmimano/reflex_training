"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx
import dataclasses
from rxconfig import config
from collections import Counter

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

    people_for_graph: list[dict] = []

    def add_people(self, form_data: dict):
        self.people.append(Person(**form_data))
        self.transform_data()

    def transform_data(self):
        gender_count = Counter(person.gender for person in self.people)
        self.people_for_graph = [{
            "name": gender, 
            "value": count
        } for gender, count in gender_count.items()]



def show_people(person: Person) -> rx.Component:
    return rx.table.row(
        rx.table.cell(person.name),
        rx.table.cell(person.email),
        rx.table.cell(person.gender)
    )

def graph():
    return rx.recharts.bar_chart(
        rx.recharts.bar(
            data_key="value",
            stroke=rx.color("accent", 9),
            fill=rx.color("accent", 8),
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        data=State.people_for_graph,
        width="100%",
        height=250,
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
        graph(),
    )


app = rx.App(
        theme=rx.theme(radius="full", accent_color="grass"),

)
app.add_page(
    index,
    title="Customer Data App",
    description="A simple app to manage customer data.",
    on_load=State.transform_data,
)

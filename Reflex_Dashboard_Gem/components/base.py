import reflex as rx
from .navbar import navbar
from .sidebar import sidebar
# from .states import LayoutState

def base_layout(*args) -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.hstack(
            sidebar(),
            rx.container(
                *args,
                padding="2em",
                size="4", # Layout mais largo para gráficos
            ),
            width="100%",
            spacing="0",
        ),
        spacing="0",
        bg="var(--zinc-950)",
        min_height="100vh",
        color="white"
    )
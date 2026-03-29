import reflex as rx

def navbar():
    return rx.flex(
        rx.hstack(
            rx.link(rx.heading("Home", size="4"), href="/", color_scheme="indigo"),
            spacing="4",
        ),
        rx.spacer(),
        # Aqui entra o componente de Login/Logout do reflex-local-auth
        rx.button("Login", variant="soft", color_scheme="indigo"), 
        width="100%",
        padding="1em",
        border_bottom="1px solid var(--gray-5)",
        align="center",
        bg="var(--zinc-950)"
    )
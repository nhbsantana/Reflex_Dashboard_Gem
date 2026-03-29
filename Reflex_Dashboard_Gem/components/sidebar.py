import reflex as rx

# from .states import LayoutState

# from Reflex_Dashboard_Gem.components.states import LayoutState

class LayoutState(rx.State):
    """State to manage the layout, including sidebar visibility."""
    sidebar_open: bool = True

    def toggle_sidebar(self):
        """Toggle the visibility of the sidebar."""
        self.sidebar_open = not self.sidebar_open

def sidebar():
    return rx.vstack(
        rx.button(
            rx.icon(tag="menu"), 
            on_click=LayoutState.toggle_sidebar,
            variant="ghost"
        ),
        rx.vstack(
            rx.link(rx.hstack(rx.icon(tag="layout-dashboard"), rx.cond(LayoutState.sidebar_open, rx.text("Dashboard"))), href="/dashboard"),
            rx.link(rx.hstack(rx.icon(tag="zap"), rx.cond(LayoutState.sidebar_open, rx.text("Bancada"))), href="/bancada"),
            rx.link(rx.hstack(rx.icon(tag="dollar-sign"), rx.cond(LayoutState.sidebar_open, rx.text("Financeiro"))), href="/financeiro"),
            spacing="4",
            align_items="start",
            padding_top="2em",
        ),
        width=rx.cond(LayoutState.sidebar_open, "250px", "80px"),
        height="100vh",
        transition="width 0.3s ease",
        padding="1em",
        bg="var(--zinc-900)",
        border_right="1px solid var(--zinc-800)",
    )
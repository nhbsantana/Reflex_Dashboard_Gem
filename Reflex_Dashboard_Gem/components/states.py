import reflex as rx


class LayoutState(rx.State):
    """State to manage the layout, including sidebar visibility."""
    sidebar_open: bool = True

    def toggle_sidebar(self):
        """Toggle the visibility of the sidebar."""
        self.sidebar_open = not self.sidebar_open
import reflex as rx
from app.components.hero import bonus_banner, top_bar, uid_section
from app.components.packages import (
    diamond_pack_heading,
    features_section,
    packages_section,
    summary_section,
    trust_footer_section,
    trust_heading_section,
)


def index() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            bonus_banner(),
            top_bar(),
            uid_section(),
            diamond_pack_heading(),
            packages_section(),
            summary_section(),
            trust_heading_section(),
            features_section(),
            trust_footer_section(),
            class_name="grid grid-cols-1 lg:grid-cols-12 lg:auto-rows-[1.5rem] lg:gap-3 w-full min-h-screen bg-neutral-950 border-x border-white/5",
        ),
        class_name="font-['Inter'] min-h-screen w-full bg-neutral-950 text-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400..900&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")

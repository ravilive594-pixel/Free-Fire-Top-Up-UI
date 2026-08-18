import reflex as rx
from app.states.topup_state import TopUpState, Package, Feature
from app.components.upi_qr import upi_qr_card
from app.components.payment_proof import payment_proof_card


def package_card(pkg: Package, key: str = "") -> rx.Component:
    return rx.el.button(
        rx.cond(
            pkg["popular"],
            rx.el.span(
                "HOT",
                class_name="absolute top-0 right-0 text-[9px] font-bold tracking-widest text-neutral-900 bg-amber-300 px-2 py-0.5 rounded-bl-lg rounded-tr-2xl",
            ),
            rx.fragment(),
        ),
        rx.el.div(
            rx.icon("gem", class_name="h-5 w-5 text-cyan-300"),
            rx.el.span(
                pkg["tag"],
                class_name="text-[10px] font-bold tracking-[0.15em] text-neutral-500",
            ),
            class_name="flex items-center justify-between w-full",
        ),
        rx.el.p(
            pkg["diamonds"].to_string(),
            class_name="mt-2 text-2xl font-extrabold tracking-tight text-white leading-none",
        ),
        rx.el.p(
            f"+{pkg['bonus']} bonus",
            class_name="text-xs font-semibold text-amber-300",
        ),
        rx.el.div(
            rx.el.span(
                f"₹{pkg['price']:.0f}",
                class_name="text-sm font-bold text-white",
            ),
            rx.el.span(
                f"₹{pkg['old_price']:.0f}",
                class_name="text-xs font-medium text-neutral-500 line-through",
            ),
            class_name="mt-3 flex items-baseline gap-2",
        ),
        on_click=lambda: TopUpState.select_package(pkg["id"]),
        class_name=rx.cond(
            TopUpState.selected_id == pkg["id"],
            "relative overflow-hidden text-left rounded-2xl p-4 border-2 border-cyan-400 bg-cyan-400/10 ring-2 ring-cyan-400/20 transition-all duration-200",
            "relative overflow-hidden text-left rounded-2xl p-4 border border-white/10 bg-neutral-900 hover:border-amber-300/50 hover:bg-neutral-800 transition-all duration-200",
        ),
    )


def diamond_pack_heading() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.icon("layout-grid", class_name="h-4 w-4 text-amber-300"),
            rx.el.h3(
                "SELECT DIAMOND PACK",
                class_name="text-xs font-bold tracking-[0.2em] text-neutral-400",
            ),
            class_name="flex items-center gap-2",
        ),
        rx.el.span(
            "8 packs",
            class_name="text-xs font-semibold text-neutral-500",
        ),
        id="blk-9fb9b15c",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-15 lg:row-span-1 flex items-center justify-between px-5 pt-6",
    )


def packages_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.foreach(
                TopUpState.packages,
                lambda pkg: package_card(pkg, key=pkg["id"].to_string()),
            ),
            class_name="mt-3 grid grid-cols-2 gap-3",
        ),
        id="blk-8aebc7b7",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-16 lg:row-span-4 px-5 pt-6",
    )


def payment_chip(method: str) -> rx.Component:
    return rx.el.button(
        method,
        on_click=lambda: TopUpState.set_payment(method),
        class_name=rx.cond(
            TopUpState.payment == method,
            "px-4 py-2 rounded-full text-xs font-bold border border-amber-300 bg-amber-300/15 text-amber-200 w-fit transition-colors",
            "px-4 py-2 rounded-full text-xs font-bold border border-white/10 bg-neutral-900 text-neutral-400 hover:text-white hover:border-white/25 w-fit transition-colors",
        ),
    )


def summary_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon("receipt", class_name="h-4 w-4 text-cyan-300"),
                rx.el.h3(
                    "ORDER SUMMARY",
                    class_name="text-xs font-bold tracking-[0.2em] text-neutral-400",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.cond(
                TopUpState.has_selection,
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Diamonds",
                            class_name="text-sm font-medium text-neutral-400",
                        ),
                        rx.el.span(
                            TopUpState.selected_package["diamonds"].to_string(),
                            class_name="text-sm font-bold text-white",
                        ),
                        class_name="flex items-center justify-between",
                    ),
                    rx.el.div(
                        rx.el.span(
                            "First top-up bonus",
                            class_name="text-sm font-medium text-neutral-400",
                        ),
                        rx.el.span(
                            f"+{TopUpState.selected_package['bonus']}",
                            class_name="text-sm font-bold text-amber-300",
                        ),
                        class_name="flex items-center justify-between mt-2",
                    ),
                    rx.el.div(
                        rx.el.span(
                            "You save",
                            class_name="text-sm font-medium text-neutral-400",
                        ),
                        rx.el.span(
                            f"₹{TopUpState.savings:.0f}",
                            class_name="text-sm font-bold text-green-400",
                        ),
                        class_name="flex items-center justify-between mt-2",
                    ),
                    rx.el.div(class_name="h-px bg-white/10 my-3"),
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                "Total diamonds",
                                class_name="text-xs font-medium text-neutral-500",
                            ),
                            rx.el.p(
                                TopUpState.total_diamonds.to_string(),
                                class_name="text-xl font-extrabold text-cyan-300 leading-tight",
                            ),
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Amount",
                                class_name="text-xs font-medium text-neutral-500 text-right",
                            ),
                            rx.el.p(
                                f"₹{TopUpState.selected_package['price']:.2f}",
                                class_name="text-xl font-extrabold text-white leading-tight text-right",
                            ),
                        ),
                        class_name="flex items-end justify-between",
                    ),
                    class_name="mt-4",
                ),
                rx.el.div(
                    rx.icon(
                        "shopping-cart", class_name="h-6 w-6 text-neutral-600"
                    ),
                    rx.el.p(
                        "No pack selected yet",
                        class_name="mt-2 text-sm font-semibold text-neutral-400",
                    ),
                    rx.el.p(
                        "Pick a diamond pack above to see your total.",
                        class_name="text-xs font-medium text-neutral-500",
                    ),
                    class_name="mt-4 flex flex-col items-center text-center py-6 rounded-2xl border border-dashed border-white/10",
                ),
            ),
            rx.el.p(
                "Payment method",
                class_name="mt-5 text-sm font-semibold text-neutral-200",
            ),
            rx.el.div(
                rx.foreach(TopUpState.payment_methods, payment_chip),
                class_name="mt-2 flex flex-wrap gap-2",
            ),
            rx.cond(TopUpState.show_upi_qr, upi_qr_card(), rx.fragment()),
            rx.cond(
                TopUpState.show_upi_qr, payment_proof_card(), rx.fragment()
            ),
            rx.el.button(
                rx.icon("zap", class_name="h-4 w-4"),
                rx.cond(
                    TopUpState.has_selection,
                    rx.cond(
                        TopUpState.show_upi_qr,
                        rx.cond(
                            TopUpState.has_proof,
                            "CONFIRM WITH PROOF · TOP UP",
                            "I'VE PAID · TOP UP NOW",
                        ),
                        "TOP UP NOW",
                    ),
                    "SELECT A PACK",
                ),
                on_click=TopUpState.checkout,
                class_name="mt-5 w-full flex items-center justify-center gap-2 py-4 rounded-2xl bg-amber-300 text-neutral-900 font-extrabold tracking-wide hover:bg-amber-200 active:scale-[0.99] transition-all",
            ),
            rx.cond(
                TopUpState.submitted,
                rx.el.div(
                    rx.icon(
                        "circle-check", class_name="h-4 w-4 text-green-400"
                    ),
                    rx.el.p(
                        f"Order confirmed for UID {TopUpState.uid} — delivering {TopUpState.total_diamonds} diamonds.",
                        class_name="text-xs font-semibold text-green-300",
                    ),
                    class_name="mt-3 flex items-start gap-2 p-3 rounded-xl bg-green-500/10 border border-green-500/30",
                ),
                rx.fragment(),
            ),
            class_name="rounded-3xl border border-white/10 bg-neutral-900 p-5",
        ),
        id="blk-6fc71d82",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-26 lg:row-span-5 px-5 pt-6",
    )


def feature_row(item: Feature) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(item["icon"], class_name="h-4 w-4 text-cyan-300"),
            class_name="flex items-center justify-center size-9 rounded-xl bg-cyan-400/10 border border-cyan-400/25 shrink-0",
        ),
        rx.el.div(
            rx.el.p(item["title"], class_name="text-sm font-bold text-white"),
            rx.el.p(
                item["subtitle"],
                class_name="text-xs font-medium text-neutral-400",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.icon("check", class_name="h-4 w-4 text-green-400 shrink-0"),
        class_name="flex items-center gap-3 p-3 rounded-2xl bg-neutral-900 border border-white/10 hover:border-cyan-400/30 transition-colors",
    )


def trust_heading_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.icon("shield", class_name="h-4 w-4 text-amber-300"),
            rx.el.h3(
                "WHY PLAYERS TRUST US",
                class_name="text-xs font-bold tracking-[0.2em] text-neutral-400",
            ),
            class_name="flex items-center gap-2",
        ),
        id="blk-02365ae1",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-34 lg:row-span-1 px-5 pt-6",
    )


def features_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.foreach(TopUpState.features, feature_row),
            class_name="mt-3 flex flex-col gap-3",
        ),
        id="blk-65780367",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-36 lg:row-span-4 px-5 pt-6",
    )


def trust_footer_section() -> rx.Component:
    return rx.el.footer(
        rx.el.p(
            "Trusted by 2M+ players · Official top-up partner",
            class_name="mt-5 text-center text-xs font-medium text-neutral-600",
        ),
        id="blk-301495c5",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-40 lg:row-span-1 px-5 pt-6 pb-10",
    )

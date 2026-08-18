import reflex as rx
from app.states.topup_state import TopUpState


def qr_cell(filled: bool) -> rx.Component:
    return rx.el.div(
        class_name=rx.cond(filled, "bg-neutral-900", "bg-white"),
    )


def qr_code_block() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.foreach(TopUpState.qr_matrix, qr_cell),
            class_name="grid grid-cols-25 gap-0 w-44 h-44",
            style={"gridTemplateColumns": "repeat(25, minmax(0, 1fr))"},
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("gem", class_name="h-5 w-5 text-cyan-500"),
                class_name="flex items-center justify-center size-9 rounded-lg bg-white border-2 border-neutral-900",
            ),
            class_name="absolute inset-0 flex items-center justify-center pointer-events-none",
        ),
        class_name="relative p-3 rounded-2xl bg-white border-4 border-amber-300 w-fit mx-auto",
    )


def upi_detail_row(
    label: str, value: rx.Var | str, accent: str
) -> rx.Component:
    return rx.el.div(
        rx.el.span(label, class_name="text-xs font-medium text-neutral-400"),
        rx.el.span(value, class_name=accent),
        class_name="flex items-center justify-between",
    )


def upi_qr_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("qr-code", class_name="h-4 w-4 text-neutral-900"),
                    class_name="flex items-center justify-center size-8 rounded-lg bg-amber-300",
                ),
                rx.el.div(
                    rx.el.p(
                        "SCAN & PAY VIA UPI",
                        class_name="text-xs font-bold tracking-[0.2em] text-amber-300",
                    ),
                    rx.el.p(
                        "Step 1 of 2 · Complete payment first",
                        class_name="text-[11px] font-medium text-neutral-500",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            rx.el.span(
                "UPI",
                class_name="text-[10px] font-bold tracking-widest text-amber-200 bg-amber-400/15 border border-amber-300/30 px-2 py-1 rounded-md w-fit",
            ),
            class_name="flex items-start justify-between",
        ),
        qr_code_block(),
        rx.el.p(
            "Open any UPI app (GPay, PhonePe, Paytm) and scan this QR to pay.",
            class_name="mt-4 text-center text-xs font-medium text-neutral-400 px-2",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "UPI ID",
                    class_name="text-[10px] font-bold tracking-widest text-neutral-500",
                ),
                rx.el.p(
                    TopUpState.upi_id,
                    class_name="text-sm font-extrabold text-white tracking-wide",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.el.button(
                rx.icon("copy", class_name="h-3.5 w-3.5"),
                "COPY",
                on_click=TopUpState.copy_upi_id,
                class_name="flex items-center gap-1.5 px-3 py-2 rounded-xl bg-amber-300 text-neutral-900 text-[11px] font-extrabold tracking-wide hover:bg-amber-200 active:scale-[0.98] transition-all w-fit",
            ),
            class_name="mt-4 flex items-center gap-3 p-3 rounded-2xl bg-neutral-950 border border-white/10",
        ),
        rx.el.button(
            rx.icon("external-link", class_name="h-4 w-4"),
            "OPEN UPI APP TO PAY",
            on_click=TopUpState.open_upi_app,
            class_name="mt-3 w-full flex items-center justify-center gap-2 py-3.5 rounded-2xl bg-gradient-to-r from-amber-300 to-amber-200 text-neutral-900 text-xs font-extrabold tracking-[0.15em] hover:from-amber-200 hover:to-amber-100 active:scale-[0.99] transition-all",
        ),
        rx.el.p(
            "On mobile this opens GPay / PhonePe / Paytm with the amount pre-filled.",
            class_name="mt-2 text-center text-[11px] font-medium text-neutral-500 px-2",
        ),
        rx.el.div(
            upi_detail_row(
                "Payable amount",
                f"₹{TopUpState.selected_package['price']:.2f}",
                "text-base font-extrabold text-amber-300",
            ),
            rx.el.div(class_name="h-px bg-white/10 my-2"),
            upi_detail_row(
                "Diamonds you receive",
                TopUpState.total_diamonds.to_string(),
                "text-base font-extrabold text-cyan-300",
            ),
            rx.el.div(class_name="h-px bg-white/10 my-2"),
            upi_detail_row(
                "Paying to",
                TopUpState.merchant_name,
                "text-sm font-bold text-white",
            ),
            rx.el.div(class_name="h-px bg-white/10 my-2"),
            upi_detail_row(
                "Player UID",
                rx.cond(TopUpState.uid != "", TopUpState.uid, "Not entered"),
                rx.cond(
                    TopUpState.uid != "",
                    "text-sm font-bold text-white",
                    "text-sm font-bold text-red-400",
                ),
            ),
            class_name="mt-3 p-4 rounded-2xl bg-white/5 border border-white/10",
        ),
        rx.el.div(
            rx.icon(
                "triangle-alert", class_name="h-4 w-4 text-amber-300 shrink-0"
            ),
            rx.el.p(
                "Scan and complete the UPI payment, then tap TOP UP NOW below to confirm your order.",
                class_name="text-xs font-semibold text-amber-200/90",
            ),
            class_name="mt-3 flex items-start gap-2 p-3 rounded-xl bg-amber-400/10 border border-amber-300/30",
        ),
        class_name="mt-4 rounded-3xl border border-amber-300/30 bg-gradient-to-b from-neutral-900 to-amber-950/20 p-5",
    )

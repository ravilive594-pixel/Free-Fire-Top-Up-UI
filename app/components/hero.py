import reflex as rx
from app.states.topup_state import TopUpState


def top_bar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.icon("gem", class_name="h-5 w-5 text-cyan-300"),
                class_name="flex items-center justify-center size-10 rounded-xl bg-cyan-400/10 border border-cyan-400/30",
            ),
            rx.el.div(
                rx.el.p(
                    "DIAMOND STORE",
                    class_name="text-[11px] tracking-[0.25em] font-bold text-amber-300/80",
                ),
                rx.el.h1(
                    "FREE FIRE TOP-UP",
                    class_name="text-lg font-extrabold tracking-tight text-white leading-none",
                ),
            ),
            class_name="flex items-center gap-3",
        ),
        rx.el.div(
            rx.icon("circle-user-round", class_name="h-4 w-4 text-amber-300"),
            rx.el.span(
                "Guest", class_name="text-xs font-semibold text-neutral-200"
            ),
            class_name="flex items-center gap-2 px-3 py-2 rounded-full bg-white/5 border border-white/10 w-fit",
        ),
        id="blk-442c05e8",
        class_name="col-span-12 lg:col-start-1 lg:col-span-12 lg:row-start-9 lg:row-span-2 flex items-center justify-between px-5 py-4 border-b border-white/5 bg-neutral-950/80 backdrop-blur-sm sticky top-0 z-20",
    )


def bonus_banner() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "LIMITED OFFER",
                    class_name="text-[10px] font-bold tracking-[0.2em] text-neutral-900 bg-amber-300 px-2 py-1 rounded-md w-fit",
                ),
                rx.el.h2(
                    "FIRST TOP-UP",
                    class_name="mt-3 text-3xl font-extrabold tracking-tight text-white leading-none",
                ),
                rx.el.h2(
                    "BONUS +100%",
                    class_name="text-3xl font-extrabold tracking-tight text-amber-300 leading-none",
                ),
                rx.el.p(
                    "Double diamonds on your very first purchase. Applied automatically at checkout.",
                    class_name="mt-3 text-sm font-medium text-neutral-300/90 max-w-xs",
                ),
                rx.el.div(
                    rx.icon("timer", class_name="h-4 w-4 text-amber-300"),
                    rx.el.span(
                        "Ends in 04h 12m",
                        class_name="text-xs font-semibold text-amber-200",
                    ),
                    class_name="mt-4 flex items-center gap-2 px-3 py-2 rounded-full bg-amber-400/10 border border-amber-300/30 w-fit",
                ),
                class_name="relative z-10",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("gem", class_name="h-16 w-16 text-cyan-300"),
                    class_name="flex items-center justify-center size-28 rounded-full bg-cyan-400/10 border border-cyan-300/30",
                ),
                class_name="absolute -right-4 bottom-2 opacity-90 blur-[0.2px]",
            ),
            rx.el.div(
                class_name="absolute -top-16 -right-10 size-48 rounded-full bg-amber-400/20 blur-3xl",
            ),
            rx.el.div(
                class_name="absolute -bottom-20 -left-10 size-44 rounded-full bg-cyan-500/20 blur-3xl",
            ),
            class_name="relative overflow-hidden rounded-3xl border border-amber-300/25 bg-gradient-to-br from-neutral-900 via-neutral-900 to-amber-950/40 p-5",
        ),
        id="blk-a10e741a",
        class_name="col-span-12 lg:col-start-3 lg:col-span-10 lg:row-start-3 lg:row-span-4 px-5 pt-5",
    )


def uid_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "user-round-search", class_name="h-4 w-4 text-cyan-300"
                ),
                rx.el.h3(
                    "PLAYER ACCOUNT",
                    class_name="text-xs font-bold tracking-[0.2em] text-neutral-400",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.label(
                "Player UID",
                class_name="block mt-4 text-sm font-semibold text-neutral-200",
            ),
            rx.el.div(
                rx.el.input(
                    placeholder="e.g. 1234567890",
                    default_value=TopUpState.uid,
                    on_change=TopUpState.set_uid.debounce(300),
                    class_name=rx.cond(
                        TopUpState.error != "",
                        "w-full bg-neutral-950 text-white placeholder-neutral-500 px-4 py-3 rounded-xl border border-red-500/70 focus:border-red-400 focus:ring-2 focus:ring-red-500/30 outline-hidden font-semibold tracking-wide",
                        "w-full bg-neutral-950 text-white placeholder-neutral-500 px-4 py-3 rounded-xl border border-white/10 focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/30 outline-hidden font-semibold tracking-wide",
                    ),
                ),
                class_name="mt-2",
            ),
            rx.cond(
                TopUpState.error != "",
                rx.el.div(
                    rx.icon("circle-alert", class_name="h-4 w-4 text-red-400"),
                    rx.el.p(
                        TopUpState.error,
                        class_name="text-sm font-medium text-red-400",
                    ),
                    class_name="mt-2 flex items-center gap-2",
                ),
                rx.el.p(
                    "Find your UID on the top-left of your in-game profile.",
                    class_name="mt-2 text-xs font-medium text-neutral-500",
                ),
            ),
            rx.el.div(
                rx.el.img(
                    src="https://api.dicebear.com/9.x/notionists/svg?seed=freefireplayer",
                    class_name="size-10 rounded-full bg-neutral-800",
                ),
                rx.el.div(
                    rx.el.p(
                        rx.cond(
                            TopUpState.uid != "",
                            "Account Verified",
                            "Awaiting UID",
                        ),
                        class_name="text-sm font-bold text-white",
                    ),
                    rx.el.p(
                        TopUpState.masked_uid,
                        class_name="text-xs font-medium text-neutral-400",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                rx.cond(
                    TopUpState.uid != "",
                    rx.el.span(
                        "READY",
                        class_name="text-[10px] font-bold tracking-widest text-green-400 bg-green-500/10 px-2 py-1 rounded-md w-fit",
                    ),
                    rx.el.span(
                        "PENDING",
                        class_name="text-[10px] font-bold tracking-widest text-yellow-400 bg-yellow-500/10 px-2 py-1 rounded-md w-fit",
                    ),
                ),
                class_name="mt-4 flex items-center gap-3 p-3 rounded-2xl bg-white/5 border border-white/10",
            ),
            class_name="rounded-3xl border border-white/10 bg-neutral-900 p-5",
        ),
        id="blk-99497259",
        class_name="col-span-12 lg:col-start-2 lg:col-span-10 lg:row-start-11 lg:row-span-4 px-5 pt-5",
    )

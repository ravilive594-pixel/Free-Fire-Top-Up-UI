import reflex as rx
from app.states.topup_state import TopUpState

UPLOAD_ID = "payment_proof"


def proof_thumb(filename: str) -> rx.Component:
    return rx.el.div(
        rx.el.img(
            src=rx.get_upload_url(filename),
            alt="Payment proof screenshot",
            class_name="h-24 w-full object-cover rounded-xl bg-neutral-800",
        ),
        rx.el.button(
            rx.icon("x", class_name="h-3 w-3"),
            on_click=lambda: TopUpState.remove_proof(filename),
            class_name="absolute top-1.5 right-1.5 flex items-center justify-center size-6 rounded-full bg-neutral-950/80 border border-white/20 text-neutral-200 hover:text-red-400 hover:border-red-400/50 transition-colors",
        ),
        rx.el.div(
            rx.icon("circle-check", class_name="h-3 w-3 text-green-400"),
            rx.el.span(
                "Attached",
                class_name="text-[10px] font-bold tracking-widest text-green-300",
            ),
            class_name="absolute bottom-1.5 left-1.5 flex items-center gap-1 px-2 py-1 rounded-md bg-neutral-950/80 border border-green-500/30",
        ),
        class_name="relative overflow-hidden rounded-xl border border-white/10",
    )


def dropzone() -> rx.Component:
    return rx.upload.root(
        rx.el.div(
            rx.el.div(
                rx.icon("scan-line", class_name="h-6 w-6 text-cyan-300"),
                class_name="flex items-center justify-center size-12 rounded-2xl bg-cyan-400/10 border border-cyan-400/30",
            ),
            rx.el.p(
                "Scan or upload payment screenshot",
                class_name="mt-3 text-sm font-bold text-white text-center",
            ),
            rx.el.p(
                "Tap to open camera or gallery · PNG, JPG, WEBP",
                class_name="mt-1 text-xs font-medium text-neutral-500 text-center",
            ),
            class_name="flex flex-col items-center justify-center py-6 px-4",
        ),
        id=UPLOAD_ID,
        multiple=True,
        max_files=3,
        accept={
            "image/png": [".png"],
            "image/jpeg": [".jpg", ".jpeg"],
            "image/webp": [".webp"],
        },
        on_drop=TopUpState.handle_proof_upload(
            rx.upload_files(upload_id=UPLOAD_ID)
        ),
        class_name="mt-3 w-full rounded-2xl border-2 border-dashed border-cyan-400/30 bg-neutral-950/60 backdrop-blur-sm hover:border-cyan-300/60 hover:bg-neutral-900/70 transition-colors cursor-pointer",
    )


def payment_proof_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("image-up", class_name="h-4 w-4 text-neutral-900"),
                    class_name="flex items-center justify-center size-8 rounded-lg bg-cyan-300",
                ),
                rx.el.div(
                    rx.el.p(
                        "PAYMENT PROOF",
                        class_name="text-xs font-bold tracking-[0.2em] text-cyan-300",
                    ),
                    rx.el.p(
                        "Step 2 of 2 · Attach your UPI receipt",
                        class_name="text-[11px] font-medium text-neutral-500",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            rx.el.span(
                TopUpState.proof_count_label,
                class_name=rx.cond(
                    TopUpState.has_proof,
                    "text-[10px] font-bold tracking-widest text-green-300 bg-green-500/10 border border-green-500/30 px-2 py-1 rounded-md w-fit",
                    "text-[10px] font-bold tracking-widest text-neutral-400 bg-white/5 border border-white/10 px-2 py-1 rounded-md w-fit",
                ),
            ),
            class_name="flex items-start justify-between gap-3",
        ),
        dropzone(),
        rx.el.div(
            rx.foreach(
                rx.selected_files(UPLOAD_ID),
                lambda f: rx.el.span(
                    f,
                    class_name="text-[11px] font-semibold text-neutral-300 bg-white/5 border border-white/10 px-2 py-1 rounded-md truncate max-w-[10rem]",
                ),
            ),
            class_name="mt-2 flex flex-wrap gap-2",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("upload", class_name="h-3.5 w-3.5"),
                rx.cond(TopUpState.uploading, "UPLOADING...", "UPLOAD PROOF"),
                on_click=TopUpState.handle_proof_upload(
                    rx.upload_files(upload_id=UPLOAD_ID)
                ),
                disabled=TopUpState.uploading,
                class_name="flex-1 flex items-center justify-center gap-1.5 px-3 py-2.5 rounded-xl bg-cyan-300 text-neutral-900 text-[11px] font-extrabold tracking-wide hover:bg-cyan-200 active:scale-[0.98] disabled:opacity-60 transition-all",
            ),
            rx.el.button(
                rx.icon("eraser", class_name="h-3.5 w-3.5"),
                "CLEAR",
                on_click=[
                    rx.clear_selected_files(UPLOAD_ID),
                    TopUpState.clear_proofs,
                ],
                class_name="flex items-center justify-center gap-1.5 px-3 py-2.5 rounded-xl bg-white/5 border border-white/10 text-neutral-300 text-[11px] font-extrabold tracking-wide hover:text-white hover:border-white/25 transition-colors w-fit",
            ),
            class_name="mt-3 flex items-center gap-2",
        ),
        rx.cond(
            TopUpState.upload_error != "",
            rx.el.div(
                rx.icon(
                    "circle-alert", class_name="h-4 w-4 text-red-400 shrink-0"
                ),
                rx.el.p(
                    TopUpState.upload_error,
                    class_name="text-xs font-semibold text-red-300",
                ),
                class_name="mt-3 flex items-start gap-2 p-3 rounded-xl bg-red-500/10 border border-red-500/30",
            ),
            rx.fragment(),
        ),
        rx.cond(
            TopUpState.has_proof,
            rx.el.div(
                rx.foreach(TopUpState.proof_files, proof_thumb),
                class_name="mt-3 grid grid-cols-2 gap-2",
            ),
            rx.fragment(),
        ),
        class_name="mt-4 rounded-3xl border border-cyan-400/25 bg-gradient-to-b from-neutral-900 to-cyan-950/20 p-5",
    )

import logging
import random
import string

import reflex as rx
from typing import TypedDict


class Package(TypedDict):
    id: int
    diamonds: int
    bonus: int
    price: float
    old_price: float
    tag: str
    popular: bool


class Feature(TypedDict):
    icon: str
    title: str
    subtitle: str


class TopUpState(rx.State):
    uid: str = ""
    selected_id: int = -1
    error: str = ""
    submitted: bool = False
    payment: str = "UPI"
    payment_methods: list[str] = ["UPI", "Card", "Wallet", "Net Banking"]
    upi_id: str = "diamondstore@upi"
    merchant_name: str = "Diamond Store"
    proof_files: list[str] = []
    uploading: bool = False
    upload_error: str = ""

    packages: list[Package] = [
        {
            "id": 1,
            "diamonds": 25,
            "bonus": 5,
            "price": 20.0,
            "old_price": 25.0,
            "tag": "Starter",
            "popular": False,
        },
        {
            "id": 2,
            "diamonds": 50,
            "bonus": 10,
            "price": 40.0,
            "old_price": 50.0,
            "tag": "Starter",
            "popular": False,
        },
        {
            "id": 3,
            "diamonds": 115,
            "bonus": 25,
            "price": 80.0,
            "old_price": 99.0,
            "tag": "Value",
            "popular": True,
        },
        {
            "id": 4,
            "diamonds": 240,
            "bonus": 50,
            "price": 160.0,
            "old_price": 199.0,
            "tag": "Value",
            "popular": False,
        },
        {
            "id": 5,
            "diamonds": 610,
            "bonus": 120,
            "price": 400.0,
            "old_price": 480.0,
            "tag": "Pro",
            "popular": False,
        },
        {
            "id": 6,
            "diamonds": 1240,
            "bonus": 260,
            "price": 800.0,
            "old_price": 960.0,
            "tag": "Pro",
            "popular": True,
        },
        {
            "id": 7,
            "diamonds": 2530,
            "bonus": 550,
            "price": 1600.0,
            "old_price": 1899.0,
            "tag": "Elite",
            "popular": False,
        },
        {
            "id": 8,
            "diamonds": 5060,
            "bonus": 1200,
            "price": 3200.0,
            "old_price": 3799.0,
            "tag": "Elite",
            "popular": False,
        },
    ]

    features: list[Feature] = [
        {
            "icon": "zap",
            "title": "Instant Delivery",
            "subtitle": "Diamonds credited in under 60 seconds",
        },
        {
            "icon": "shield-check",
            "title": "100% Secure Payments",
            "subtitle": "Encrypted checkout, no password needed",
        },
        {
            "icon": "headset",
            "title": "24/7 Live Support",
            "subtitle": "Real humans, always online for you",
        },
        {
            "icon": "badge-check",
            "title": "Official Reseller",
            "subtitle": "Authorized top-up partner since 2019",
        },
    ]

    @rx.var
    def selected_package(self) -> Package:
        for p in self.packages:
            if p["id"] == self.selected_id:
                return p
        return {
            "id": -1,
            "diamonds": 0,
            "bonus": 0,
            "price": 0.0,
            "old_price": 0.0,
            "tag": "",
            "popular": False,
        }

    @rx.var
    def has_selection(self) -> bool:
        return self.selected_id != -1

    @rx.var
    def total_diamonds(self) -> int:
        p = self.selected_package
        return p["diamonds"] + p["bonus"]

    @rx.var
    def savings(self) -> float:
        p = self.selected_package
        return max(p["old_price"] - p["price"], 0.0)

    @rx.var
    def show_upi_qr(self) -> bool:
        return self.payment == "UPI" and self.selected_id != -1

    @rx.var
    def upi_pay_link(self) -> str:
        p = self.selected_package
        note = f"FF{self.uid}" if self.uid else "FFTopUp"
        return f"upi://pay?pa={self.upi_id}&pn={self.merchant_name.replace(' ', '%20')}&am={p['price']:.2f}&cu=INR&tn={note}"

    @rx.var
    def qr_matrix(self) -> list[bool]:
        """Deterministic pseudo-QR pattern (25x25) derived from the pay link."""
        size = 25
        seed = 0
        for ch in self.upi_pay_link:
            seed = (seed * 31 + ord(ch)) % 1000003
        cells: list[bool] = []
        state = seed or 7
        for i in range(size * size):
            row, col = divmod(i, size)
            in_finder = (
                (row < 7 and col < 7)
                or (row < 7 and col >= size - 7)
                or (row >= size - 7 and col < 7)
            )
            if in_finder:
                r = row if row < 7 else row - (size - 7)
                c = col if col < 7 else col - (size - 7)
                ring = max(abs(r - 3), abs(c - 3))
                cells.append(ring != 2)
                continue
            state = (state * 1103515245 + 12345) % 2147483648
            cells.append((state >> 16) % 100 < 48)
        return cells

    @rx.var
    def has_proof(self) -> bool:
        return len(self.proof_files) > 0

    @rx.var
    def proof_count_label(self) -> str:
        n = len(self.proof_files)
        return "No screenshot yet" if n == 0 else f"{n} screenshot(s) attached"

    @rx.var
    def masked_uid(self) -> str:
        if not self.uid:
            return "Enter your Player UID"
        return self.uid

    @rx.event
    def set_uid(self, value: str):
        self.uid = value.strip()
        if self.uid:
            self.error = ""

    @rx.event
    def select_package(self, package_id: int):
        self.selected_id = package_id
        self.submitted = False
        if not self.uid:
            self.error = "Please enter your Player UID first."

    @rx.event
    def set_payment(self, method: str):
        self.payment = method
        self.submitted = False

    @rx.event
    def open_upi_app(self):
        if self.selected_id == -1:
            return rx.toast.error("Select a diamond pack first.")
        return [
            rx.redirect(TopUpState.upi_pay_link, is_external=True),
            rx.toast.info("Opening your UPI app..."),
        ]

    @rx.event
    async def handle_proof_upload(self, files: list[rx.UploadFile]):
        self.uploading = True
        self.upload_error = ""
        try:
            upload_dir = rx.get_upload_dir()
            upload_dir.mkdir(parents=True, exist_ok=True)
            for file in files:
                data = await file.read()
                suffix = "".join(
                    random.choices(string.ascii_letters + string.digits, k=10)
                )
                unique_name = f"{suffix}_{file.name}"
                (upload_dir / unique_name).write_bytes(data)
                self.proof_files.append(unique_name)
        except Exception as e:
            logging.exception(f"Error: {e}")
            self.upload_error = "Upload failed. Please try another image."
            self.uploading = False
            return rx.toast.error("Could not upload payment proof.")
        self.uploading = False
        return rx.toast.success("Payment proof attached")

    @rx.event
    def remove_proof(self, filename: str):
        self.proof_files = [f for f in self.proof_files if f != filename]

    @rx.event
    def clear_proofs(self):
        self.proof_files = []
        self.upload_error = ""

    @rx.event
    def copy_upi_id(self):
        return [
            rx.set_clipboard(self.upi_id),
            rx.toast.success("UPI ID copied to clipboard"),
        ]

    @rx.event
    def checkout(self):
        if not self.uid:
            self.error = "Player UID is required to continue."
            return rx.toast.error("Player UID is required.")
        if self.selected_id == -1:
            self.error = "Select a diamond pack to continue."
            return rx.toast.error("Select a diamond pack.")
        self.error = ""
        self.submitted = True
        price = self.selected_package["price"]
        total = self.total_diamonds
        if self.payment == "UPI":
            if not self.proof_files:
                return rx.toast.info(
                    f"Verifying UPI payment of ₹{price:.2f}... attach a screenshot to speed it up."
                )
            return rx.toast.success(
                f"Payment proof received · verifying ₹{price:.2f}..."
            )
        return rx.toast.success(f"Order placed for {total} diamonds!")

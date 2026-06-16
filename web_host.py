import os

import flet as ft

import main as portfolio


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8550"))
    ft.run(
        portfolio.main,
        host="0.0.0.0",
        port=port,
        view=ft.AppView.FLET_APP_WEB,
        assets_dir=".",
    )

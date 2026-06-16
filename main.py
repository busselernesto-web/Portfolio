import flet as ft
import os
from pathlib import Path
import webbrowser
from urllib.parse import quote

Colors = ft.Colors if hasattr(ft, "Colors") else ft.colors
Icons = ft.Icons if hasattr(ft, "Icons") else ft.icons

BG = "#08060d"
PANEL = "#151021"
PANEL_ALT = "#1f1730"
PURPLE = "#8b5cf6"
PURPLE_DARK = "#5b21b6"
TEXT = "#f5f3ff"
MUTED = "#c4b5fd"
STAR = "#ede9fe"
PLANET = "#3b1d68"
PLANET_RING = "#a78bfa"
PROFILE_IMAGE = "/profile.jpg"

def app_icon(name, fallback="WORK"):
    return getattr(Icons, name, getattr(Icons, fallback))

def border_all(width, color):
    return ft.border.Border(
        top=ft.border.BorderSide(width, color),
        right=ft.border.BorderSide(width, color),
        bottom=ft.border.BorderSide(width, color),
        left=ft.border.BorderSide(width, color),
    )

def section_title(title, subtitle):
    return ft.Column(
        [
            ft.Text(title, size=34, weight=ft.FontWeight.BOLD, color=TEXT),
            ft.Text(subtitle, size=16, color=MUTED),
        ],
        spacing=6,
    )

def info_card(title, body, icon_name="ARTICLE"):
    return ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(app_icon(icon_name), color=PURPLE),
                            ft.Text(title, weight=ft.FontWeight.BOLD, color=TEXT, size=18),
                        ],
                        spacing=10,
                    ),
                    ft.Text(body, color=MUTED),
                ],
                spacing=12,
            ),
            bgcolor=PANEL_ALT,
            padding=18,
        ),
        bgcolor=PANEL_ALT,
    )

def screenshot_tile(title, description, image_src):
    return ft.Container(
        content=ft.Column(
            [
                ft.Image(
                    src=image_src,
                    fit=ft.BoxFit.CONTAIN,
                    height=180,
                    border_radius=8,
                ),
                ft.Text(title, weight=ft.FontWeight.BOLD, color=TEXT, size=14),
                ft.Text(description, color=MUTED, size=13),
            ],
            spacing=8,
        ),
        bgcolor="#120d1d",
        border=border_all(1, "#312047"),
        border_radius=8,
        padding=10,
    )

def commit_history_card(screenshots):
    return ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(app_icon("CODE"), color=PURPLE),
                            ft.Text("Commit History", weight=ft.FontWeight.BOLD, color=TEXT, size=18),
                        ],
                        spacing=10,
                    ),
                    ft.Text(
                        "Screenshots from the MineShield GitHub repository showing my committed worker documentation and screen files.",
                        color=MUTED,
                    ),
                    ft.ResponsiveRow(
                        [
                            ft.Container(
                                content=screenshot_tile(title, description, image_src),
                                col={"xs": 12, "lg": 6},
                            )
                            for title, description, image_src in screenshots
                        ],
                        spacing=12,
                    ),
                ],
                spacing=14,
            ),
            bgcolor=PANEL_ALT,
            padding=18,
        ),
        bgcolor=PANEL_ALT,
    )

def certificate_viewer_url(pdf_path, title):
    return f"/certificate-viewer.html?file=/{quote(pdf_path)}&title={quote(title)}"

def video_insert_card(title, body, player_path, on_open):
    return ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(app_icon("PLAY_CIRCLE", "SMART_DISPLAY"), color=PURPLE),
                            ft.Text(title, weight=ft.FontWeight.BOLD, color=TEXT, size=18),
                        ],
                        spacing=10,
                    ),
                    ft.Text(body, color=MUTED),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(app_icon("SMART_DISPLAY", "PLAY_CIRCLE"), color=TEXT, size=54),
                                ft.Text("Website video player", color=TEXT, weight=ft.FontWeight.BOLD),
                                ft.Text("Confidence in Concepts explanation video", color=MUTED, size=13),
                                ft.ElevatedButton(
                                    "Play Video",
                                    icon=app_icon("PLAY_ARROW", "PLAY_CIRCLE"),
                                    bgcolor=PURPLE,
                                    color=TEXT,
                                    url=f"/{player_path}",
                                ),
                            ],
                            spacing=8,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        bgcolor="#120d1d",
                        border=border_all(1, "#312047"),
                        border_radius=8,
                        padding=18,
                    ),
                ],
                spacing=14,
            ),
            bgcolor=PANEL_ALT,
            padding=18,
        ),
        bgcolor=PANEL_ALT,
    )

def nav_card(title, body, icon_name, on_click):
    return ft.Container(
        content=info_card(title, body, icon_name),
        ink=True,
        border_radius=12,
        on_click=on_click,
    )

def certificate_card(title, pdf_path=None, on_open=None):
    actions = []
    if pdf_path:
        actions.append(
            ft.ElevatedButton(
                "Open Certificate",
                icon=app_icon("PICTURE_AS_PDF", "ARTICLE"),
                bgcolor=PURPLE,
                color=TEXT,
                url=certificate_viewer_url(pdf_path, title),
            )
        )
    else:
        actions.append(ft.Text("Certificate to be added.", color=MUTED))

    return ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(app_icon("SCHOOL"), color=PURPLE),
                            ft.Text(
                                title,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT,
                                size=15,
                                max_lines=3,
                                overflow=ft.TextOverflow.VISIBLE,
                                expand=True,
                            ),
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                    ft.Text(
                        "Completed certificate uploaded." if pdf_path else "Pending upload.",
                        color=MUTED,
                        max_lines=2,
                    ),
                    *actions,
                ],
                spacing=12,
            ),
            bgcolor=PANEL_ALT,
            padding=18,
            height=190,
        ),
        bgcolor=PANEL_ALT,
    )

def planet(size, color, ring=False):
    controls = [
        ft.Container(width=size, height=size, bgcolor=color, shape=ft.BoxShape.CIRCLE, opacity=0.72),
        ft.Container(
            width=size * 1.45,
            height=size * 0.34,
            border=border_all(2, PLANET_RING),
            border_radius=size,
            opacity=0.55,
        ),
    ]
    return ft.Stack(controls if ring else controls[:1], width=size * 1.5, height=size)

def comet(width=90):
    return ft.Stack(
        [
            ft.Container(width=width, height=3, bgcolor=PLANET_RING, border_radius=4, opacity=0.35, left=0, top=15),
            ft.Container(width=width * 0.55, height=2, bgcolor=STAR, border_radius=4, opacity=0.32, left=18, top=24),
            ft.Icon(app_icon("AUTO_AWESOME"), size=28, color=STAR, opacity=0.7, right=0, top=0),
        ],
        width=width + 28,
        height=36,
    )

def asteroid_cluster():
    rocks = [
        (0, 18, 18, "#2b2238"),
        (24, 6, 12, "#4c3b65"),
        (42, 24, 15, "#352947"),
        (64, 12, 9, "#6d5a86"),
        (82, 30, 11, "#47385b"),
    ]
    return ft.Stack(
        [
            ft.Container(left=x, top=y, width=size, height=size, bgcolor=color, shape=ft.BoxShape.CIRCLE, opacity=0.58)
            for x, y, size, color in rocks
        ],
        width=104,
        height=54,
    )

def space_decoration():
    star_points = [
        (24, 32, 12),
        (58, 190, 7),
        (92, 300, 6),
        (120, 88, 8),
        (172, 250, 10),
        (198, 18, 7),
        (230, 44, 10),
        (295, 176, 8),
        (330, 300, 6),
        (360, 120, 7),
        (420, 38, 6),
        (462, 266, 11),
        (488, 132, 7),
        (520, 58, 11),
        (590, 205, 7),
        (642, 104, 6),
        (680, 150, 8),
        (742, 32, 10),
        (790, 208, 6),
        (820, 72, 12),
        (876, 260, 8),
        (930, 28, 7),
        (980, 188, 7),
        (1014, 94, 11),
        (1048, 292, 6),
        (1080, 34, 10),
        (1180, 120, 8),
        (1235, 238, 7),
        (1320, 72, 9),
        (1390, 168, 6),
    ]
    stars = [
        ft.Icon(app_icon("STAR"), size=size, color=STAR, opacity=0.42, left=x, top=y)
        for x, y, size in star_points
    ]
    return ft.Stack(
        [
            *stars,
            ft.Container(content=planet(96, PLANET, True), right=86, top=56, opacity=0.78),
            ft.Container(content=planet(48, PURPLE_DARK), left=72, bottom=70, opacity=0.62),
            ft.Container(content=planet(34, "#24113f", True), left=250, top=320, opacity=0.46),
            ft.Container(content=planet(62, "#2f1856"), right=360, bottom=86, opacity=0.42),
            ft.Container(content=planet(76, "#211238", True), left=560, top=170, opacity=0.26),
            ft.Container(content=planet(42, "#4c1d95"), left=690, top=292, opacity=0.2),
            ft.Container(content=comet(120), left=120, top=145, rotate=-0.22, opacity=0.72),
            ft.Container(content=comet(80), right=210, top=310, rotate=0.18, opacity=0.55),
            ft.Container(content=comet(105), left=720, bottom=120, rotate=-0.12, opacity=0.5),
            ft.Container(content=comet(95), left=520, top=48, rotate=0.14, opacity=0.36),
            ft.Container(content=asteroid_cluster(), left=470, bottom=105, opacity=0.45),
            ft.Container(content=asteroid_cluster(), right=40, top=250, opacity=0.38),
            ft.Container(content=asteroid_cluster(), left=880, top=32, opacity=0.32),
            ft.Container(content=asteroid_cluster(), left=610, top=235, opacity=0.22),
            ft.Icon(app_icon("ROCKET_LAUNCH"), size=70, color=PURPLE, opacity=0.26, right=42, bottom=42),
            ft.Icon(app_icon("SATELLITE_ALT"), size=44, color=MUTED, opacity=0.22, left=330, bottom=52),
            ft.Icon(app_icon("ADB"), size=46, color="#b8ffcf", opacity=0.28, right=250, top=146),
            ft.Icon(app_icon("SMART_TOY"), size=42, color="#d8b4fe", opacity=0.22, left=190, bottom=215),
            ft.Icon(app_icon("CRUELTY_FREE"), size=38, color="#bbf7d0", opacity=0.18, right=620, bottom=205),
            ft.Icon(app_icon("AUTO_AWESOME"), size=34, color=STAR, opacity=0.24, right=300, top=220),
            ft.Icon(app_icon("TRAVEL_EXPLORE"), size=52, color=MUTED, opacity=0.18, left=58, top=348),
            ft.Icon(app_icon("PUBLIC"), size=58, color=PURPLE, opacity=0.16, right=170, bottom=245),
            ft.Icon(app_icon("EXPLORE"), size=38, color=STAR, opacity=0.18, left=620, bottom=22),
            ft.Icon(app_icon("STARS"), size=42, color=STAR, opacity=0.20, right=530, top=24),
        ],
        expand=True,
    )

def space_section(content, bgcolor=BG, padding=32):
    return ft.Container(
        content=ft.Stack(
            [
                space_decoration(),
                ft.Container(content=content, padding=padding, expand=True),
            ],
            expand=True,
        ),
        bgcolor=bgcolor,
        expand=True,
    )

def main(page: ft.Page):
    page.title = "Ernesto Bussel | Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG
    page.padding = 0
    page.theme = ft.Theme(color_scheme_seed=PURPLE)

    def open_certificate(pdf_path, title):
        certificate_file = (Path(__file__).parent / pdf_path).resolve()
        if not certificate_file.exists():
            page.snack_bar = ft.SnackBar(
                ft.Text("Certificate PDF was not found.", color=TEXT),
                bgcolor=PURPLE_DARK,
            )
            page.snack_bar.open = True
            page.update()
            return

        try:
            if page.web:
                viewer_url = f"/certificate-viewer.html?file=/{quote(pdf_path)}&title={quote(title)}"
                page.launch_url(viewer_url, web_popup_window_name=ft.UrlTarget.SELF)
            elif hasattr(os, "startfile"):
                os.startfile(str(certificate_file))
            else:
                webbrowser.open_new_tab(certificate_file.as_uri())
        except Exception as error:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"Could not open certificate: {error}", color=TEXT),
                bgcolor=PURPLE_DARK,
            )
            page.snack_bar.open = True
            page.update()

    def open_video(player_path):
        player_file = (Path(__file__).parent / player_path).resolve()
        if not player_file.exists():
            page.snack_bar = ft.SnackBar(
                ft.Text("Video player was not found.", color=TEXT),
                bgcolor=PURPLE_DARK,
            )
            page.snack_bar.open = True
            page.update()
            return

        try:
            if page.web:
                page.launch_url(f"/{player_path}", web_popup_window_name=ft.UrlTarget.SELF)
            elif hasattr(os, "startfile"):
                os.startfile(str(player_file))
            else:
                webbrowser.open_new_tab(player_file.as_uri())
        except Exception as error:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"Could not open video: {error}", color=TEXT),
                bgcolor=PURPLE_DARK,
            )
            page.snack_bar.open = True
            page.update()

    def home_view():
        return space_section(
            ft.Row(
                [
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(
                                    "Hi, I'm Ernesto Bussel",
                                    size=44,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT,
                                ),
                                ft.Text("Python Developer & UI Designer", size=22, color=MUTED),
                                ft.Text(
                                    "This portfolio documents my programming work, project contributions, MATLAB learning, technical writing, and GitHub evidence.",
                                    size=16,
                                    color=MUTED,
                                ),
                                ft.ElevatedButton(
                                    "View Required Sections",
                                    icon=app_icon("WORK"),
                                    bgcolor=PURPLE,
                                    color=TEXT,
                                    on_click=lambda e: show_view(1),
                                ),
                            ],
                            spacing=18,
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                        ),
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text("Portfolio Sections", size=22, weight=ft.FontWeight.BOLD, color=TEXT),
                                ft.ResponsiveRow(
                                    [
                                        ft.Container(
                                            content=nav_card(
                                                "Timeline",
                                                "Weekly contribution log.",
                                                "CALENDAR_MONTH",
                                                lambda e: show_view(1),
                                            ),
                                            col={"xs": 12, "md": 6},
                                        ),
                                        ft.Container(
                                            content=nav_card(
                                                "MATLAB",
                                                "7 MathWorks course proofs.",
                                                "SCHOOL",
                                                lambda e: show_view(2),
                                            ),
                                            col={"xs": 12, "md": 6},
                                        ),
                                        ft.Container(
                                            content=nav_card(
                                                "Blog",
                                                "Concept explanations and videos.",
                                                "ARTICLE",
                                                lambda e: show_view(3),
                                            ),
                                            col={"xs": 12, "md": 6},
                                        ),
                                        ft.Container(
                                            content=nav_card(
                                                "GitHub",
                                                "Commits and impact.",
                                                "CODE",
                                                lambda e: show_view(4),
                                            ),
                                            col={"xs": 12, "md": 6},
                                        ),
                                    ],
                                ),
                            ],
                            spacing=14,
                        ),
                        bgcolor="#120d1d",
                        border=border_all(1, "#312047"),
                        border_radius=18,
                        padding=20,
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.CircleAvatar(
                            content=ft.Text("EB", size=68, weight=ft.FontWeight.BOLD),
                            foreground_image_src=PROFILE_IMAGE,
                            bgcolor=PURPLE_DARK,
                            color=TEXT,
                            radius=130,
                        ),
                        bgcolor=PANEL,
                        border=border_all(3, PURPLE),
                        border_radius=18,
                        padding=28,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=48,
            ),
            BG,
            60,
        )

    def timeline_view():
        weeks = [
            (
                "Phase 1 - Team Division",
                "Joined MineShield Group 16 as part of the UI/UX Design team with Tegameno Iyambo, Sesilia Estevanhu, Eric Pandu Petruttis, and Cypriaan Andreas.",
            ),
            (
                "Phase 2 - Screen Implementation",
                "Coded the worker-facing screens I was responsible for: Workers Dashboard, Safety Tip, Help Support, and Reports.",
            ),
            (
                "Phase 3 - Worker Demo Role",
                "Assigned to the Worker Demo for the final deliverables, with focus on presenting the Worker Dashboard on the test phone.",
            ),
            (
                "Phase 3 - Presentation Preparation",
                "Prepared the worker flow for Q&A and demonstration: login, report hazard, view reports, and SOS button, linked to the worker safety features.",
            ),
            (
                "Final Submission",
                "Contributed to the MineShield final delivery package for Computer Programming I Group 16 ahead of the May 31, 2026 submission and Q&A session.",
            ),
        ]
        return space_section(
            ft.Column(
                [
                    section_title(
                        "Project Timeline",
                        "Phase-based log of my specific MineShield project contributions.",
                    ),
                    ft.Column(
                        [info_card(week, note, "CALENDAR_MONTH") for week, note in weeks],
                        spacing=12,
                    ),
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
            ),
            BG,
        )

    def matlab_view():
        certificates = [
            ("MATLAB Onramp", "certificates/matlab-onramp.pdf"),
            ("Simulink Onramp", "certificates/simulink-onramp.pdf"),
            ("Calculations with Vectors and Matrices", "certificates/calculations-vectors-matrices.pdf"),
            ("Explore Data with MATLAB Plots", "certificates/explore-data-plots.pdf"),
            ("Make and Manipulate Matrices", "certificates/make-manipulate-matrices.pdf"),
        ]
        return space_section(
            ft.Column(
                [
                    section_title(
                        "MATLAB Achievement Hub",
                        "Proof of completion for 5 short MathWorks Learning Center courses.",
                    ),
                    ft.ResponsiveRow(
                        [
                            ft.Container(
                                content=certificate_card(course, pdf_path, open_certificate),
                                col={"xs": 12, "md": 6, "lg": 4},
                            )
                            for course, pdf_path in certificates
                        ],
                    ),
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
            ),
            PANEL,
        )

    def blog_view():
        posts = [
            (
                "Confidence in Concepts: Role-Based Worker Flow",
                "A role-based app sends each user to the correct experience after login. In MineShield, workers needed a clear path into the worker dashboard so safety actions such as reporting hazards, viewing reports, reading safety tips, and requesting support were not hidden behind supervisor or visitor features.",
            ),
            (
                "Confidence in Concepts: Dashboard as a Control Centre",
                "The Workers Dashboard acts as the control centre for the worker side of the app. A good dashboard reduces confusion by grouping the most important actions in one place, which matters in a mine safety system where users may need to act quickly.",
            ),
            (
                "Confidence in Concepts: Reports and Feedback",
                "The Reports screen supports feedback after a hazard has been submitted. Instead of treating reporting as a one-way action, the worker can review report information and understand what has already been captured in the system.",
            ),
            (
                "Confidence in Concepts: Safety Tips and Support",
                "The Safety Tip and Help Support screens show how software can support prevention, not only reaction. Safety tips give workers quick guidance, while help support gives them a place to look for assistance when they are unsure what to do next.",
            ),
            (
                "Confidence in Concepts: Evidence-Based Contribution",
                "My GitHub evidence shows WorkerDashboardScreen.js, SafetyTipsScreen.js, HelpSupportScreen.js, MyReportsScreen.js, WORKER_FEATURES.md, and WORKER_DEMO_SCRIPT.md. These files connect my written explanation to visible project work from the MineShield repository.",
            ),
            (
                "Confidence in Concepts: Demonstrating the User Journey",
                "For Phase 3, I prepared the Worker Demo on test phone #2. The demo focused on explaining the worker journey clearly: login, use the dashboard, report a hazard, view reports, and show how worker safety features fit together.",
            ),
        ]
        return space_section(
            ft.Column(
                [
                    section_title(
                        "Confidence in Concepts",
                        "Written technical explanations with a video insert for my MineShield worker-side contribution.",
                    ),
                    ft.Column([info_card(title, body, "ARTICLE") for title, body in posts], spacing=12),
                    video_insert_card(
                        "Video Insert",
                        "This video plays in a local website page and supports the written technical explanations by presenting the Confidence in Concepts work visually.",
                        "video-player.html",
                        open_video,
                    ),
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
            ),
            BG,
        )

    def github_view():
        screenshots = [
            (
                "Worker Features Documentation",
                "GitHub evidence showing the WORKER_FEATURES.md documentation update for MineShield worker functionality.",
                "/screenshots/worker-features-doc.png",
            ),
            (
                "Worker Demo Script",
                "GitHub evidence showing the WORKER_DEMO_SCRIPT.md file prepared for my five-minute Worker role presentation.",
                "/screenshots/worker-demo-script.png",
            ),
            (
                "Help Support Screen",
                "GitHub evidence showing HelpSupportScreen.js in the worker screens folder.",
                "/screenshots/help-support-screen.png",
            ),
            (
                "Reports Screen",
                "GitHub evidence showing MyReportsScreen.js, the worker reports screen implementation.",
                "/screenshots/my-reports-screen.png",
            ),
            (
                "Safety Tips Screen",
                "GitHub evidence showing SafetyTipsScreen.js, the worker safety tips screen implementation.",
                "/screenshots/safety-tips-screen.png",
            ),
            (
                "Worker Dashboard Screen",
                "GitHub evidence showing WorkerDashboardScreen.js, the main worker dashboard implementation.",
                "/screenshots/worker-dashboard-screen.png",
            ),
        ]
        evidence = [
            (
                "Impact Summary",
                "My contribution strengthened the worker side of MineShield by turning the safety requirements into usable screens for the people working underground. I coded the Workers Dashboard as the main entry point, the Safety Tip screen for guidance, the Help Support screen for assistance, and the Reports screen so workers could review submitted hazard reports. I also prepared worker documentation and a five-minute Worker Demo script for the final Phase 3 presentation, helping the team clearly demonstrate login, hazard reporting, report viewing, and SOS-related worker safety workflows.",
            ),
        ]
        return space_section(
            ft.Column(
                [
                    section_title(
                        "GitHub Evidence",
                        "Documentation that makes my individual contribution verifiable.",
                    ),
                    ft.Column(
                        [
                            commit_history_card(screenshots),
                            *[info_card(title, body, "CODE") for title, body in evidence],
                        ],
                        spacing=12,
                    ),
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
            ),
            PANEL,
        )

    def contact_view():
        return space_section(
            ft.Column(
                [
                    section_title("Contact", "Send a message or add your preferred contact links."),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.TextField(
                                    label="Your Name",
                                    border_color=PURPLE,
                                    focused_border_color=MUTED,
                                    color=TEXT,
                                    label_style=ft.TextStyle(color=MUTED),
                                ),
                                ft.TextField(
                                    label="Email",
                                    border_color=PURPLE,
                                    focused_border_color=MUTED,
                                    color=TEXT,
                                    label_style=ft.TextStyle(color=MUTED),
                                ),
                                ft.TextField(
                                    label="Message",
                                    multiline=True,
                                    min_lines=4,
                                    border_color=PURPLE,
                                    focused_border_color=MUTED,
                                    color=TEXT,
                                    label_style=ft.TextStyle(color=MUTED),
                                ),
                                ft.ElevatedButton("Send Message", icon=app_icon("EMAIL"), bgcolor=PURPLE, color=TEXT),
                            ],
                            spacing=14,
                        ),
                        bgcolor=PANEL_ALT,
                        border_radius=12,
                        padding=24,
                    ),
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
            ),
            BG,
        )

    views = [
        home_view,
        timeline_view,
        matlab_view,
        blog_view,
        github_view,
        contact_view,
    ]

    main_content = ft.Container(content=home_view(), expand=True)

    nav = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        bgcolor=PANEL,
        indicator_color=PURPLE_DARK,
        destinations=[
            ft.NavigationRailDestination(icon=app_icon("HOME"), label="Home"),
            ft.NavigationRailDestination(icon=app_icon("CALENDAR_MONTH"), label="Timeline"),
            ft.NavigationRailDestination(icon=app_icon("SCHOOL"), label="MATLAB"),
            ft.NavigationRailDestination(icon=app_icon("ARTICLE"), label="Blog"),
            ft.NavigationRailDestination(icon=app_icon("CODE"), label="GitHub"),
            ft.NavigationRailDestination(icon=app_icon("EMAIL"), label="Contact"),
        ],
    )

    def show_view(index):
        nav.selected_index = index
        main_content.content = views[index]()
        page.update()

    nav.on_change = lambda e: show_view(e.control.selected_index)

    page.add(
        ft.Row(
            [
                nav,
                ft.VerticalDivider(width=1, color=PURPLE_DARK),
                main_content,
            ],
            expand=True,
        )
    )

if __name__ == "__main__":
    ft.app(target=main, assets_dir=".")

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

PyLearn: a desktop app for learning Python, built with Flet and SQLite. UI strings and code comments are in Russian; the quiz questions are in Ukrainian.

## Commands

Run everything from the project root: `base.users`, `components/tests.module1` and the icon paths are relative to the working directory.

```bash
pip install -r requirements.txt   # flet 1.1.4 and romanify, see the version note below
python3 main.py              # run the app
python3 basecheck.py         # print all quiz questions (despite the name, not the users DB)
cd components && python3 test_manager.py   # manual smoke check of random question selection
```

There is no build step, linter or test suite.

**`test.py` is not a test.** It runs `DROP TABLE users` on `base.users` as soon as it is executed or imported. Never run it, including through test discovery.

**Flet version** is pinned to 1.1.4 in `requirements.txt`, run on Python 3.15. The code uses the 1.x API: `ft.run`, `ft.Button` (content=, not text=), `ft.Icons`, `ft.Colors.BLACK_38`, `ft.Alignment.CENTER`, `ft.Margin/Padding/Border.*`, `page.show_dialog(...)`. The old lowercase helpers (`ft.margin.only`, `ft.alignment.center`, `ft.icons`) and `ft.ElevatedButton` no longer exist. Event updates of the window only apply from the Flet event loop, not from a plain thread.

## Architecture

### Navigation

There is no router. Each screen is a function or class that clears `page`, and adds its controls. Theme and window background (white) are set once in `main.py`. There is one OS window: it starts at 400×500 for login/registration and `Navigator.show_main` enlarges it to 1200×920 and the logout button (`Navigator.logout`) shrinks it back. Theme and window sizes shared helpers live in `components/window.py`. Window size and resizability change only through `set_login_window` (fixed size; called from `main.py` and logout) and `set_main_window` (resizable; called after login) in `components/window.py`; screens must not set them directly. The login window is locked with min/max size, not `window.resizable`: `resizable=False` also stops later resizing from code (checked on 0.25.2 and 1.1.4). The window code is async (`page.run_task`, `await window.center()`). All buttons are `components/button.Button` (one shared style; size via `text_size` and `padding`), not `ft.Button` directly. Login, registration, the main menu and the module picker are MVP screens built by `Navigator`; the lessons and quiz still call each other directly:

`main.py` → `Navigator.show_login` (⇄ `show_registration`) → `Navigator.show_main` → `MainView` (side menu) → `Navigator.show_quest` (module picker) → `Module_1.Module_1_Info.InfoPage` (lesson pages 1–5) → `Module_1.Module_1_Tasks.TaskPage` (quiz and code exercise)

The logged-in user is identified only by the `name` string passed from screen to screen.

In `Module_1_Info.Changer`, `number` selects the button type: 1–5 are lesson pages, `101` returns to the module picker, `111` opens the exercises.

### MVP (login, registration, main menu, module picker)

These screens follow MVP: `models/user_repository.py` (SQLite, no Flet), `views/` (Flet controls only), `presenters/` (logic, talks to the view through `show_message` and to `navigator.py` for screen changes). `Navigator` builds a view, presenter and repository for each screen. `Navigator.show_lobby` shows the menu without resizing the window; `show_main` resizes first. `Module_1_Info` and `Module_1_Tasks` are not migrated yet and return to the module picker through `Navigator`. Tests: `python3 -m unittest discover -s tests -t .` (presenters with fake views, repository on a temp DB).

### Imports

- `Module_1_Info` imports `navigator`, so `Navigator.show_module_1` imports `Module_1_Info` lazily. Keep that import inside the method.

### Data

- `base.users`: SQLite table `users`, not in git; created on first login or registration by `UserRepository`. Passwords are plain text and `nickname` is not unique. `module{1,2,3}_progress`, `frames` and `background` are list literals stored as TEXT and read with `ast.literal_eval`.
- `components/tests.module1`: SQLite table `tests` (question, three answers, correct answer). `components/test_manager.TestManager` reads and inserts them. `components/progress_bar.ProgressBar` renders one progress segment (0 grey, 1 yellow, 2 green).

## Current state

Much of the learning loop is not wired up yet: nothing in the app writes progress, modules 2 and 3 are hard-coded as disabled, quiz "Confirm" buttons have no handler, the code input is never evaluated, and the profile and settings tabs are placeholders.

Known defects:

- `TestManager.get_task` draws from `range(1, len(rows))`, so the last question is never picked, and it assumes ids are contiguous from 1.

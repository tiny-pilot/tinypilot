"""Remembers that the setup-password banner was dismissed.

The marker is an empty file in the TinyPilot home directory. It survives a
new browser. Deleting all users removes it.
"""

import pathlib

import env


def marker_path():
    return pathlib.Path(env.abs_path_in_home_dir('password-nudge-dismissed'))


def is_dismissed():
    return marker_path().is_file()


def dismiss():
    marker_path().write_text('', encoding='utf-8')


def clear():
    marker_path().unlink(missing_ok=True)

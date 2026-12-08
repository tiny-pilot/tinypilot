import pathlib
import tempfile
import unittest
from unittest import mock

import password_nudge


class PasswordNudgeTest(unittest.TestCase):

    def test_dismiss_and_clear(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / 'password-nudge-dismissed'
            with mock.patch.object(password_nudge,
                                   'marker_path',
                                   return_value=path):
                self.assertFalse(password_nudge.is_dismissed())
                password_nudge.dismiss()
                self.assertTrue(path.is_file())
                self.assertEqual('', path.read_text(encoding='utf-8'))
                password_nudge.dismiss()
                self.assertTrue(password_nudge.is_dismissed())
                password_nudge.clear()
                self.assertFalse(path.exists())
                password_nudge.clear()
                self.assertFalse(password_nudge.is_dismissed())

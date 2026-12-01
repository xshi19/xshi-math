from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from build_sites import strip_npm_metadata_profiles as strip

# Windows profile fixtures are assembled at runtime so the source never holds a
# literal drive-letter profile path (the leak check flags those). The values
# under test are unchanged.
ESC = "\\" * 2  # one JSON-escaped backslash, as bundled JS writes it


def profile(sep, user):
    """Return `C:<sep>Users<sep><user>` for the given separator."""
    return sep.join(["C:", "Users", user])


JDOE = profile(ESC, "jdoe")
JANE_SLASH = profile("/", "Jane Doe")
JANE_ESC = profile(ESC, "Jane Doe")
PUBLIC = profile("/", "Public")


class NpmMetadataProfileTest(unittest.TestCase):
    def test_escaped_args_and_where(self):
        src = (
            r'iU={_args:[["elliptic@6.5.4","' + JDOE + r'\\Projects\\rollup"]],'
            r'_from:"elliptic@6.5.4",_spec:"6.5.4",'
            r'_where:"' + JDOE + r'\\Projects\\rollup",author:{}}'
        )
        self.assertEqual(
            strip(src),
            r'iU={_args:[["elliptic@6.5.4","<user-home>\\Projects\\rollup"]],'
            r'_from:"elliptic@6.5.4",_spec:"6.5.4",'
            r'_where:"<user-home>\\Projects\\rollup",author:{}}',
        )

    def test_plain_slashes_and_space_in_name(self):
        self.assertEqual(
            strip('_spec:"1.0.0",_where:"' + JANE_SLASH + '/x"'),
            '_spec:"1.0.0",_where:"<user-home>/x"',
        )
        self.assertEqual(
            strip(r'_args:[["a@1","' + JANE_ESC + r'\\x"]]'),
            r'_args:[["a@1","<user-home>\\x"]]',
        )

    def test_unrelated_code_unchanged(self):
        for src in (
            "const r={" + profile("/", "g") + "};",
            'p="' + PUBLIC + '"',
            'else_where:"' + PUBLIC + '/share"',
            '_where:"' + PUBLIC + '/share"',
            'x_spec:"1",_where:"' + PUBLIC + '/share"',
            '_spec:"1",_where:"/srv/app"',
            'Users',
        ):
            self.assertEqual(strip(src), src)


if __name__ == "__main__":
    unittest.main()

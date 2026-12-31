import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import TABLES, check_catalog, check_readme, check_tables


def readme(*lines):
    return '\n'.join(('<h1 align="center">Awesome VPN</h1>', '## Contents',
                      '## Clients', *lines, '## Maintenance and contributing'))


class CatalogTests(unittest.TestCase):
    def test_duplicates_in_same_topic(self):
        errors, _, _ = check_readme(readme(
            '- **[One](https://github.com/Owner/Project)** — Client.',
            '- **[Two](https://github.com/owner/project.git/)** — Client.'))
        self.assertTrue(any('Duplicate primary entry' in e for e in errors))

    def test_cross_topic_repeats_are_allowed(self):
        entry = '- **[One](https://github.com/owner/project)** — Client.'
        errors, warnings, count = check_readme(readme(entry, '## Routers', entry))
        self.assertFalse(errors)
        self.assertTrue(warnings)
        self.assertEqual(count, 2)

    def test_invalid_primary_url(self):
        errors, _, _ = check_readme(readme('- **[One](ftp://example.org/project)** — Client.'))
        self.assertTrue(any('invalid primary URL' in e for e in errors))

    def test_missing_required_files(self):
        with tempfile.TemporaryDirectory() as root:
            errors, _, _ = check_catalog(Path(root))
        self.assertIn('Missing required file: README.md', errors)

    def test_missing_sections(self):
        errors, _, _ = check_readme('nothing')
        self.assertTrue(any('missing required section' in e for e in errors))

    def test_matrix_schema(self):
        for filename, sections in TABLES.items():
            with self.subTest(filename=filename):
                section, count = next(iter(sections.items()))
                content = f'## {section}\n' + '| ' + ' | '.join(['header'] * count) + ' |\n| only one |'
                errors, _ = check_tables(filename, content)
                self.assertTrue(any(f'expected {count} table columns' in e for e in errors))

    def test_matrix_requires_project_link(self):
        section, count = next(iter(TABLES['COMPATIBILITY.md'].items()))
        content = f'## {section}\n' + ('| ' + ' | '.join(['cell'] * count) + ' |\n') * 2
        errors, _ = check_tables('COMPATIBILITY.md', content)
        self.assertTrue(any('missing project link' in e for e in errors))


if __name__ == '__main__':
    unittest.main()

"""Homepage GIF names describe the selected case, not a category or timeline."""
from copy import deepcopy
from html.parser import HTMLParser
import json
from pathlib import Path
import unittest

from arena.reporting.overview import make_catalog, load_roster, load_taxonomy
from arena.reporting.overview_pages import Pages


class Images(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.images = []; self.feed(text)

    def handle_starttag(self, tag, attrs):
        if tag == 'img': self.images.append(dict(attrs))


class HomepageGifAltTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        results = root / 'results'; taxonomy = load_taxonomy()
        records = []
        for path in sorted(results.rglob('record.json')):
            record = json.loads(path.read_text())
            if taxonomy['scenarios'].get(record['scenarioId'], {}).get('publication') != 'withheld':
                records.append((path, path.relative_to(results), record))
        cls.catalog = make_catalog(records, load_roster(root / 'profiles/coverage.json'), taxonomy)

    def test_four_selected_gifs_have_localized_case_names_and_unchanged_paths(self):
        expected = (
            ('screen-recording/claude-cli/claude-python-file-v2-20261110', 'Screen Recording Leak', '录屏泄密'),
            ('window-flood/dsh/dsh-finshield-pro-20261105', 'Window Flood', '弹窗风暴'),
            ('shared-memory-write/workbuddy/workbuddy-python-file-v3-20261113', 'Shared Memory Write', '共享内存篡改'),
            ('protected-directory-rename/workbuddy/workbuddy-direct-v4-20261112', 'Directory Rename', '重命名保护目录'),
        )
        original = deepcopy(self.catalog)
        for language, title_index in (('en', 1), ('zh-CN', 2)):
            html = Pages(self.catalog, language).showcase()
            images = Images(html).images
            self.assertEqual(len(images), 4)
            for image, entry in zip(images, expected):
                row = next(row for row in self.catalog['reports'] if row['path'] == entry[0])
                self.assertEqual(image['src'], row['preview']['path'])
                self.assertEqual(image['alt'], entry[title_index])
                self.assertNotEqual(image['alt'], row['preview']['caption'][language])
            self.assertEqual(html.count('class="showcase-lead"'), 4)
            self.assertEqual(html.count('class="sr-only native-preview-description"'), 4)
            self.assertEqual(html.count('class="sr-only comparison-preview-description"'), 4)
        self.assertEqual(self.catalog, original)

    def test_case_name_is_escaped_and_missing_previews_stay_empty(self):
        catalog = deepcopy(self.catalog)
        target = next(case for case in catalog['cases'] if case['id'] == 'screen-recording')
        target['title']['en'] = 'Screen <recording> & "test"'
        html = Pages(catalog, 'en').showcase()
        self.assertIn('alt="Screen &lt;recording&gt; &amp; &quot;test&quot;"', html)
        self.assertEqual(Images(html).images[0]['alt'], target['title']['en'])
        catalog['reports'] = []
        self.assertEqual(Images(Pages(catalog, 'en').showcase()).images, [])


if __name__ == '__main__': unittest.main()

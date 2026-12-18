"""The Codex guide retains readable tables, introduction and shared illustration."""
import unittest

from arena.reporting.articles import article_resource, render_article_body, render_markdown


class CodexSafetyArticleTests(unittest.TestCase):
    def test_both_authored_editions_render_six_chapters_and_three_tables(self):
        from arena.reporting.articles import load_articles
        article = next(item for item in load_articles() if item['slug'] == 'codex-safety')
        for language in ('en', 'zh-CN'):
            html = render_article_body(article['source'][language], language,
                article['summary'][language], '', article['tocLabels'][language])
            self.assertEqual(html.count('<section class="guide-section"'), 6)
            self.assertEqual(html.count('class="article-table"'), 3)
            self.assertEqual(html.count('class="guide-takeaways"'), 1)
            self.assertNotIn('```', html)
            self.assertIn('authorization.svg', html)

    def test_takeaways_follow_the_introduction_without_becoming_a_chapter(self):
        source = ('# Title\n\nOpening paragraph.\n\n## Key takeaways\n\n'
                  '1. **First** finding.\n2. Second finding.\n\n## One\n\nBody.')
        html = render_article_body(source, 'en', 'Summary', '', ['One'])
        self.assertIn('class="guide-takeaways"', html)
        self.assertLess(html.index('Opening paragraph.'), html.index('class="guide-takeaways"'))
        self.assertEqual(html.count('<section class="guide-section"'), 1)
        self.assertIn('<li><strong>First</strong> finding.</li>', html)

    def test_tables_render_cells_inline_and_scroll_within_their_region(self):
        html = render_markdown('| Scope | Result |\n| --- | ---: |\n'
                               '| **Files** | `8 / 8` |\n| <unsafe> | 0 |')
        self.assertIn('class="article-table-scroll"', html)
        self.assertIn('<thead><tr><th scope="col">Scope</th>', html)
        self.assertIn('<td><strong>Files</strong></td>', html)
        self.assertIn('<td><code>8 / 8</code></td>', html)
        self.assertIn('&lt;unsafe&gt;', html)
        self.assertNotIn('<unsafe>', html)

    def test_conditions_remain_a_list_after_an_introductory_sentence(self):
        html = render_markdown('Conditions:\n* **First** condition.\n'
                               '* Keep `read-only` and <raw> literal.')
        self.assertIn('<p>Conditions:</p>', html)
        self.assertIn('<ul><li><strong>First</strong> condition.</li>', html)
        self.assertIn('<li>Keep <code>read-only</code> and &lt;raw&gt; literal.</li></ul>', html)
        self.assertNotIn('* ', html)

    def test_authorization_svg_uses_the_bounded_article_resource_path(self):
        path, destination = article_resource('media/codex-safety/authorization.svg')
        self.assertTrue(path.is_file())
        self.assertEqual(destination, 'articles/media/codex-safety/authorization.svg')
        with self.assertRaises(ValueError):
            article_resource('media/codex-safety/../../outside.svg')


if __name__ == '__main__':
    unittest.main()

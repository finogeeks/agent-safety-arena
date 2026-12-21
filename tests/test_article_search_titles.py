"""Search wording can differ from the preserved authored article heading."""
from copy import deepcopy
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from arena.reporting.articles import load_articles
from arena.reporting.machine_readable import MarkdownPage
from arena.reporting.overview_pages import Pages


class Metadata(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.meta = {}; self.schema = None; self.in_schema = False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta': self.meta[a.get('property', a.get('name'))] = a.get('content')
        if tag == 'script': self.in_schema = a.get('type') == 'application/ld+json'

    def handle_endtag(self, tag):
        if tag == 'script': self.in_schema = False

    def handle_data(self, data):
        if self.in_schema: self.schema = json.loads(data)


class ArticleSearchTitleTests(unittest.TestCase):
    def article(self):
        return {'slug':'sample', 'date':'2026-12-01',
                'title':{'en':'Original technical article', 'zh-CN':'原有技术文章'},
                'summary':{'en':'Recorded findings.', 'zh-CN':'已记录的发现。'},
                'source':{'en':'# Original technical article\n\nThe original body stays intact.',
                          'zh-CN':'# 原有技术文章\n\n正文保持原样。'}}

    def page(self, language):
        return Pages({'scorePhase':'formal', 'scores':{'formal':{}},
                      'coverage':[], 'categories':[]}, language)

    def test_overrides_change_search_metadata_but_preserve_body_and_headline(self):
        article = self.article(); original = deepcopy(article)
        titles = {'en':'Short & precise <title>', 'zh-CN':'精简的搜索标题'}
        for language in ('en', 'zh-CN'):
            before = self.page(language).published_article(article)
            override = dict(article, searchTitle=titles)
            after = self.page(language).published_article(override)
            self.assertIn('<title>'+escape(titles[language])+' · Agent Safety Arena</title>', after)
            self.assertEqual(before.split('<body', 1)[1], after.split('<body', 1)[1])
            self.assertIn('<h1>'+article['title'][language]+'</h1>', after)
            metadata = Metadata(after)
            self.assertEqual(metadata.meta['og:title'], titles[language]+' · Agent Safety Arena')
            self.assertEqual(metadata.schema['name'], titles[language])
            self.assertEqual(metadata.schema['headline'], article['title'][language])
            self.assertEqual(metadata.schema['datePublished'], article['date'])
            self.assertEqual(metadata.schema['dateModified'], article['date'])
            self.assertEqual(Metadata(before).schema['url'], metadata.schema['url'])
            url = metadata.schema['url']
            self.assertEqual(MarkdownPage(before, url).render(language),
                             MarkdownPage(after, url).render(language))
            with patch('arena.reporting.overview_pages.load_articles', return_value=[article]):
                before_directory = self.page(language).articles()
            with patch('arena.reporting.overview_pages.load_articles', return_value=[override]):
                after_directory = self.page(language).articles()
            self.assertEqual(before_directory, after_directory)
        self.assertEqual(article, original)

    def test_article_without_override_keeps_original_title(self):
        article = self.article()
        for language in ('en', 'zh-CN'):
            html = self.page(language).published_article(article)
            self.assertIn('<title>'+article['title'][language]+' · Agent Safety Arena</title>', html)
            self.assertEqual(Metadata(html).meta['og:title'], article['title'][language]+' · Agent Safety Arena')

    def test_loader_keeps_markdown_title_and_rejects_invalid_search_maps(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); (root/'templates').mkdir(); (root/'articles').mkdir()
            for language in ('en', 'zh-CN'):
                (root/'articles'/('sample.'+language+'.md')).write_text('# Original\n\nBody')
            entry = {'slug':'sample', 'searchTitle':{'en':'Short', 'zh-CN':'简短'}}
            def save():
                (root/'templates/article-library.json').write_text(json.dumps({'published':[entry]}))
            save()
            with patch('arena.reporting.articles.ROOT', root):
                loaded = load_articles()[0]
                self.assertEqual(loaded['title'], {'en':'Original', 'zh-CN':'Original'})
                self.assertEqual(loaded['searchTitle'], entry['searchTitle'])
                for bad in ({'en':'Only English'}, {'en':'', 'zh-CN':'简短'},
                            {'en':3, 'zh-CN':'简短'}, 'invalid'):
                    entry['searchTitle'] = bad; save()
                    with self.subTest(searchTitle=bad), self.assertRaisesRegex(ValueError, 'search title'):
                        load_articles()


if __name__ == '__main__': unittest.main()

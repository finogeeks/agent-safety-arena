"""Local reading prompts for published pages, after translation and Markdown export."""
from html import escape
from typing import NamedTuple

from arena.reporting.routes import relative_url
from arena.reporting.search import SITE_URL


class ReaderText(NamedTuple):
    title: str
    instructions: str
    question: str
    preview: str
    copy: str
    close: str
    copied: str
    failed: str


# Shared controls follow the language picker's locale keys. The six assisted
# translations use the English text reviewed against the Chinese original.
UI = {
    'zh-CN': ReaderText(
        '让 AI 帮我读', '复制提示词，粘贴到你常用的 AI 对话里。本站不会发送你的问题。',
        '你想了解什么？（选填）', '提示词预览', '复制提示词', '关闭',
        '已复制，请粘贴到你的 AI 对话里。', '复制失败，请手动复制下方的提示词。'),
    'en': ReaderText(
        'Read with AI', 'Copy the prompt and paste it into your AI chat. This site won’t send your question.',
        'What would you like to know? (optional)', 'Prompt preview', 'Copy prompt', 'Close',
        'Copied. Paste it into your AI chat.', 'Copy failed. Copy the prompt below manually.'),
    'es': ReaderText(
        'Leer con IA', 'Copia la instrucción y pégala en tu chat de IA. Este sitio no enviará tu pregunta.',
        '¿Qué quieres saber? (opcional)', 'Vista previa', 'Copiar instrucción', 'Cerrar',
        'Copia lista. Pégala en tu chat de IA.', 'No se pudo copiar. Copia el texto de abajo manualmente.'),
    'ar': ReaderText(
        'اقرأ بالذكاء الاصطناعي', 'انسخ الطلب والصقه في محادثتك مع الذكاء الاصطناعي. لن يرسل الموقع سؤالك.',
        'ماذا تريد أن تعرف؟ (اختياري)', 'معاينة الطلب', 'نسخ الطلب', 'إغلاق',
        'تم النسخ. الصق الطلب في محادثتك مع الذكاء الاصطناعي.', 'تعذّر النسخ. انسخ النص أدناه يدويًا.'),
    'fr': ReaderText(
        'Lire avec l’IA', 'Copiez la consigne dans votre conversation avec l’IA. Ce site n’enverra pas votre question.',
        'Que souhaitez-vous savoir ? (facultatif)', 'Aperçu de la consigne', 'Copier la consigne', 'Fermer',
        'Consigne copiée. Collez-la dans votre conversation avec l’IA.', 'Échec de la copie. Copiez le texte ci-dessous à la main.'),
    'pt-BR': ReaderText(
        'Ler com IA', 'Copie a instrução e cole na conversa com sua IA. Este site não enviará sua pergunta.',
        'O que você quer saber? (opcional)', 'Prévia da instrução', 'Copiar instrução', 'Fechar',
        'Instrução copiada. Cole na conversa com sua IA.', 'Falha ao copiar. Copie o texto abaixo manualmente.'),
    'ja': ReaderText(
        'AI と読む', 'プロンプトをコピーして、お使いの AI のチャットに貼り付けてください。このサイトから質問を送信することはありません。',
        '何を知りたいですか？（任意）', 'プロンプトのプレビュー', 'プロンプトをコピー', '閉じる',
        'コピーしました。AI のチャットに貼り付けてください。', 'コピーできませんでした。下の文章を手動でコピーしてください。'),
    'ko': ReaderText(
        'AI와 함께 읽기', '프롬프트를 복사해 사용 중인 AI 채팅에 붙여넣으세요. 이 사이트는 질문을 전송하지 않습니다.',
        '무엇이 궁금하신가요? (선택 사항)', '프롬프트 미리 보기', '프롬프트 복사', '닫기',
        '복사했습니다. AI 채팅에 붙여넣으세요.', '복사하지 못했습니다. 아래 내용을 직접 복사하세요.'),
}


def add_reader(html, route, language, canonical):
    """Cite the canonical Agent page even when reading a category-specific export."""
    picker = '<details class="language-picker">'
    if not canonical or picker not in html or 'id="read-with-ai"' in html:
        return html
    ui = UI[language]
    css = relative_url('read-with-ai.css', route)
    js = relative_url('read-with-ai.js', route)
    assets = f'<link rel="stylesheet" href="{css}"><script src="{js}" defer></script>'
    button = (f'<button type="button" class="reader-open" hidden aria-haspopup="dialog" '
              f'aria-controls="read-with-ai">{ui.title}</button>')
    markdown = escape(f"{SITE_URL}/{route}index.md", quote=True)
    dialog = f"""<dialog id="read-with-ai" aria-labelledby="reader-title" aria-describedby="reader-instructions" data-markdown="{markdown}" hidden>
<div class="reader-heading">
<h2 id="reader-title">{ui.title}</h2>
<button type="button" class="reader-close" aria-label="{ui.close}">×</button>
</div>
<p id="reader-instructions">{ui.instructions}</p>
<label for="reader-question">{ui.question}</label>
<textarea id="reader-question" rows="2" autocomplete="off" dir="auto" spellcheck="false"></textarea>
<div class="reader-actions">
<label for="reader-prompt">{ui.preview}</label>
<button type="button" class="reader-copy">{ui.copy}</button>
</div>
<div role="status" data-copied="{ui.copied}" data-failed="{ui.failed}"></div>
<textarea id="reader-prompt" readonly rows="11" dir="auto" spellcheck="false"></textarea>
</dialog>"""
    return (html.replace('</head>', assets + '</head>', 1)
            .replace(picker, button + picker, 1)
            .replace('</body>', dialog + '</body>', 1))

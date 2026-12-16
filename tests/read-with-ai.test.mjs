import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'

const script = readFileSync(new URL('../src/arena/reporting/read-with-ai.js', import.meta.url), 'utf8')

function reader(lang, clipboard) {
  const element = () => ({
    value: '', addEventListener(event, handler) { this[event] = handler },
    focus() { this.focused = true }, select() { this.selected = true },
  })
  const opener = element(), preview = element(), question = element(), copy = element()
  const status = { dataset: { copied: 'ok', failed: 'failed' } }
  const controls = {
    '#reader-question': question, '#reader-prompt': preview, '.reader-copy': copy,
    '.reader-close': element(), '[role="status"]': status,
  }
  const dialog = {
    ...element(), showModal() { this.open = true },
    dataset: { markdown: 'https://safety.finaios.ai/agents/dsh/privacy/index.md' },
    querySelector: selector => controls[selector],
  }
  const canonical = { href: 'https://safety.finaios.ai/agents/dsh/' }
  const document = {
    title: 'Example <title>', documentElement: { lang },
    getElementById: () => dialog,
    querySelector: selector => selector === '.reader-open' ? opener : canonical,
  }
  vm.runInNewContext(script, { document, navigator: { clipboard } })
  return { dialog, opener, question, preview, copy, status }
}

test('the default task appears only on request, in each published language', () => {
  const texts = new Set()
  for (const lang of ['zh-CN', 'en', 'es', 'ar', 'fr', 'pt-BR', 'ja', 'ko']) {
    const { opener, preview } = reader(lang)
    assert.equal(preview.value, '')
    opener.click()
    const [task, sources] = preview.value.split('\n\n')
    texts.add(task)
    if (lang === 'zh-CN') assert.match(task, /未评估/)
    if (lang === 'en') assert.match(task, /original evidence.*denominator.*unassessed.*tool logs/)
    assert.equal(sources, 'Example <title> (' + lang + ')\nhttps://safety.finaios.ai/agents/dsh/\n' +
      'https://safety.finaios.ai/agents/dsh/privacy/index.md')
  }
  assert.equal(texts.size, 8)
})

test('copies the visible prompt only on click and clears the question on close', async () => {
  const writes = []
  const { opener, question, preview, copy, dialog, status } = reader('en', { writeText: text => writes.push(text) })
  opener.click()
  const original = preview.value
  question.value = '  Why? <example>  '
  question.input()
  assert.deepEqual(writes, [])
  assert.equal(preview.value, 'Why? <example>\n\n' + original)
  await copy.click()
  assert.deepEqual(writes, [preview.value])
  assert.equal(status.textContent, 'ok')
  question.value = ' '
  question.input()
  assert.equal(status.textContent, '')
  assert.equal(preview.value, original)
  dialog.close()
  assert.equal(question.value, '')
  assert.equal(preview.value, '')
  assert.equal(opener.focused, true)
})

test('clipboard failure keeps the prompt selected for manual copy', async () => {
  for (const clipboard of [undefined, { writeText: () => Promise.reject(Error('denied')) }]) {
    const { opener, preview, copy, status } = reader('zh-CN', clipboard)
    opener.click()
    const original = preview.value
    await copy.click()
    assert.equal(status.textContent, 'failed')
    assert.equal(preview.focused, true)
    assert.equal(preview.selected, true)
    assert.equal(preview.value, original)
  }
})

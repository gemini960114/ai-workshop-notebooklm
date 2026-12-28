// 由根目錄的 Markdown 產生 docs/guide/*.md，教學內容只需要維護一份。
// npm run docs:dev 和 docs:build 會自動執行。
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { GUIDE_PAGES } from './pages.mjs'
import { githubSlugify } from './slugify.mjs'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..')
const REPO = 'https://github.com/gemini960114/ai-workshop-notebooklm'
const README = 'README.md'
const INSTALL = 'NotebookLM_安裝與登入指南.md'
const TUTORIAL = 'NotebookLM_自然語言製作素材範例_天山棉花.md'

const read = (name) => readFileSync(join(ROOT, name), 'utf8').replace(/\r\n/g, '\n')

// 逐行處理，並標示該行是否在程式碼區塊內（區塊內的 # 不是標題）。
function* scan(markdown) {
  let fenced = false
  for (const line of markdown.split('\n')) {
    const fence = /^\s*```/.test(line)
    yield { line, code: fenced || fence }
    if (fence) fenced = !fenced
  }
}

// 把範例教學切成 { 編號: { title, lines } }；第 4 節再依 4.x 切開。
function splitTutorial(markdown) {
  const sections = {}
  let current = null
  for (const { line, code } of scan(markdown)) {
    const m = !code && line.match(/^(##|###) (\d+(?:\.\d+)?)\.? (.+)$/)
    if (m) {
      current = { title: m[3], heading: line.replace(/^#+ /, ''), lines: [] }
      if (sections[m[2]]) throw new Error(`章節編號重複：${m[2]}`)
      sections[m[2]] = current
    } else if (current) current.lines.push(line)
  }
  return sections
}

const sections = splitTutorial(read(TUTORIAL))

// 範例教學新增或刪除章節卻沒有更新 pages.mjs 時，讓建置失敗，避免漏內容。
const used = GUIDE_PAGES.flatMap((p) => p.sections)
const missing = used.filter((id) => !sections[id])
const unused = Object.keys(sections).filter((id) => id !== '4' && !used.includes(id))
if (missing.length || unused.length) {
  throw new Error(`scripts/pages.mjs 與範例教學不一致。找不到：${missing}；未使用：${unused}`)
}

// 範例教學的標題錨點 -> 所在頁面
const anchorPage = new Map()
for (const { page, sections: ids } of GUIDE_PAGES) {
  for (const id of ids) {
    anchorPage.set(githubSlugify(sections[id].heading), page)
    for (const { line, code } of scan(sections[id].lines.join('\n'))) {
      const m = !code && line.match(/^#+ (.+)$/)
      if (m) anchorPage.set(githubSlugify(m[1]), page)
    }
  }
}

function rewriteLink(target, from) {
  if (/^(https?:|mailto:)/.test(target)) return target
  const [rawPath, hash] = decodeURIComponent(target).split('#')
  const path = rawPath.replace(/^\.\//, '')
  if (path === '' && from !== TUTORIAL) return target
  if (path === '' || path === TUTORIAL) {
    if (!hash) return './materials'
    const page = anchorPage.get(hash)
    if (!page) throw new Error(`${from}：找不到錨點 #${hash}`)
    return `./${page}#${hash}`
  }
  const suffix = hash ? `#${hash}` : ''
  if (path === README) return `./setup${suffix}`
  if (path === INSTALL) return `./install${suffix}`
  return `${REPO}/${path.endsWith('/') ? 'tree' : 'blob'}/main/${encodeURI(path)}`
}

function convert(markdown, from, promote = 0) {
  const out = []
  for (const { line, code } of scan(markdown)) {
    if (code) {
      out.push(line)
      continue
    }
    const text = promote ? line.replace(new RegExp(`^#{${promote}}(#+ )`), '$1') : line
    out.push(text.replace(/\]\(([^)\s]+)\)/g, (_, t) => `](${rewriteLink(t, from)})`))
  }
  return out.join('\n').trim() + '\n'
}

mkdirSync(join(ROOT, 'docs', 'guide'), { recursive: true })
function write(page, content, source) {
  const editLink = source ? `---\nsourceFile: ${JSON.stringify(source)}\n---\n\n` : ''
  writeFileSync(join(ROOT, 'docs', 'guide', `${page}.md`), editLink + content)
  console.log(`synced docs/guide/${page}.md`)
}

// 安裝：README 的「1. 安裝」
const setup = read(README).match(/^## 1\. 安裝\n([\s\S]*?)(?=^## )/m)
if (!setup) throw new Error('README.md 找不到「## 1. 安裝」')
write('setup', `# 快速安裝\n\n${convert(setup[1], README, 1)}`, README)
write('install', convert(read(INSTALL), INSTALL), INSTALL)

// 教學各頁：章節標題統一成 ##，底下的標題跟著升一級
for (const { page, title, sections: ids } of GUIDE_PAGES) {
  const body = ids.map((id) => {
    const s = sections[id]
    return `## ${s.heading}\n\n${convert(s.lines.join('\n'), TUTORIAL, id.includes('.') ? 1 : 0)}`
  })
  write(page, `# ${title}\n\n${body.join('\n')}`, TUTORIAL)
}

// 提示詞速查表：收集教學裡所有 ```text 區塊
let prompts = '# 提示詞速查表\n\n所有可以直接貼上的提示詞都在這裡，按右上角的按鈕就能複製。標示「網頁」的請貼到 NotebookLM 網頁，其他貼給 AI agent。\n'
let count = 0
for (const { page, title, sections: ids } of GUIDE_PAGES) {
  const blocks = []
  for (const id of ids) {
    let heading = sections[id].title
    let buffer = null
    for (const line of sections[id].lines) {
      if (buffer) {
        buffer.push(line)
        if (line === '```') {
          const web = /沉浸式|網頁操作/.test(heading) && !heading.includes('（網頁操作）') ? '（網頁）' : ''
          blocks.push(`**${heading.replace('（網頁操作）', '（網頁）')}${web}**\n\n${buffer.join('\n')}\n`)
          count += 1
          buffer = null
        }
      } else if (line === '```text') buffer = [line]
      else if (/^#+ /.test(line)) heading = line.replace(/^#+ /, '')
    }
  }
  if (blocks.length) prompts += `\n## ${title}\n\n[看完整說明](./${page})\n\n${blocks.join('\n')}`
}
write('prompts', prompts)
console.log(`共 ${count} 段提示詞`)

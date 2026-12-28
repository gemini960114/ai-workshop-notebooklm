import { defineConfig } from 'vitepress'
import { GUIDE_PAGES } from '../../scripts/pages.mjs'
import { githubSlugify } from '../../scripts/slugify.mjs'

const REPO = 'https://github.com/gemini960114/ai-workshop-notebooklm'
const links = (pages) => GUIDE_PAGES.filter((p) => pages.includes(p.page)).map((p) => ({ text: p.title, link: `/guide/${p.page}` }))

// 靜態網頁（docs/public/showcase），不是 VitePress 頁面，所以另開新分頁
const showcase = { text: '練習成果', link: '/showcase/index.html', target: '_blank' }
const start = [
  { text: '課程總覽', link: '/overview' },
  { text: '成品範例', link: '/examples' },
  showcase,
  { text: '快速安裝', link: '/guide/setup' },
  ...links(['prepare']),
]
const make = links(['materials', 'source', 'report-slides', 'audio', 'charts-quiz', 'video-comic-web', 'showcase'])
const more = links(['web-settings', 'your-topic'])
const appendix = [
  { text: '提示詞速查表', link: '/guide/prompts' },
  ...links(['reference']),
  { text: '完整安裝與登入指南', link: '/guide/install' },
]

export default defineConfig({
  lang: 'zh-TW',
  title: 'NotebookLM 自然語言工作坊',
  description: '用中文告訴 AI agent 想要什麼，由它操作 NotebookLM 製作報告、簡報、語音等素材',
  base: '/ai-workshop-notebooklm/',
  head: [['meta', { name: 'theme-color', content: '#2f7d5b' }]],
  // 避免 Windows 上 d: 和 D: 大小寫不同造成建置失敗
  vite: { resolve: { preserveSymlinks: true } },
  markdown: {
    anchor: { slugify: githubSlugify },
    codeCopyButtonTitle: '複製',
  },
  // 中文放在根路徑，就是預設語言；之後要加英文版，在這裡新增 en 即可。
  locales: { root: { label: '繁體中文', lang: 'zh-TW' } },
  // 「練習成果」是靜態網頁，上一頁／下一頁要跳過它
  transformPageData({ relativePath, frontmatter }) {
    if (relativePath === 'examples.md') frontmatter.next = { text: '快速安裝', link: '/guide/setup' }
    if (relativePath === 'guide/setup.md') frontmatter.prev = { text: '成品範例', link: '/examples' }
  },
  themeConfig: {
    nav: [
      { text: '首頁', link: '/' },
      { text: '課程總覽', link: '/overview' },
      { text: '製作素材', items: make },
      { text: '成品範例', link: '/examples' },
      showcase,
      { text: '提示詞速查表', link: '/guide/prompts' },
    ],
    sidebar: [
      { text: '開始', items: start },
      { text: '製作素材', items: make },
      { text: '進階', items: more },
      { text: '附錄', items: appendix },
    ],
    socialLinks: [{ icon: 'github', link: REPO }],
    editLink: {
      pattern: ({ filePath, frontmatter }) => {
        const file = frontmatter.sourceFile ?? (filePath.startsWith('guide/') ? 'scripts/sync-docs.mjs' : `docs/${filePath}`)
        return `https://github.com/gemini960114/ai-workshop-notebooklm/blob/main/${encodeURI(file)}`
      },
      text: '在 GitHub 查看原始檔',
    },
    outline: { label: '本頁內容', level: [2, 3] },
    docFooter: { prev: '上一頁', next: '下一頁' },
    darkModeSwitchLabel: '外觀',
    lightModeSwitchTitle: '切換到淺色模式',
    darkModeSwitchTitle: '切換到深色模式',
    sidebarMenuLabel: '選單',
    returnToTopLabel: '回到頂端',
    skipToContentLabel: '跳到主要內容',
    notFound: {
      title: '找不到這個頁面',
      quote: '網址可能已經更改，請從首頁重新開始。',
      linkLabel: '回到首頁',
      linkText: '回到首頁',
    },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜尋', buttonAriaLabel: '搜尋' },
          modal: {
            displayDetails: '顯示詳細內容',
            resetButtonTitle: '清除搜尋',
            backButtonTitle: '關閉搜尋',
            noResultsText: '找不到相關內容',
            footer: { selectText: '選擇', navigateText: '切換', closeText: '關閉' },
          },
        },
        // 預設斷詞以空白為界，中文整句會變成一個詞；改成中文逐字、英文逐詞。
        miniSearch: {
          options: { tokenize: (text) => text.toLowerCase().match(/\p{Script=Han}|[\p{L}\p{N}_-]+?(?=\p{Script=Han}|[^\p{L}\p{N}_-]|$)/gu) ?? [] },
          searchOptions: { combineWith: 'AND', fuzzy: false },
        },
      },
    },
    footer: {
      message: '用自然語言操作 NotebookLM，讓 AI 先發揮，再加入自己的想法',
      copyright: 'Copyright © 2026 NotebookLM 自然語言工作坊',
    },
  },
})

// 和 GitHub 相同的標題錨點規則，讓 Markdown 內的連結在 GitHub 和網站都能用。
export function githubSlugify(text) {
  return text
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{M}\p{N}\p{Pc}\- ]/gu, '')
    .replace(/ /g, '-')
}

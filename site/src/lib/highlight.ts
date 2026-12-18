// Syntax highlighting behind one function, so the rest of the site never touches
// the highlighter directly. To switch highlighters, rewrite only this file.
//
// Run it only in server code (+page.server.ts, +server.ts): with prerendering the
// colours are baked into the HTML at build time and no highlighter ships to the browser.
import { bundledLanguages, codeToHtml, type BundledLanguage } from 'shiki';

const THEME = 'nord';

/** The language comes from the file extension ("part1.py" → py), so any language works. */
function languageOf(filename: string): BundledLanguage | 'text' {
	const ext = filename.split('.').pop()?.toLowerCase() ?? '';
	return ext in bundledLanguages ? (ext as BundledLanguage) : 'text';
}

/** Highlighted HTML (a <pre> block) for `code`. Unknown file types come back as plain text. */
export async function highlight(code: string, filename: string): Promise<string> {
	return codeToHtml(code, { lang: languageOf(filename), theme: THEME });
}

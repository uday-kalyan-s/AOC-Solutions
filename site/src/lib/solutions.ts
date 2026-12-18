// Index of the repo's Solutions/<year>/<language>/day<x>/<file> tree.
// Resolved by Vite at build time, so years and languages are picked up from the
// folder structure (nothing is hard-coded) and the result works as a static site.
// Files are loaded lazily as raw text, only when a problem page asks for them.
//
// Text files and anything named like an input are excluded, so a puzzle input left
// inside Solutions/ is never published on a problem page.
const files = import.meta.glob<string>(
	[
		'../../../Solutions/*/*/day*/*.*',
		'!**/*.txt',
		'!**/{data,input,sample}*'
	],
	{ query: '?raw', import: 'default' }
);

export type Status = 'gold' | 'silver' | 'none';

export interface SolutionFile {
	name: string;
	load: () => Promise<string>;
}

// year -> language -> day -> files
const index = new Map<number, Map<string, Map<number, SolutionFile[]>>>();

for (const [path, load] of Object.entries(files)) {
	const m = path.match(/Solutions\/(\d+)\/([^/]+)\/day(\d+)\/([^/]+)$/);
	if (!m) continue;
	const [, y, language, d, name] = m;
	const year = Number(y);
	const day = Number(d);
	const langs = index.get(year) ?? index.set(year, new Map()).get(year)!;
	const days = langs.get(language) ?? langs.set(language, new Map()).get(language)!;
	const list = days.get(day) ?? days.set(day, []).get(day)!;
	list.push({ name, load });
}

const rank = (n: string) => (/^part1\./.test(n) ? 0 : /^part2\./.test(n) ? 1 : /^soln\./.test(n) ? 2 : 3);
for (const langs of index.values())
	for (const days of langs.values())
		for (const list of days.values()) list.sort((a, b) => rank(a.name) - rank(b.name) || a.name.localeCompare(b.name));

export function years(): number[] {
	return [...index.keys()].sort((a, b) => a - b);
}

export function hasYear(year: number): boolean {
	return index.has(year);
}

export function languages(year: number): string[] {
	return [...(index.get(year)?.keys() ?? [])].sort();
}

/** AoC ran 25 days a year until 2025, which has 12. */
export function dayCount(year: number): number {
	return year >= 2025 ? 12 : 25;
}

export function dayFiles(year: number, language: string, day: number): SolutionFile[] {
	return index.get(year)?.get(language)?.get(day) ?? [];
}

export type Part = 1 | 2;

/** Whether a part is solved: its own partN.* file, or a soln.* file covering both parts. */
export function solved(year: number, language: string, day: number, part: Part): boolean {
	return dayFiles(year, language, day).some(
		(f) => f.name.startsWith(`part${part}.`) || f.name.startsWith('soln.')
	);
}

/**
 * Run time of one part, e.g. "4.27ms", "38.1µs", "412µs"; null if that part isn't solved.
 * PLACEHOLDER: a stable pseudo-random value per year/language/day/part (mostly µs and ms,
 * rarely seconds), until real numbers come from Results/<year>/<language>-performance.csv.
 * It must not use Math.random(), or the server and browser would render different values.
 */
export function runTime(year: number, language: string, day: number, part: Part): string | null {
	if (!solved(year, language, day, part)) return null;
	let h = 2166136261;
	for (const c of `${year}/${language}/${day}/${part}`) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
	h = Math.imul(h ^ (h >>> 16), 0x85ebca6b);
	h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
	h ^= h >>> 16;
	const r = (h >>> 0) / 2 ** 32; // 0..1
	const micros = 10 ** (r * 6.3); // ~1µs .. ~2s on a log scale
	const [value, unit] = micros < 1000 ? [micros, 'µs'] : micros < 1e6 ? [micros / 1e3, 'ms'] : [micros / 1e6, 's'];
	const digits = value < 10 ? 2 : value < 100 ? 1 : 0;
	return `${value.toFixed(digits)}${unit}`;
}

/** gold: both parts (or a single soln.* file); silver: one part; none: nothing. */
export function status(year: number, language: string, day: number): Status {
	const p1 = solved(year, language, day, 1);
	const p2 = solved(year, language, day, 2);
	return p1 && p2 ? 'gold' : p1 || p2 ? 'silver' : 'none';
}

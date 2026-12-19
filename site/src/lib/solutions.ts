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

// Timings from update-results.py: Results/<year>/<language>-performance.csv (day,part,seconds).
// Read at build time; a missing file just means no timings for that year/language.
const perfFiles = import.meta.glob<string>('../../../Results/*/*-performance.csv', {
	query: '?raw',
	import: 'default',
	eager: true
});

// "year/language/day/part" -> seconds
const timings = new Map<string, number>();
for (const [path, csv] of Object.entries(perfFiles)) {
	const m = path.match(/Results\/(\d+)\/(.+)-performance\.csv$/);
	if (!m) continue;
	const [, year, language] = m;
	for (const line of csv.trim().split(/\r?\n/).slice(1)) {
		const [day, part, seconds] = line.split(',').map(Number);
		if (Number.isFinite(seconds)) timings.set(`${year}/${language}/${day}/${part}`, seconds);
	}
}

function formatSeconds(seconds: number): string {
	const [value, unit] =
		seconds >= 1 ? [seconds, 's'] : seconds >= 1e-3 ? [seconds * 1e3, 'ms'] : [seconds * 1e6, 'µs'];
	const digits = value < 10 ? 2 : value < 100 ? 1 : 0;
	return `${value.toFixed(digits)}${unit}`;
}

/**
 * Run time of one part from Results/, e.g. "4.27ms", "38.1µs", "412µs".
 * "✓" if the part is solved but has no timing yet; null if it isn't solved.
 */
export function runTime(year: number, language: string, day: number, part: Part): string | null {
	if (!solved(year, language, day, part)) return null;
	const seconds = timings.get(`${year}/${language}/${day}/${part}`);
	return seconds === undefined ? '✓' : formatSeconds(seconds);
}

/** gold: both parts (or a single soln.* file); silver: one part; none: nothing. */
export function status(year: number, language: string, day: number): Status {
	const p1 = solved(year, language, day, 1);
	const p2 = solved(year, language, day, 2);
	return p1 && p2 ? 'gold' : p1 || p2 ? 'silver' : 'none';
}

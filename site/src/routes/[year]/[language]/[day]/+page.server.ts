import { error } from '@sveltejs/kit';
import { highlight } from '#lib/highlight.ts';
import { dayFiles } from '#lib/solutions.ts';
import type { PageServerLoad } from './$types';

// Server-only, so highlighting happens at build time and stays out of the browser bundle.
export const load: PageServerLoad = async ({ params }) => {
	const year = Number(params.year);
	const day = Number(params.day.match(/^day(\d+)$/)?.[1]);
	const files = dayFiles(year, params.language, day);
	if (!files.length) error(404, `No ${params.language} solution for ${params.year} day ${params.day}`);

	return {
		year,
		day,
		language: params.language,
		files: await Promise.all(
			files.map(async (f) => ({ name: f.name, html: await highlight(await f.load(), f.name) }))
		)
	};
};

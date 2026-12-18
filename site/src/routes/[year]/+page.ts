import { error } from '@sveltejs/kit';
import { hasYear } from '#lib/solutions.ts';
import type { PageLoad } from './$types';

export const load: PageLoad = ({ params }) => {
	const year = Number(params.year);
	if (!/^\d{4}$/.test(params.year) || !hasYear(year)) error(404, `No solutions for ${params.year}`);
	return { year };
};

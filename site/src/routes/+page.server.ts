import { descriptionHtml } from '#lib/description.ts';
import type { PageServerLoad } from './$types';

// Server-only, so description.html is read at build time.
export const load: PageServerLoad = () => ({ description: descriptionHtml() });

import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

// Set by the GitHub Pages workflow to "/<repo-name>", because a project site is served
// from <username>.github.io/<repo-name>/. Empty locally and for a <username>.github.io repo.
const base = (process.env.BASE_PATH ?? '') as '' | `/${string}`;

export default defineConfig({
	server: {
		fs: {
			// The site's content lives in the repo root, outside this app. Allow only what
			// the site uses, so even the dev server never serves data/ (puzzle inputs).
			allow: ['../Solutions', '../Results', '../description.html']
		}
	},
	plugins: [
		sveltekit({
			compilerOptions: {
				// Force runes mode for the project, except for libraries. Can be removed in svelte 6.
				runes: ({ filename }) =>
					filename.split(/[/\\]/).includes('node_modules') ? undefined : true
			},
			// A fully static site (every page is prerendered), ready for GitHub Pages.
			adapter: adapter({ fallback: '404.html' }),
			paths: { base }
		})
	]
});

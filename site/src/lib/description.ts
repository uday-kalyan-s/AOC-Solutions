// The landing page text: an HTML snippet in description.html at the repo root,
// read at build time. Server-only: import it from +page.server.ts.
//
// The snippet is inserted as-is (not sanitised), which is fine for your own file.

// A glob rather than a plain import, so a missing file leaves the section empty
// instead of failing the build. The dev server reloads when the file changes.
const files = import.meta.glob<string>('../../../description.html', {
	query: '?raw',
	import: 'default',
	eager: true
});

/** Contents of description.html, or '' if the file doesn't exist. */
export function descriptionHtml(): string {
	return (Object.values(files)[0] ?? '').trim();
}

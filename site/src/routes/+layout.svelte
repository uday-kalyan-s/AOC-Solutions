<script lang="ts">
	import favicon from '#lib/assets/favicon.svg';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

{@render children()}

<style>
	:global(:root) {
		/* Nord palette: https://www.nordtheme.com/docs/colors-and-palettes */
		--nord0: #2e3440;
		--nord1: #3b4252;
		--nord2: #434c5e;
		--nord3: #4c566a;
		--nord4: #d8dee9;
		--nord5: #e5e9f0;
		--nord6: #eceff4;
		--nord7: #8fbcbb;
		--nord8: #88c0d0;
		--nord9: #81a1c1;
		--nord10: #5e81ac;
		--nord11: #bf616a;
		--nord12: #d08770;
		--nord13: #ebcb8b;
		--nord14: #a3be8c;
		--nord15: #b48ead;
		color-scheme: dark;
		/* No rubber-band bounce when scrolling past the top or bottom. */
		overscroll-behavior: none;
	}
	:global(body) {
		margin: 0;
		overscroll-behavior: none;
		background: var(--nord0);
		color: var(--nord4);
		font-family: system-ui, -apple-system, 'Segoe UI', sans-serif;
	}
</style>

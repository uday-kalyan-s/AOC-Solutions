<script lang="ts">
	import { resolve } from '$app/paths';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();

	const puzzle = $derived(`https://adventofcode.com/${data.year}/day/${data.day}`);
</script>

<svelte:head>
	<title>Day {data.day} · {data.year} · {data.language}</title>
</svelte:head>

<main>
	<a class="back" href={resolve('/[year]', { year: String(data.year) })}>{data.year}</a>

	<header>
		<h1>Day {data.day}</h1>
		<p><a href={puzzle} target="_blank" rel="noreferrer">{puzzle}</a></p>
	</header>

	{#each data.files as file (file.name)}
		<section>
			<h2>{file.name}</h2>
			<!-- Highlighted at build time by #lib/highlight.ts; the highlighter escapes the code. -->
			<div class="code">{@html file.html}</div>
		</section>
	{/each}
</main>

<style>
	main {
		max-width: 60rem;
		margin: 0 auto;
		padding: 1.5rem clamp(1rem, 4vw, 3rem) 4rem;
	}
	a {
		color: var(--nord8);
	}
	.back {
		text-decoration: none;
	}
	h1 {
		color: var(--nord6);
		margin: 1.5rem 0 0.5rem;
	}
	h2 {
		font-size: 0.95rem;
		font-family: ui-monospace, monospace;
		color: var(--nord4);
		margin: 2rem 0 0.5rem;
	}
	/* The highlighter sets its own inline background; keep the page's code box look. */
	.code :global(pre) {
		margin: 0;
		background: var(--nord1) !important;
		border: 1px solid var(--nord2);
		border-radius: 0.5rem;
		padding: 1rem;
		overflow-x: auto;
		font-size: 0.85rem;
		line-height: 1.5;
	}
</style>

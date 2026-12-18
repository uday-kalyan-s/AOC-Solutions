<script lang="ts">
	import ForestPage from '#lib/ForestPage.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<ForestPage title="Advent of Code" accent="Solutions">
	{#if data.description}
		<!-- description.html from the repo root, loaded at build time by #lib/description.ts -->
		<div class="intro">{@html data.description}</div>
	{/if}
</ForestPage>

<style>
	.intro {
		max-width: 40rem;
		margin: 0 auto;
		font-size: 1.05rem;
		line-height: 1.7;
		color: var(--nord4);
	}
	.intro :global(p) {
		margin: 0 0 1rem;
	}
	.intro :global(a) {
		color: var(--nord8);
	}
	.intro :global(strong) {
		color: var(--nord6);
	}
</style>

<script lang="ts">
	import type { Snippet } from 'svelte';
	import { resolve } from '$app/paths';
	import banner from './assets/forest-banner.svg';
	import { years } from './solutions';

	// Shared layout: year tabs, a title, page content, and the forest banner at the bottom.
	let {
		title,
		accent,
		year,
		children
	}: {
		title: string;
		/** Second part of the title, shown in blue (e.g. the year). */
		accent?: string;
		/** Highlights this year's tab. */
		year?: number;
		children: Snippet;
	} = $props();

	let sky: HTMLElement;
	let content: HTMLElement;
	let bannerEl: HTMLElement;

	// Pinned nav/banner and the blur strip are only used when the page actually needs to scroll.
	// Otherwise (the usual 1 language × 25 days) everything stays static, with no tiny scroll range.
	let scrollable = $state(false);

	$effect(() => {
		const check = () => {
			const pad = getComputedStyle(sky);
			const needed =
				content.offsetHeight + parseFloat(pad.paddingTop) + parseFloat(pad.paddingBottom);
			scrollable = needed > window.innerHeight - bannerEl.offsetHeight;
		};
		const ro = new ResizeObserver(check);
		ro.observe(content);
		ro.observe(bannerEl);
		window.addEventListener('resize', check);
		check();
		return () => {
			ro.disconnect();
			window.removeEventListener('resize', check);
		};
	});
</script>

<svelte:head>
	<title>{accent ? `${title} ${accent}` : title}</title>
</svelte:head>

<div class="page" class:scrollable>
	<section class="sky" bind:this={sky}>
		<div class="content" bind:this={content}>
		<nav aria-label="Years">
			{#each years() as y (y)}
				<a
					href={resolve('/[year]', { year: String(y) })}
					aria-current={y === year ? 'page' : undefined}>{y}</a
				>
			{/each}
		</nav>

		<h1>{title}{#if accent}{' '}<span>{accent}</span>{/if}</h1>

		{@render children()}
		</div>
		<!-- Lets the last row clear the blur strip when scrolled to the end. -->
		{#if scrollable}<div class="end-space" aria-hidden="true"></div>{/if}
	</section>

	<!-- When scrolling, sticks to the bottom of the viewport; content scrolls underneath and blurs out above it. -->
	<div class="banner" bind:this={bannerEl}>
		<img src={banner} alt="" />
	</div>
</div>

<style>
	.page {
		min-height: 100vh;
		display: flex;
		flex-direction: column;
		/* Same colour as the top of the banner's sky, so the two blend. */
		background: var(--nord1);
	}
	.sky {
		--gutter: clamp(1rem, 4vw, 3rem);
		flex: 1;
		padding: 0 var(--gutter) 2rem;
	}
	.content {
		/* Contain child margins so offsetHeight is the full content height. */
		display: flow-root;
	}
	.end-space {
		height: 2rem;
	}
	nav {
		/* Spans the full width so, when pinned, nothing shows beside it. */
		margin: 0 calc(-1 * var(--gutter));
		padding: 1.5rem var(--gutter) 0.75rem;
		background: var(--nord1);
		display: flex;
		flex-wrap: wrap;
		gap: 0.25rem;
		border-bottom: 1px solid var(--nord3);
	}
	.scrollable nav {
		position: sticky;
		top: 0;
		z-index: 1;
	}
	nav a {
		color: var(--nord4);
		text-decoration: none;
		padding: 0.3rem 0.75rem;
		border-radius: 0.4rem;
		opacity: 0.7;
	}
	nav a:hover {
		opacity: 1;
		background: var(--nord2);
	}
	nav a[aria-current='page'] {
		opacity: 1;
		color: var(--nord0);
		background: var(--nord9);
	}
	h1 {
		text-align: center;
		font-weight: 600;
		font-size: clamp(1.8rem, 4vw, 2.6rem);
		margin: 2.5rem 0 2rem;
		color: var(--nord6);
	}
	h1 span {
		color: var(--nord9);
	}
	.scrollable .banner {
		position: sticky;
		bottom: 0;
		z-index: 1;
	}
	/* Progressive blur over whatever content is scrolling behind, just above the banner. */
	.scrollable .banner::before {
		content: '';
		position: absolute;
		left: 0;
		right: 0;
		bottom: 100%;
		height: 3.5rem;
		pointer-events: none;
		backdrop-filter: blur(6px);
		-webkit-backdrop-filter: blur(6px);
		background: linear-gradient(to bottom, transparent, var(--nord1));
		mask-image: linear-gradient(to bottom, transparent, #000 70%);
		-webkit-mask-image: linear-gradient(to bottom, transparent, #000 70%);
	}
	.banner img {
		display: block;
		width: 100%;
		/* Natural aspect ratio, so the top of the scene (plain sky) is never cut off.
		   On narrow screens the min-height kicks in and the sides are cropped instead. */
		aspect-ratio: 16 / 3;
		min-height: 150px;
		object-fit: cover;
		object-position: bottom;
	}
</style>

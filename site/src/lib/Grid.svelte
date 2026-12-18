<script lang="ts">
	import { resolve } from '$app/paths';
	import { dayCount, languages, runTime, status } from './solutions';

	let { year }: { year: number } = $props();

	const days = $derived(Array.from({ length: dayCount(year) }, (_, i) => i + 1));
	const langs = $derived(languages(year));
	// Long years (25 days) are split into two blocks, 1–13 and 14–25.
	const blocks = $derived(days.length > 12 ? [days.slice(0, 13), days.slice(13)] : [days]);
	const columns = $derived(Math.max(...blocks.map((b) => b.length)));
</script>

<!-- Part 1 over part 2, split by a line; "-" for a part that isn't solved. -->
{#snippet times(t1: string | null, t2: string | null)}
	<span class="part">{t1 ?? '-'}</span>
	<span class="part">{t2 ?? '-'}</span>
{/snippet}

<div class="scroll">
	<div class="grid" style:--days={columns}>
		{#each blocks as block, i (i)}
			{#if i > 0}<span class="gap"></span>{/if}
			<span class="corner"></span>
			{#each block as day (day)}
				<span class="day">{day}</span>
			{/each}

			{#each langs as language (language)}
				<span class="lang">{language}</span>
				{#each block as day (day)}
					{@const s = status(year, language, day)}
					{@const t1 = runTime(year, language, day, 1)}
					{@const t2 = runTime(year, language, day, 2)}
					{@const label = `${language} day ${day}: part 1 ${t1 ?? 'not solved'}, part 2 ${t2 ?? 'not solved'}`}
					{#if s === 'none'}
						<span class="cell none" title={label}>{@render times(t1, t2)}</span>
					{:else}
						<a
							class="cell {s}"
							href={resolve('/[year]/[language]/[day]', { year: String(year), language, day: `day${day}` })}
							title={label}
							aria-label={label}>{@render times(t1, t2)}</a
						>
					{/if}
				{/each}
			{/each}
		{/each}
	</div>
</div>

<style>
	.scroll {
		overflow-x: auto;
		padding-bottom: 0.5rem;
	}
	.grid {
		display: grid;
		grid-template-columns: max-content repeat(var(--days), 3.75rem);
		gap: 0.4rem;
		align-items: center;
		width: max-content;
		margin: 0 auto;
	}
	.day {
		text-align: center;
		font-size: 0.8rem;
		color: var(--nord4);
		opacity: 0.7;
	}
	/* Row starters always go in the first column, so a shorter block
	   (12 days under 13) still starts each row on the left. */
	.corner,
	.lang {
		grid-column: 1;
	}
	.gap {
		grid-column: 1 / -1;
		height: 1rem;
	}
	.lang {
		padding-right: 0.75rem;
		text-transform: capitalize;
		color: var(--nord6);
	}
	.cell {
		display: flex;
		flex-direction: column;
		align-items: stretch;
		height: 2.9rem;
		padding: 0.15rem 0.3rem;
		border-radius: 0.35rem;
		box-sizing: border-box;
		font: 600 0.72rem/1 ui-monospace, 'SF Mono', Menlo, monospace;
		color: var(--nord0);
		text-decoration: none;
		white-space: nowrap;
	}
	.part {
		flex: 1;
		display: flex;
		align-items: center;
		justify-content: center;
	}
	.part:first-child {
		border-bottom: 1px solid rgb(46 52 64 / 0.35);
	}
	.gold {
		background: var(--nord12);
		box-shadow: 0 0 10px rgb(208 135 112 / 0.35);
	}
	.silver {
		background: var(--nord4);
	}
	.none {
		border: 1.5px solid var(--nord3);
		color: var(--nord3);
	}
	.none .part:first-child {
		border-bottom-color: var(--nord3);
	}
	/* Grow the box on hover with a ring in its own colour, so the text isn't scaled. */
	a.cell {
		transition: box-shadow 0.12s;
	}
	a.gold:hover {
		box-shadow:
			0 0 0 3px var(--nord12),
			0 0 10px 3px rgb(208 135 112 / 0.35);
	}
	a.silver:hover {
		box-shadow: 0 0 0 3px var(--nord4);
	}
	/* Keyboard focus only, so tabbing through cells still shows where you are. */
	a.cell:focus-visible {
		outline: 2px solid var(--nord8);
		outline-offset: 2px;
	}
</style>

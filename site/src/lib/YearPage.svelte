<script lang="ts">
	import ForestPage from './ForestPage.svelte';
	import Grid from './Grid.svelte';

	let { year }: { year: number } = $props();
</script>

<ForestPage title="Advent of Code" accent={String(year)} {year}>
	<Grid {year} />
</ForestPage>

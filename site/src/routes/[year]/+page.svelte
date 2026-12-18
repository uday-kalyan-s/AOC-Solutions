<script lang="ts">
	import YearPage from '#lib/YearPage.svelte';
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<YearPage year={data.year} />

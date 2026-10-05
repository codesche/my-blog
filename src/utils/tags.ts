import type { CollectionEntry } from 'astro:content';

export interface TagCount {
	tag: string;
	count: number;
}

export function getTagCounts(posts: CollectionEntry<'blog'>[]): TagCount[] {
	const counts = new Map<string, number>();
	for (const post of posts) {
		for (const tag of post.data.tags) {
			counts.set(tag, (counts.get(tag) ?? 0) + 1);
		}
	}
	return [...counts.entries()]
		.map(([tag, count]) => ({ tag, count }))
		.sort((a, b) => b.count - a.count || a.tag.localeCompare(b.tag));
}

export function slugifyTag(tag: string): string {
	return tag.toLowerCase().replace(/\s+/g, '-');
}

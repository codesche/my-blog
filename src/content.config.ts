import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const blog = defineCollection({
	// Load Markdown and MDX files in the `src/content/blog/` directory.
	loader: glob({ base: './src/content/blog', pattern: '**/*.{md,mdx}' }),
	// Type-check frontmatter using a schema
	schema: ({ image }) =>
		z.object({
			title: z.string(),
			description: z.string(),
			// Transform string to Date object
			pubDate: z.coerce.date(),
			updatedDate: z.coerce.date().optional(),
			heroImage: z.optional(image()),
			tags: z.array(z.string()).default([]),
		}),
});

const project = defineCollection({
	// Notion "Project" pages: <project>/index.md and nested sub-pages
	loader: glob({
		base: './src/content/project',
		pattern: '**/index.md',
		generateId: ({ entry }) => entry.replace(/\/?index\.md$/, ''),
	}),
	schema: z.object({
		title: z.string(),
		description: z.string(),
		pubDate: z.coerce.date().optional(),
		tags: z.array(z.string()).default([]),
	}),
});

const notes = defineCollection({
	// Sub-pages of Writing posts: <post slug>/<sub>/.../index.md -> /writing/<post slug>/<sub>/
	loader: glob({
		base: './src/content/notes',
		pattern: '**/index.md',
		generateId: ({ entry }) => entry.replace(/\/?index\.md$/, ''),
	}),
	schema: z.object({
		title: z.string(),
		description: z.string(),
		pubDate: z.coerce.date().optional(),
		tags: z.array(z.string()).default([]),
	}),
});

export const collections = { blog, project, notes };

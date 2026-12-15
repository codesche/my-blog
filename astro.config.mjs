// @ts-check

import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { defineConfig, fontProviders } from 'astro/config';
import remarkBreaks from 'remark-breaks';

const textOf = (node) =>
  node.type === 'text' ? node.value : (node.children ?? []).map(textOf).join('');

// A cell that holds only "^" means "same as the cell above" (Notion/Typora convention).
// Merge it into the cell above with rowspan instead of printing the caret.
function mergeCaretCells(table) {
  const rows = [];
  const collect = (node) => {
    for (const c of node.children ?? []) {
      if (c.type !== 'element') continue;
      if (c.tagName === 'tr') rows.push(c);
      else if (c.tagName === 'thead' || c.tagName === 'tbody') collect(c);
    }
  };
  collect(table);
  const above = []; // column index -> cell that currently owns that column
  for (const row of rows) {
    const cells = row.children.filter((c) => c.type === 'element' && (c.tagName === 'td' || c.tagName === 'th'));
    cells.forEach((cell, col) => {
      if (cell.tagName === 'td' && textOf(cell).trim() === '^' && above[col]) {
        const owner = above[col];
        owner.properties.rowSpan = (owner.properties.rowSpan ?? 1) + 1;
        owner.properties.className = ['merged'];
        cell.remove = true;
      } else {
        above[col] = cell;
      }
    });
    row.children = row.children.filter((c) => !c.remove);
  }
}

// Wrap every markdown <table> in <div class="table-wrap"> so wide tables scroll
// horizontally and the outer border stays intact.
function rehypeTableWrap() {
  const walk = (node) => {
    if (!node.children) return;
    node.children = node.children.map((child) => {
      walk(child);
      if (child.type === 'element' && child.tagName === 'table') {
        mergeCaretCells(child);
        return {
          type: 'element',
          tagName: 'div',
          properties: { className: ['table-wrap'] },
          children: [child],
        };
      }
      return child;
    });
  };
  return (tree) => walk(tree);
}

// https://astro.build/config
export default defineConfig({
  site: 'https://codesche.com',
  integrations: [mdx(), sitemap()],

  markdown: {
    // Notion에서 옮긴 글은 줄바꿈 하나가 실제 줄바꿈이므로 그대로 살린다.
    remarkPlugins: [remarkBreaks],
    rehypePlugins: [rehypeTableWrap],
    shikiConfig: { theme: 'vitesse-black' },
  },

  fonts: [
      {
          provider: fontProviders.local(),
          name: 'D2Coding',
          cssVariable: '--font-d2coding',
          fallbacks: ['ui-monospace', 'SFMono-Regular', 'monospace'],
          options: {
              variants: [
                  {
                      src: ['./src/assets/fonts/D2Coding-ligature-regular.woff2'],
                      weight: 400,
                      style: 'normal',
                      display: 'swap',
                  },
                  {
                      src: ['./src/assets/fonts/D2Coding-ligature-bold.woff2'],
                      weight: 700,
                      style: 'normal',
                      display: 'swap',
                  },
              ],
          },
      },
	],
});
// @ts-check

import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { defineConfig, fontProviders } from 'astro/config';
import remarkBreaks from 'remark-breaks';

// Wrap every markdown <table> in <div class="table-wrap"> so wide tables scroll
// horizontally and the outer border stays intact.
function rehypeTableWrap() {
  const walk = (node) => {
    if (!node.children) return;
    node.children = node.children.map((child) => {
      walk(child);
      if (child.type === 'element' && child.tagName === 'table') {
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
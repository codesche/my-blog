// @ts-check

import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { defineConfig, fontProviders } from 'astro/config';

// https://astro.build/config
export default defineConfig({
  site: 'https://codesche.com',
  integrations: [mdx(), sitemap()],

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
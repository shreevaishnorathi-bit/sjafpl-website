// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Update SITE_URL when the custom domain goes live.
const site = process.env.SITE_URL || process.env.URL || 'https://sjafpl.netlify.app';

export default defineConfig({
  site,
  trailingSlash: 'always',
  integrations: [
    sitemap({ filter: (page) => !page.includes('/enquiry/thank-you/') }),
  ],
  image: { responsiveStyles: false },
});

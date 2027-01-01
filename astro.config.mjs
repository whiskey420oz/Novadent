import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://{{PRODUCTION_DOMAIN}}',
  output: 'static',
  build: { format: 'directory' },
});

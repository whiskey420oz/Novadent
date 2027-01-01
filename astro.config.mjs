import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://novadentlabs.cv',
  output: 'static',
  build: { format: 'directory' },
});

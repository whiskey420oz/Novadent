# Cloudflare Workers Static Assets Deployment

The repository is configured for Cloudflare **Workers Builds** using static assets. Astro remains the build framework; no Next.js package or `@astrojs/cloudflare` adapter is required because the output is static.

## Dashboard values

| Field | Value |
|---|---|
| Repository | `whiskey420oz/Novadent` |
| Project name | `novadent` |
| Build command | `npm run build` |
| Deploy command | `npm run deploy:cf` |
| Preview command | `npm run preview:cf` |
| Production branch | `main` |
| Custom domain | `novadentlabs.cv` |

`npx wrangler deploy` is also valid as the deploy command. `npx wrangler preview` is not the local preview command for this project; use `npm run preview:cf`.

## Configuration

`wrangler.jsonc` points Cloudflare at `./dist`, serves the generated `404.html` for unknown routes, and enables Cloudflare observability. `npm run build` must run before `wrangler deploy`.

## Verification

```bash
npm run build
npx wrangler deploy --dry-run
```

The dry run completed locally and read the generated static assets without deploying.

## Required account setup

Before production deployment, select the authorized Cloudflare account and configure the production custom domain in Cloudflare. Do not add API tokens or account IDs to the repository. If GitHub-based Workers Builds requests credentials, configure them in Cloudflare/GitHub secrets, not source files.

## Custom domain activation

In the deployed Worker, open **Domains → Add Domain → Custom domain**, enter `novadentlabs.cv`, and complete Cloudflare's DNS validation. If the domain is registered outside Cloudflare, follow the displayed DNS record instructions at the registrar. Do not change existing records until the owner confirms the intended cutover.

## Environments

- `main` is the intended production branch.
- Pull requests/preview branches should use Cloudflare preview deployments.
- A separate staging branch/account/domain still requires owner selection before configuration.

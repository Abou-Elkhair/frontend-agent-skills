# Hosting and recovery

- Static portfolio: use a static host such as GitHub Pages, Cloudflare Pages or Netlify if the output is genuinely static. Verify subpath assets, refresh, locale paths and fallback behavior. A client-side inquiry link does not require an API.
- SSR application: verify runtime support, origin, caching, function limits and environment separation on the selected provider such as Vercel. Confirm preview URLs do not point at live billing or private production data.
- Stateful API or worker: compare managed compute, Docker, VPS, Railway, Render, Plesk and cloud services by background processing, region, connection limits, volumes, backup and support costs. Prefer the existing compatible setup. Include bandwidth, database, storage, domain renewal and overage assumptions.
- Before changing DNS, record current service records, TTL and rollback. Preserve mail and verification records. Verify TLS and redirects after propagation. Avoid moving nameservers as a side effect of web deployment.
- Rollback example: promote the previous verified artifact if error rates exceed the agreed trigger and rollback is authorized. Confirm schema compatibility, then smoke-test the recovered revision. Avoid destructive down migrations. For incompatible data changes use a rehearsed forward repair plan.

[GitHub environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments) · [Vercel environments](https://vercel.com/docs/deployments/environments) · [Docker build practices](https://docs.docker.com/build/building/best-practices/)

# Assessment map and remaining work
1. Frontend: discovery, search, player, playlist, account, upload UI; add detail routes, progress resume, UI tests, Tailwind/MUI and TanStack Query.
2. API: basic routes present; add full metadata CRUD, publication, pagination, refresh/revocation and consistent validation.
3. DB: initial schema; add normalized subscriptions, entitlements, devices, renditions, migration history and indexes.
4. Security: JWT, admin guard, signed playback and entitlement recheck; add all required roles, refresh/revocation, rate limiting and security review.
5. Python: ffprobe and thumbnail; add real transcoding or documented mock, worker and benchmark.
6. Recommendations: genre frequency ranking and cold start; add viewing analytics and benchmark.
7. Playback: row lock, device limit, expiry, progress; add progress ownership/session validation and resume.
8. Integrations: local volume and signed URL sandbox; add object storage, payment sandbox, email and verified webhooks.
9. Docker: five services configured; add worker, resource limits and staging configuration.
10. Git: initialize repository, meaningful commits, PR and protected branch evidence.
11. CI: basic Docker/API/Python workflow; add UI tests, security scans, staging deployment and actual run evidence.
12. Testing: initial API and Python tests; add upload, job concurrency, progress, token expiry and browser tests.
13. API docs: FastAPI auto docs at localhost:12102/docs; add complete Express OpenAPI and Postman.
14. Deployment: provision VM, DNS, HTTPS reverse proxy, private database, secrets, backups, monitoring, storage/CDN; capture evidence.
15. Incidents: reproduce expired subscription replay with API test; simulate transcoding failure, interruption, latency and storage outage, document root causes and regression tests.

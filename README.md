# StreamSphere — local assessment starter
Windows: start Docker Desktop, open this folder in PyCharm, run `Copy-Item .env.example .env`, then `docker compose up -d --build`. Run `docker compose ps`, open http://localhost:12100. Viewer: viewer@stream.local / StreamDemo123!; admin: admin@stream.local / StreamDemo123!. Local-only credentials. Test: `docker compose exec api npm run test:capstone` and `docker compose exec ai pytest -q`. Demo videos are generated test patterns, not actual movies. All catalog titles use the same sample. Subscription renewal is a local sandbox action, not a payment integration. Redis is provisioned but not used. Jobs run manually, not via a queue. Docker execution has not been verified by the author.

Architecture: Browser → Next.js → Express → PostgreSQL; Express → FastAPI → shared media volume (FFmpeg). Express owns business data. PostgreSQL row locks serialize playback session creation. Every media request checks current entitlement and session expiry. Existing downloaded/buffered bytes cannot be revoked. No DRM. Do not expose this demo publicly.

Assessment status: see docs/assessment.md. This is a partial implementation, not a completed submission.

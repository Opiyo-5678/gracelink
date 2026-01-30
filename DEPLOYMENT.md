Quick Production Deployment Checklist

1. Prepare environment
   - Copy `.env.example` to `.env` and fill in secret values.
   - Create and activate a Python virtual environment.

2. Install dependencies
   - pip install -r requirements.txt

3. Database
   - Create your production database and update environment variables.
   - Run `python manage.py migrate`.

4. Collect static files
   - `python manage.py collectstatic --noinput`

5. Run as a service
   - Use `gunicorn` behind `nginx` or another reverse proxy.
   - Example systemd file: `deploy/gunicorn.service` and example nginx config: `deploy/nginx.conf`.

6. Security
   - Ensure `DJANGO_DEBUG=False` and `DJANGO_SECRET_KEY` is set in `.env`.
   - Enable HTTPS (use Certbot/Let's Encrypt) and set `DJANGO_SECURE_SSL_REDIRECT=True`.

7. Monitoring & backups
   - Configure logs, monitoring, and database backups.

Notes:
- If you prefer to deploy on a PaaS (Heroku, Render, Azure), use `Procfile` and follow the platform-specific docs.
- For storing media in production, consider an object store (AWS S3, Azure Blob Storage) rather than the local filesystem.

# Database Setup

How to connect to the Dockerized Postgres in `docker-compose` and create the app database.

## Using the provided container

Your compose service exposes:
- host: `localhost`
- port: `5432`
- default DB/user/password: `jsearch` / `jsearch_user` / `dev_password_123`

Connect with either trust auth (no password) or with the password:

```bash
# trust-auth (often works with this image)
psql -h localhost -U jsearch_user -d jsearch

# or with password
PGPASSWORD=dev_password_123 psql -h localhost -U jsearch_user -d jsearch
```

## Create the app role and database

Inside the `psql` prompt:

```sql
-- Create app role with password
CREATE ROLE tennis_user WITH LOGIN PASSWORD 'tennis_user_123';

-- Create database owned by that role
CREATE DATABASE tennis OWNER tennis_user;
```

If you prefer to reuse `jsearch_user`, you can skip creating `tennis_user` and instead do:

```sql
CREATE DATABASE tennis OWNER jsearch_user;
```

## Apply schema

```bash
psql -h localhost -U tennis_user -d tennis -f db/schema.sql
# or, if you reused jsearch_user
# psql -h localhost -U jsearch_user -d tennis -f db/schema.sql
```

## Set connection URL

```bash
# if using tennis_user
export DATABASE_URL="postgresql://tennis_user:<password>@localhost:5432/tennis"

# if using jsearch_user
# export DATABASE_URL="postgresql://jsearch_user:dev_password_123@localhost:5432/tennis"
```

## Verify connection (optional)

```bash
psql "$DATABASE_URL" -c "select now();"
```

Once this is in place you can run loaders and CLIs, e.g. `python cli/update_data.py`.

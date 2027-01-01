# How a user becomes an admin

There are two roles: `customer` and `admin`. Signing up on the website always
creates a `customer`.

## Way 1: the first admin, from environment variables

Set all three, then start or restart the API:

    ADMIN_USERNAME=
    ADMIN_EMAIL=
    ADMIN_PASSWORD=

The API runs `seed_admin.py` on every start:

| What is in the database | What happens |
|---|---|
| No user with `ADMIN_USERNAME` | An admin is created with that email and password |
| A customer with `ADMIN_USERNAME` | They are promoted to admin. Their password stays as it was |
| An admin with `ADMIN_USERNAME` | Nothing changes |

- If any of the three is missing, no admin is created.
- Changing `ADMIN_PASSWORD` later does **not** change an existing password.
- Changing `ADMIN_USERNAME` does not remove the old admin.
- Because an existing customer gets promoted, make sure nobody else has already
  signed up with the username before you set it on a live site.

## Way 2: an admin promotes someone

1. The person signs up on the website (`/signup`).
2. An admin signs in at `/admin`.
3. The admin opens the **Team** tab and enters the person's username.
4. The person signs in at `/admin`.

The API call behind this is `POST /admin/users/{username}/promote`. Only an
admin can use it.

## Signing in

- Admins sign in at `/admin`. The normal `/login` page sends everyone, admins
  included, to the Services page.
- A customer who signs in at `/admin` is logged out again and refused.
- A session lasts 15 minutes, then you sign in again.
- After 5 sign-in attempts in a minute you have to wait (when Redis is set up).

## Removing an admin

The app has no button or endpoint for this. Change it in the database:

    UPDATE users SET role = 'customer' WHERE username = 'their_username';

If that username is still `ADMIN_USERNAME`, change the variable too, or the next
restart promotes them again.

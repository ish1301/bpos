# BPOS JMeter Test

This JMeter plan tests staff login at `https://b2.binarypos.com/`. It logs in
once per data row in `users.csv`, one row at a time, with a new session each
time. Run it only if you are authorized to test this host.

Each login sends three requests:

1. `GET /` to start a session.
2. `POST /login.php` with `id` and `password`. It fails if the response contains
   a negative `status`, as a rejected login does.
3. `GET /`. It fails if the `Staff Login` form is still shown.

## Requirements

- Apache JMeter 5.6.3
- A Java runtime supported by that JMeter version

## Prepare user data

From the repository root, copy the example CSV and add at least one user row:

```sh
cp users.example.csv users.csv
```

Keep the header as `username,password`, then add credentials below it. `users.csv`
is ignored by Git and should not be committed. `username` is sent as the login
form's `id` field. Values cannot contain commas.

## Run

Run from the repository root so JMeter can find `users.csv`. The plan is fixed
at one user and stops after the last CSV row; `-Jusers` and `-Jrampup` do not
affect it:

```sh
jmeter -n -t test.jmx -l results.jtl -j jmeter.log -f -e -o report
```

This runs once per CSV row, writes results to `results.jtl`, the JMeter log to `jmeter.log`,
and the dashboard to `report/`; these outputs are ignored by Git. To open the
plan in the JMeter GUI, run `jmeter -t test.jmx` from the repository root.

# BPOS JMeter Test

This JMeter plan sends one POST request to `https://b2.binarypos.com/` with a
randomly generated 1,536-byte ASCII request body. It runs one user for one
iteration. Run it only if you are authorized to test this host.

## Requirements

- Apache JMeter 5.6.3
- A Java runtime supported by that JMeter version

## Prepare user data

From the repository root, copy the example CSV and add at least one user row:

```sh
cp users.example.csv users.csv
```

Keep the header as `username,password`, then add credentials below it. `users.csv`
is ignored by Git and should not be committed. The plan loads these columns as
`${username}` and `${password}`, but the current POST requests do not use them;
their bodies are generated randomly.

## Run

Run from the repository root so JMeter can find `users.csv`. The plan is fixed
at one user and one iteration; `-Jusers` and `-Jrampup` do not affect it:

```sh
jmeter -n -t test.jmx -l results.jtl -j jmeter.log -f -e -o report
```

This runs once, writes results to `results.jtl`, the JMeter log to `jmeter.log`,
and the dashboard to `report/`; these outputs are ignored by Git. To open the
plan in the JMeter GUI, run `jmeter -t test.jmx` from the repository root.

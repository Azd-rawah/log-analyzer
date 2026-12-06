# log-analyzer

A small Python script that reads a login log and flags IP addresses with repeated failed logins.

## Usage 

    python make_log.py
    python analyzer.py

`make_log.py` creates a fake `auth.log` to test on. `analyzer.py` prints any IP with 5 or more failed logins.

## Example 

    Suspicious: 203.0.113.5 (8 failures)

## What I learned 

How to read a file line by line, count items with Python's Counter, and spot brute-force login attempts.

## Limits

Assumes the IP is the last word on each log line, and the threshold of 5 is fixed.
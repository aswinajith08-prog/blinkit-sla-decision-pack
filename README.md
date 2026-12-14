# blinkit-sla-decision-pack

# Blinkit Delivery SLA Diagnostic — Decision Pack

End-to-end diagnostic evaluating where Blinkit's 10-minute delivery SLA breaks across Mumbai and Bengaluru, quantifying driver effects via ordinary least squares regression, sizing three operational fixes, and specifying a governed insight assistant.

## Run Order

Run all scripts from the repository root (`<repo>/`) in this exact sequence:

1. `python3 generate_data.py`
2. `python3 code/part_a.py`
3. `python3 code/part_b.py`
4. `python3 code/part_c.py`

## Data Fingerprint

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229

# Travel insurance eligibility

[![tests](https://github.com/afnanamirruddin/python-travel-insurance-eligibility/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-travel-insurance-eligibility/actions/workflows/tests.yml)
[![Open travel_insurance_eligibility.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-travel-insurance-eligibility/blob/main/travel_insurance_eligibility.ipynb)

A console program for a travel insurer's front desk. For each traveller it reads a name and an age, picks the insurance package, and for travellers aged 36 to 60 asks about the destination to show the free benefit. It handles any number of travellers and stops when the name is `quit`.

## Rules

| Age | Package | Message |
|---|---|---|
| below 0 | | Invalid age! |
| 0 to 17 | none | Not eligible to apply independently. A parent or guardian must apply. |
| 18 to 35 | Standard | Eligible for Standard Insurance. |
| 36 to 60 | Premium | Eligible for Premium Insurance, then asks D/I |
| above 60 | Senior | Eligible for Senior Insurance. Additional medical assessment is required. |

| Destination | Benefit |
|---|---|
| D (domestic) | Free baggage protection |
| I (international) | Free medical emergency coverage |
| anything else | *WRONG INPUT... Please answer again.* and the question repeats |

## Sample run

```text
=============================================
       TRAVEL INSURANCE ELIGIBILITY SYSTEM
=============================================

Please enter traveller's name: Aiman
Please enter traveller's age : 28

Name              : Aiman
Age               : 28
Insurance Package : Standard Insurance

Traveller is eligible for Standard Insurance.

Please enter next traveller's name
or Quit to end program: Mei Ling
Please enter traveller's age : 45

Name              : Mei Ling
Age               : 45
Insurance Package : Premium Insurance

Traveller is eligible for Premium Insurance.

Is the traveller going Domestic or
International [D/I]: x

WRONG INPUT... Please answer again.
Is the traveller going Domestic or
International [D/I]: i

Traveller is entitled to free medical
emergency coverage.

Please enter next traveller's name
or Quit to end program: Rajan
Please enter traveller's age : 67

Name              : Rajan
Age               : 67
Insurance Package : Senior Insurance

Traveller is eligible for Senior Insurance.
Additional medical assessment is required.

Please enter next traveller's name
or Quit to end program: quit

Thank you for using TravelSecure Inc.
=============================================
```

## Design

| Input | Process | Output |
|---|---|---|
| name, age, destination (D/I) for Premium travellers | sentinel `while` loop on the name; `if/elif` on age bands; validation loop on D/I; nested `if` for the benefit | name, age, package, benefit, closing message |

```mermaid
flowchart TD
    A[Read name] --> B{name is quit?}
    B -- yes --> Z[Thank you message]
    B -- no --> C[Read age]
    C --> D{age band}
    D -- below 0 --> E[Invalid age]
    D -- below 18 --> F[Guardian must apply]
    D -- 18 to 35 --> G[Standard]
    D -- 36 to 60 --> H[Premium]
    D -- above 60 --> I[Senior + medical assessment]
    H --> J[Read D/I until valid]
    J --> K{D?}
    K -- yes --> L[Baggage protection]
    K -- no --> M[Medical emergency cover]
    E & F & G & I & L & M --> N[Read next name]
    N --> B
```

## Test cases

| ID | Input | Expected |
|---|---|---|
| TI-01 | age 17 | guardian must apply, no package |
| TI-02 | ages 18 and 35 | Standard (both edges) |
| TI-03 | age 36, D | Premium, baggage protection |
| TI-04 | age 60, I | Premium, medical emergency cover |
| TI-05 | age 61 | Senior, medical assessment |
| TI-06 | age -1 | Invalid age! |
| TI-07 | age 45, then `x`, then `d` | one *WRONG INPUT* message, then baggage protection |
| TI-08 | name `QUIT` straight away | only the closing message |

## Limitations

- A non-numeric age raises `ValueError` and ends the run.
- The name is not checked; an empty name is accepted.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook travel_insurance_eligibility.ipynb
```

Open `travel_insurance_eligibility.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.

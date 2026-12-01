# User Configuration Manager

## Project Information

| Attribute | Details |
|---|---|
| Provider | freeCodeCamp |
| Course | Python |
| Project Number | 01 |
| Status | Completed |

## Overview

Build a User Configuration Manager that allows users to manage
their settings, such as theme, language, and notifications.

Implement functions to add, update, delete, and view user settings.

## Objective

Fulfil all the user stories below and pass all the automated
tests to complete the lab.

## Project Requirements

### 1. Add Setting

Define a function named `add_setting` with two parameters:

- A dictionary of settings.
- A tuple containing a key-value pair.

Functional requirements:

- Convert the key and value to lowercase.
- If the key exists, return:

  ```text
  Setting '[key]' already exists! Cannot add a new setting with this name.
  ```

- Otherwise, add the key-value pair to the dictionary and return:

  ```text
  Setting '[key]' added with value '[value]' successfully!
  ```

- Keys and values in returned messages must be lowercase.

### 2. Update Setting

Define a function named `update_setting` with two parameters:

- A dictionary of settings.
- A tuple containing a key-value pair.

Functional requirements:

- Convert the key and value to lowercase.
- If the key exists, update its value and return:

  ```text
  Setting '[key]' updated to '[value]' successfully!
  ```

- Otherwise, return:

  ```text
  Setting '[key]' does not exist! Cannot update a non-existing setting.
  ```

- Keys and values in returned messages must be lowercase.

### 3. Delete Setting

Define a function named `delete_setting` with two parameters:

- A dictionary of settings.
- A setting key.

Functional requirements:

- Convert the key to lowercase.
- If the key exists, remove the key-value pair and return:

  ```text
  Setting '[key]' deleted successfully!
  ```

- Otherwise, return:

  ```text
  Setting not found!
  ```

- The key in returned messages must be lowercase.

### 4. View Settings

Define a function named `view_settings` with one parameter:

- A dictionary of settings.

Functional requirements:

- If the dictionary is empty, return:

  ```text
  No settings available.
  ```

- Otherwise, return a string beginning with:

  ```text
  Current User Settings:
  ```

- Display each key-value pair on a separate line.
- Capitalise the first letter of each setting name.
- End the string with a newline character after the final setting.

#### Expected Output

```text
Current User Settings:
Theme: dark
Notifications: enabled
Volume: high
```

The returned string must include a trailing newline character.

### 5. Test Dictionary

Create a dictionary named `test_settings` and populate it
with sample user configuration preferences.


### Detailed Test Results

| No. | Test Criteria | Result |
|---|---|---|
| 01 | Create and populate a dictionary named `test_settings`. | Passed |
| 02 | Define the `add_setting` function. | Passed |
| 03 | `add_setting` accepts two parameters. | Passed |
| 04 | `add_setting` converts the key to lowercase. | Passed |
| 05 | `add_setting` converts the value to lowercase. | Passed |
| 06 | `add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark'))` returns `Setting 'theme' already exists! Cannot add a new setting with this name.` | Passed |
| 07 | `add_setting({'theme': 'light'}, ('volume', 'high'))` adds the pair and returns `Setting 'volume' added with value 'high' successfully!` | Passed |
| 08 | `add_setting` correctly adds the key-value pair to the dictionary. | Passed |
| 09 | Define the `update_setting` function. | Passed |
| 10 | `update_setting` accepts two parameters. | Passed |
| 11 | `update_setting` converts the key to lowercase. | Passed |
| 12 | `update_setting` converts the value to lowercase. | Passed |
| 13 | `update_setting({'theme': 'light', 'language': 'English'}, ('theme', 'dark'))` updates the key and returns `Setting 'theme' updated to 'dark' successfully!` | Passed |
| 14 | `update_setting({'theme': 'light'}, ('volume', 'high'))` returns `Setting 'volume' does not exist! Cannot update a non-existing setting.` | Passed |
| 15 | `update_setting` correctly updates the key-value pair in the dictionary. | Passed |
| 16 | Define the `delete_setting` function. | Passed |
| 17 | `delete_setting` accepts two parameters. | Passed |
| 18 | `delete_setting` converts the key to lowercase. | Passed |
| 19 | `delete_setting({'theme': 'light', 'language': 'English'}, 'theme')` removes the key and returns `Setting 'theme' deleted successfully!` | Passed |
| 20 | `delete_setting` returns `Setting not found!` when the key does not exist. | Passed |
| 21 | `delete_setting` correctly removes the key-value pair from the dictionary. | Passed |
| 22 | Define the `view_settings` function. | Passed |
| 23 | `view_settings` accepts one parameter. | Passed |
| 24 | `view_settings` returns `No settings available.` for an empty dictionary. | Passed |
| 25 | `view_settings` returns formatted settings for a non-empty dictionary. | Passed |
| 26 | `view_settings` capitalises the first letter of each setting name. | Passed |
| 27 | `view_settings` displays the correct results and ends with a newline character. | Passed |

## Source

- [freeCodeCamp – Build a User Configuration Manager](https://www.freecodecamp.org/learn/python-v9/lab-user-configuration-manager/build-a-user-configuration-manager)

The project requirements and test criteria originate from
freeCodeCamp. This document summarises the assignment and
records the reported test results.

The repository's MIT License applies to original solution
code, not third-party course materials.

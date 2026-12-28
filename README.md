# Impledge QA Assignment - Kushagra Kumar

This folder has my answers for the 3 QA tasks: Selenium, Postman, and SQL.

## 1. Selenium (`test_exercise1.py`)
This is one simple Python script. It logs in, adds a new package, and logs out. Then it logs in again, removes the date filter if needed, deletes the same package, and logs out.

## 2. Postman (`Impledge_QA_KushagraKumar.postman_collection.json`)
This file has both API requests (`Address - Verify` and `Get Shipment Details`) and their tests together.
- While testing, `Address - Verify` returned `201 Created`.
- `Get Shipment Details` gave `404 Not Found` for the given shipment ID (likely because that shipment is not available anymore or is in a different EasyPost account/key).
- For safety, I did not keep a real API key in this public file. The disabled header says `YOUR_API_KEY`, and authorization uses the Postman variable `easypost_test_api_token_0b69` (its value is not saved in this file). Add your own EasyPost test key in Postman before running.

## 3. SQL (`Impledge_QA_KushagraKumar.sql`)
This file has the 2 `UPDATE` queries and 3 `SELECT` queries. I used simple `IN` and `NOT IN` queries instead of fixed IDs, so they still work even if the data changes.

## How to run
- **Selenium:** Install Python and Chrome. Run `pip install selenium`, then run `python test_exercise1.py` in this folder.
- **Postman:** Open Postman, import `Impledge_QA_KushagraKumar.postman_collection.json`, put your EasyPost test API key in `easypost_test_api_token_0b69`, and run the requests.
- **SQL:** Open https://www.sql-practice.com/ and run the 2 `UPDATE` queries with each `SELECT` query one by one.
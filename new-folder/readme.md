You imported the provided SQL file (bincom_test.sql) into MySQL.
Your MySQL tables include:
polling_unit, announced_pu_results, ward, lga, state.
Each polling unit has a uniqueid, and each result row in announced_pu_results uses polling_unit_uniqueid.


Create a page to display the summed total result of all polling units under any particular LGA.
LGA must be selected from a dropdown.
MUST NOT use the announced_lga_results table.
Instead, sum scores from all polling units in that LGA by joining:
lga
ward
polling_unit
announced_pu_results


Page to add a new polling unit
✅ Automatically load States → LGAs → Wards via AJAX
✅ Form to input ALL party scores
✅ Insert into polling_unit and announced_pu_results

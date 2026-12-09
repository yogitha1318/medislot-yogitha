# Bug Report: MediSlot Debugging Drill

**Name:** Yogitha Pashikanti
**Date:** 09-12-2026
**Total time taken:** 3hrs

| # | File : Line | Failing test / symptom | Root cause (in my own words) | What I changed | How I found it (where was my breakpoint? what did I watch?) | Time taken |
|---|---|---|---|---|---|---|
| 1 | clinic.py - line 25| test_clinic_py : Line 14,  test_generate_slots_end_on_time()- Extra 10:00 slot was generated  |  The loop condition allowed the closing time itself to be included as an appointment start time. | Changed the loop condition to exclude the closing time. | breakpoint at the beginning of the function  | 10 min |
| 2 | clinic.py - line 33  | test_clinic_py : Line 14,| The Condition included the end time  | Changed the condition to exclude the endtime  | breakpoint at the beginning of the function  | 5 min |
| 3 | clinic.py- line 39 | test_age_after_birthday()-age is not 26 ,  test_clinic_py : Line 26 | used operator '>' instead of '<'    | Replaced the operator with correct one '<' | breakpoint at the beginning of the function | 5 min |
| 4 | clinic.py - line 39  | test_clinic_py : Line 30, test_age_before_birthday()- age is wrong  |  used operator '>' instead of '<' | Replaced the operator with correct one '<' | breakpoint at the beginning of the function | 15 min |
| 5 | clinic.py - line 46 | test_clinic_py : Line 35 | Both Conditions should be satified , len=10 and number should be digit  | Replaced 'or' with 'and' | breakpoint at the beginning of the function  | 20 min |
| 6 | clinic.py - line 52 |  test_clinic_py : Line 40 | weekday() considers numbers from 0 to 6 , but used SUNDAY | Replaced SUNDAY with 6 | breakpoint at the beginning of the function | 15 min |
| 7 | clinic.py - line 69 | test_clinic_py : Line 52  | replacing the list every time when we find doctor with the same specialization. | Appending doctors to the existing list instead of replacing | breakpoint at the beginning of the function | 15 min  |
| 8 | clinic.py line 86 | test_clinic_py : line 67 | patient was not validated to perform cancellation of appointment  | compare the patient name stored for a particular appointment with the patient requesting cancellation. | breakpoint at the beginning of the function | 20 min  |
| 9 | clinic.py line 94 | test_clinic_py : line 76 | cancelling the old appointment before checking whether the new slot is available | inserted if condition to check whether the new slot is already booked | breakpoint at the beginning of the function  | 20 min |
| 10 | clinic.py line 104 | test_clinic_py : line 83  | not checking the day when identifying booked slots | checked the relevant fields required for operation. | breakpoint at the beginning of the function | 20 min |

## What I learned today

Learned how to identify errors by running pytest test cases.
Understood how to read test failures and find the problem in my code.
Practiced fixing logical errors using breakpoints and checking variable values.
Learned to compare expected and actual outputs to debug code. 


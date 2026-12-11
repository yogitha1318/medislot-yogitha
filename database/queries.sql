-- 1. Appointments per doctor per day 
SELECT
    u.name,
    ts.slot_date,
    COUNT(a.id) AS total_appointments
FROM appointments a
JOIN time_slots ts ON a.slot_id = ts.id
JOIN doctors d ON ts.doctor_id = d.id
JOIN users u ON d.user_id = u.id
GROUP BY u.name, ts.slot_date;

-- 2.  Free slots for a doctor on a date (LEFT JOIN)
SELECT
    ts.id,
    ts.start_time,
    ts.end_time
FROM time_slots ts
LEFT JOIN appointments a ON ts.id = a.slot_id
WHERE ts.doctor_id = 1
AND ts.slot_date = '2026-12-12'
AND a.id IS NULL;

-- 3.  Busiest specialization
SELECT
    d.specialization,
    COUNT(a.id) AS total_appointments
FROM doctors d
JOIN time_slots ts ON d.id = ts.doctor_id
JOIN appointments a ON ts.id = a.slot_id
GROUP BY d.specialization
ORDER BY total_appointments DESC
LIMIT 1;

-- 4.  Patients with more than 2 cancellations
SELECT
    u.name AS patient_name,
    COUNT(a.id) AS cancellation_count
FROM users u
JOIN appointments a ON u.id = a.patient_id
WHERE u.role = 'patient'
  AND LOWER(a.status) = 'cancelled'
GROUP BY u.id, u.name
HAVING COUNT(a.id) > 2;

-- 5. Doctor revenue for a month
SELECT
    u.name AS doctor_name,
    SUM(d.consultation_fee) AS total_revenue
FROM appointments a
JOIN time_slots ts ON a.slot_id = ts.id
JOIN doctors d ON ts.doctor_id = d.id
JOIN users u ON d.user_id = u.id
WHERE LOWER(a.status) = 'completed'
  AND ts.slot_date >= '2026-12-01'
  AND ts.slot_date < '2027-01-01'
GROUP BY u.name;

-- 6. Display all patients
SELECT *
FROM users
WHERE role = 'patient';

-- 7. Display all doctors with their specialization
SELECT u.name AS doctor_name,
       d.specialization
FROM users u
JOIN doctors d ON u.id = d.user_id;

--8. Display all booked appointments.
SELECT *
FROM appointments
WHERE LOWER(status) = 'booked';


--9. Count appointments by status
SELECT status,
       COUNT(*) AS total_appointments
FROM appointments
GROUP BY status;

-- 10. Display doctors who have Dental specialization.
SELECT *
FROM doctors
WHERE specialization = 'Dental';




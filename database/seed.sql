-- Medislot Database Seed Data
-- PostgreSQL

-- 1. Insert users (Auto-generates IDs 1 to 7)
INSERT INTO users
(name, email, password_hash, role, failed_attempts, locked_until)
VALUES
('Ravi', 'ravi@gmail.com', 'hash1', 'patient', 0, NULL),      -- id: 1
('Anu', 'anu@gmail.com', 'hash2', 'patient', 0, NULL),        -- id: 2
('Kiran', 'kiran@gmail.com', 'hash3', 'patient', 0, NULL),    -- id: 3
('Priya', 'priya@gmail.com', 'hash4', 'doctor', 0, NULL),     -- id: 4
('Kumar', 'kumar@gmail.com', 'hash5', 'doctor', 0, NULL),     -- id: 5
('Sneha', 'sneha@gmail.com', 'hash6', 'doctor', 0, NULL),     -- id: 6
('Admin', 'admin@gmail.com', 'hash7', 'admin', 0, NULL);      -- id: 7

-- 2. Insert doctors (Auto-generates IDs 1 to 3)
INSERT INTO doctors
(user_id, specialization, consultation_fee)
VALUES
(4, 'General', 500.00),  -- id: 1 (Priya)
(5, 'Dental', 800.00),   -- id: 2 (Kumar)
(6, 'Skin', 700.00);     -- id: 3 (Sneha)

-- 3. Insert time slots (Auto-generates IDs 1 to 6)
INSERT INTO time_slots
(doctor_id, slot_date, start_time, end_time)
VALUES
(1, '2026-12-12', '09:00:00', '09:30:00'), -- id: 1
(1, '2026-12-12', '09:30:00', '10:00:00'), -- id: 2
(2, '2026-12-12', '10:00:00', '10:30:00'), -- id: 3
(2, '2026-12-12', '10:30:00', '11:00:00'), -- id: 4
(3, '2026-12-12', '11:00:00', '11:30:00'), -- id: 5
(3, '2026-12-12', '11:30:00', '12:00:00'); -- id: 6

-- 4. Insert appointments (Auto-generates IDs 1 to 4)
INSERT INTO appointments
(slot_id, patient_id, status, reason, created_at)
VALUES
(1, 1, 'Booked', 'General checkup', CURRENT_TIMESTAMP),
(3, 2, 'Booked', 'Dental pain', CURRENT_TIMESTAMP),
(4, 3, 'Cancelled', 'Changed plans', CURRENT_TIMESTAMP),
(5, 1, 'Completed', 'Skin consultation', CURRENT_TIMESTAMP);

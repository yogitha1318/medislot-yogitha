-- Medislot Database Scheme
-- PostgreSQL

--1. USERS TABLE
CREATE TABLE users(
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) NOT NULL
        CHECK (role IN ('patient','doctor','admin')),
    failed_attempts INTEGER NOT NULL DEFAULT 0
        CHECK (failed_attempts >= 0),
    locked_until TIMESTAMPTZ    
);

-- 2. DOCTORS TABLE
CREATE TABLE doctors(
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    specialization VARCHAR(100) NOT NULL,
    consultation_fee NUMERIC(10,2) NOT NULL
        CHECK (consultation_fee > 0),
    
    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE RESTRICT
);

-- 3. TIME SLOTS TABLE
CREATE TABLE time_slots (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    doctor_id BIGINT NOT NULL,
    slot_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,

    FOREIGN KEY (doctor_id)
        REFERENCES doctors(id)
        ON DELETE RESTRICT,

    UNIQUE (doctor_id, slot_date, start_time),

    CHECK (end_time > start_time)
);

-- 4. APPOINTMENTS TABLE
CREATE TABLE appointments (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    slot_id BIGINT NOT NULL UNIQUE,
    patient_id BIGINT NOT NULL,
    status VARCHAR(20) NOT NULL ,
    
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    reason TEXT,
    FOREIGN KEY (slot_id)
        REFERENCES time_slots(id)
        ON DELETE RESTRICT,

    FOREIGN KEY (patient_id)
        REFERENCES users(id)
        ON DELETE RESTRICT
);

-- 5. INDEX
CREATE INDEX idx_time_slots_doctor_date
ON time_slots (doctor_id, slot_date);
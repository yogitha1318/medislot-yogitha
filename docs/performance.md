# MediSlot Performance Report

## 1. Objective
The objective is to improve database performance and prevent
duplicate appointment bookings.

## 2. Optimizations Implemented
- Added a composite index on doctor_id and slot_date.
- Added a partial unique index to prevent double booking.
- Used db.add_all() to add generated slots together.
- Used one commit for the slot creation transaction.

## 3. Performance Comparison

| Operation | Before Optimization | After Optimization |
|---|---|---|
| Doctor slot lookup | 83 msec | 0.088 msec |
| Slot creation | 295.891 ms | 52.838 ms |

## 4. Conclusion
Database indexes help improve query performance.
The booking constraint prevents duplicate active bookings.
Bulk-style slot insertion reduces transaction overhead.
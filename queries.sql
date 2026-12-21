-- 1. Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- 2. How many devices are there for each status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status;

-- 3. Which devices are Laptops or Desktops that are currently Active?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active' AND device_type IN ('Laptop', 'Desktop');
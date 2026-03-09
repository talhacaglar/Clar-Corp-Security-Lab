-- Clar-Corp Technologies — Database Backup
-- Created: 2024-01-15
-- WARNING: Contains sensitive data!

CREATE TABLE users (
    id INT PRIMARY KEY,
    email VARCHAR(255),
    password_hash VARCHAR(255),
    role VARCHAR(50)
);

INSERT INTO users VALUES
(1, 'admin@clar-corp-test.com', '5f4dcc3b5aa765d61d8327deb882cf99', 'admin'),
(2, 'john.doe@clar-corp-test.com', 'e99a18c428cb38d5f260853678922e03', 'developer'),
(3, 'sarah.smith@clar-corp-test.com', 'd8578edf8458ce06fbc5bb76a58c5ca4', 'manager'),
(4, 'mike.johnson@clar-corp-test.com', 'a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6', 'analyst');

-- Password hints (⚠️ BAD PRACTICE!)
-- admin: ClarAdmin2024!@#
-- john.doe: JohnDoe123!
-- sarah.smith: Sarah2024Secure!
-- mike.johnson: MikeJ#2024Pass

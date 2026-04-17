CREATE TABLE login_users (
    id SERIAL PRIMARY KEY,
    username TEXT,
    password TEXT
);

CREATE TABLE intern_applications (
    id SERIAL PRIMARY KEY,
    name TEXT,
    email TEXT,
    gender TEXT,
    role TEXT,
    experience INTEGER,
    resume TEXT,
    reason TEXT
);
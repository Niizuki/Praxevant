CREATE TABLE rooms (
    id INTEGER PRIMARY KEY,
    name VARCHAR(80) UNIQUE NOT NULL,
    capacity INTEGER NOT NULL,
    hourly_rate_cents INTEGER NOT NULL
);

CREATE TABLE bookings (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    member_email VARCHAR(200) NOT NULL,
    starts_at DATETIME NOT NULL,
    ends_at DATETIME NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'confirmed'
);

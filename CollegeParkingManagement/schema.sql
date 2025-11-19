CREATE DATABASE IF NOT EXISTS college_parking;
USE college_parking;

CREATE TABLE IF NOT EXISTS Person (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  role ENUM('student','faculty') NOT NULL,
  email VARCHAR(150)
);

CREATE TABLE IF NOT EXISTS Vehicle (
  id INT AUTO_INCREMENT PRIMARY KEY,
  reg_no VARCHAR(32) NOT NULL UNIQUE,
  owner_id INT NOT NULL,
  type ENUM('car','bike','other') NOT NULL,
  FOREIGN KEY (owner_id) REFERENCES Person(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS ParkingSlot (
  id INT AUTO_INCREMENT PRIMARY KEY,
  zone VARCHAR(20) NOT NULL,
  slot_label VARCHAR(20) NOT NULL,
  status ENUM('available','reserved','occupied') NOT NULL DEFAULT 'available',
  UNIQUE(zone, slot_label)
);

CREATE TABLE IF NOT EXISTS Allocation (
  id INT AUTO_INCREMENT PRIMARY KEY,
  slot_id INT NOT NULL,
  vehicle_id INT NOT NULL,
  start_time DATETIME NOT NULL DEFAULT NOW(),
  end_time DATETIME DEFAULT NULL,
  FOREIGN KEY (slot_id) REFERENCES ParkingSlot(id) ON DELETE CASCADE,
  FOREIGN KEY (vehicle_id) REFERENCES Vehicle(id) ON DELETE CASCADE
);

INSERT INTO ParkingSlot (zone, slot_label, status) VALUES
('A','A1','available'),('A','A2','available'),('B','B1','available');

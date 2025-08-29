-- SQL Script: Data Karyawan Perusahaan
-- By: Christopher Daniel Suryanaga
-- Capstone Project Modul 1 (Database + Dummy Data)

-- ========================
-- 0. BUAT DATABASE
-- ========================
DROP DATABASE IF EXISTS supercorp_database;
CREATE DATABASE IF NOT EXISTS supercorp_database;
USE supercorp_database;

-- ========================
-- 1. DROP TABLES KALAU ADA
-- ========================
DROP TABLE IF EXISTS karyawan;
DROP TABLE IF EXISTS departemen;

-- ========================
-- 2. BUAT TABLES (2 TABLES)
-- ========================
CREATE TABLE departemen (
    departemen_id INT PRIMARY KEY AUTO_INCREMENT,
    nama_departemen VARCHAR(100) NOT NULL
);

CREATE TABLE karyawan (
    karyawan_id INT PRIMARY KEY AUTO_INCREMENT,
    nama VARCHAR(100) NOT NULL,
    usia INT NOT NULL,
    gender ENUM('Laki-laki','Perempuan') NOT NULL,
    departemen_id INT NOT NULL,
    jabatan ENUM('Staff','Senior Staff','Supervisor','Manager') NOT NULL,
    gaji INT NOT NULL,
    pengalaman_bekerja INT NOT NULL,
    skor_performance INT NOT NULL,
    tanggal_hire DATE NOT NULL,
    FOREIGN KEY (departemen_id) REFERENCES departemen(departemen_id)
);

-- ========================
-- 3. INSERT DATA KE TABLE DEPARTEMEN
-- ========================
INSERT INTO departemen (nama_departemen) VALUES
('Accounting'),
('Operasional'),
('HR'),
('IT'),
('Marketing'),
('Legal'),
('Customer Service');

-- ========================
-- 4. INSERT DATA KE TABEL KARYAWAN (102 ROWS DATA DUMMY)
-- ========================
INSERT INTO karyawan (nama, usia, gender, departemen_id, jabatan, gaji, pengalaman_bekerja, skor_performance, tanggal_hire) VALUES
('Agus Santoso', 35, 'Laki-laki', 1, 'Senior Staff', 12000000, 10, 78, '2013-05-12'),
('Siti Nurhaliza', 29, 'Perempuan', 2, 'Staff', 7500000, 5, 82, '2019-03-18'),
('Budi Hartono', 40, 'Laki-laki', 3, 'Manager', 30000000, 17, 88, '2008-11-01'),
('Dewi Lestari', 26, 'Perempuan', 4, 'Staff', 9000000, 4, 91, '2020-07-22'),
('Rahmat Hidayat', 32, 'Laki-laki', 5, 'Senior Staff', 15000000, 7, 76, '2016-04-15'),
('Andi Wijaya', 45, 'Laki-laki', 1, 'Manager', 35000000, 22, 84, '2003-01-10'),
('Kartini Putri', 30, 'Perempuan', 7, 'Staff', 8000000, 6, 80, '2017-10-25'),
('Joko Widodo', 38, 'Laki-laki', 6, 'Supervisor', 20000000, 12, 85, '2011-06-14'),
('Maya Sari', 28, 'Perempuan', 4, 'Senior Staff', 14000000, 5, 79, '2018-09-05'),
('Hendra Pratama', 50, 'Laki-laki', 2, 'Manager', 40000000, 25, 83, '1998-02-20'),
('Nur Aisyah', 27, 'Perempuan', 5, 'Staff', 8000000, 4, 77, '2019-06-01'),
('Eko Prasetyo', 33, 'Laki-laki', 6, 'Staff', 9000000, 8, 79, '2015-03-11'),
('Fitri Andini', 29, 'Perempuan', 7, 'Staff', 7500000, 5, 81, '2019-09-23'),
('Yudi Kurniawan', 41, 'Laki-laki', 1, 'Supervisor', 22000000, 18, 84, '2007-04-16'),
('Sri Wahyuni', 36, 'Perempuan', 2, 'Senior Staff', 13000000, 12, 86, '2011-08-20'),
('Ahmad Fauzi', 28, 'Laki-laki', 3, 'Staff', 8000000, 4, 80, '2019-02-12'),
('Lestari Dewanti', 34, 'Perempuan', 4, 'Senior Staff', 14500000, 9, 85, '2014-07-18'),
('Bayu Saputra', 39, 'Laki-laki', 5, 'Supervisor', 21000000, 15, 83, '2009-12-04'),
('Nina Kartika', 25, 'Perempuan', 6, 'Staff', 7800000, 3, 74, '2021-05-09'),
('Yusuf Maulana', 31, 'Laki-laki', 7, 'Senior Staff', 12500000, 7, 82, '2016-10-14'),
('Indah Permata', 42, 'Perempuan', 1, 'Staff', 9500000, 20, 79, '2004-03-02'),
('Darmawan Putra', 37, 'Laki-laki', 2, 'Supervisor', 23000000, 14, 87, '2009-11-22'),
('Mega Putri', 29, 'Perempuan', 3, 'Staff', 8000000, 6, 75, '2017-07-13'),
('Rizky Aditya', 46, 'Laki-laki', 4, 'Manager', 45000000, 23, 88, '2000-01-29'),
('Tika Larasati', 28, 'Perempuan', 5, 'Staff', 7600000, 4, 77, '2019-08-17'),
('Syahrul Anwar', 35, 'Laki-laki', 6, 'Senior Staff', 13500000, 10, 81, '2013-05-28'),
('Putri Amelia', 32, 'Perempuan', 7, 'Supervisor', 21000000, 9, 86, '2014-12-06'),
('Farhan Akbar', 40, 'Laki-laki', 1, 'Staff', 8800000, 16, 80, '2007-08-21'),
('Yuni Astuti', 27, 'Perempuan', 2, 'Staff', 7700000, 3, 78, '2020-04-14'),
('Zulkifli Hasan', 44, 'Laki-laki', 3, 'Supervisor', 25000000, 21, 84, '2002-09-15'),
('Dina Novita', 30, 'Perempuan', 4, 'Staff', 8200000, 5, 79, '2018-06-11'),
('Fajar Ramadhan', 33, 'Laki-laki', 5, 'Senior Staff', 15000000, 8, 82, '2015-02-19'),
('Citra Ayu', 39, 'Perempuan', 6, 'Staff', 8700000, 14, 81, '2010-07-01'),
('Hafiz Nur', 36, 'Laki-laki', 7, 'Staff', 8300000, 11, 80, '2012-03-25'),
('Murniati Sari', 41, 'Perempuan', 1, 'Senior Staff', 16000000, 18, 83, '2006-11-09'),
('Ridwan Kamil', 50, 'Laki-laki', 2, 'Manager', 50000000, 25, 89, '1998-05-22'),
('Selvi Anggraeni', 29, 'Perempuan', 3, 'Staff', 7900000, 6, 77, '2017-09-03'),
('Taufik Hidayat', 34, 'Laki-laki', 4, 'Senior Staff', 14000000, 10, 85, '2012-12-14'),
('Nabila Syifa', 27, 'Perempuan', 5, 'Staff', 7700000, 3, 79, '2020-10-11'),
('Andrian Setiawan', 38, 'Laki-laki', 6, 'Supervisor', 22000000, 14, 86, '2009-05-20'),
('Bella Oktaviani', 31, 'Perempuan', 7, 'Staff', 8100000, 8, 80, '2016-03-29'),
('Junaedi Ahmad', 47, 'Laki-laki', 1, 'Manager', 60000000, 24, 88, '1999-02-18'),
('Marisa Fitriani', 30, 'Perempuan', 2, 'Staff', 7600000, 5, 77, '2018-08-30'),
('Galih Saputra', 43, 'Laki-laki', 3, 'Senior Staff', 17000000, 20, 85, '2003-06-12'),
('Ririn Oktaviani', 26, 'Perempuan', 4, 'Staff', 7500000, 3, 78, '2021-01-07'),
('Adi Putra', 35, 'Laki-laki', 5, 'Senior Staff', 16000000, 11, 84, '2012-11-16'),
('Anisa Nur', 28, 'Perempuan', 6, 'Staff', 8000000, 4, 80, '2019-05-25'),
('Ferry Gunawan', 39, 'Laki-laki', 7, 'Senior Staff', 15000000, 13, 82, '2010-09-19'),
('Nia Maharani', 33, 'Perempuan', 1, 'Staff', 8700000, 9, 81, '2014-04-28'),
('Asep Sunarya', 42, 'Laki-laki', 2, 'Senior Staff', 15500000, 19, 83, '2005-07-22'),
('Yuliana Puspita', 29, 'Perempuan', 3, 'Staff', 7800000, 5, 78, '2018-03-08'),
('Heru Cahyono', 37, 'Laki-laki', 4, 'Supervisor', 24000000, 13, 87, '2009-10-01'),
('Dewi Pertiwi', 26, 'Perempuan', 5, 'Staff', 7600000, 3, 76, '2021-06-04'),
('Agung Setiawan', 31, 'Laki-laki', 6, 'Senior Staff', 14000000, 7, 84, '2016-01-20'),
('Laila Fitri', 40, 'Perempuan', 7, 'Supervisor', 25000000, 15, 85, '2008-08-30'),
('Toni Saputra', 45, 'Laki-laki', 1, 'Supervisor', 28000000, 20, 86, '2003-12-02'),
('Salsa Bela', 27, 'Perempuan', 2, 'Staff', 7700000, 4, 77, '2019-07-24'),
('Irwan Syah', 36, 'Laki-laki', 3, 'Staff', 8600000, 11, 82, '2012-05-17'),
('Ratna Dewi', 34, 'Perempuan', 4, 'Senior Staff', 15000000, 9, 84, '2013-09-14'),
('Bagus Setiawan', 30, 'Laki-laki', 5, 'Staff', 8100000, 6, 78, '2017-11-27'),
('Lina Marlina', 38, 'Perempuan', 6, 'Senior Staff', 15500000, 12, 83, '2011-07-08'),
('Arief Gunawan', 41, 'Laki-laki', 7, 'Staff', 8800000, 17, 81, '2006-02-15'),
('Hesti Ayuning', 29, 'Perempuan', 1, 'Staff', 7700000, 4, 79, '2019-09-30'),
('Samsul Arifin', 35, 'Laki-laki', 2, 'Supervisor', 26000000, 10, 85, '2011-04-22'),
('Dian Anggraini', 28, 'Perempuan', 3, 'Senior Staff', 13500000, 5, 80, '2018-12-18'),
('Rio Nugroho', 33, 'Laki-laki', 4, 'Staff', 8400000, 9, 81, '2014-02-11'),
('Sari Wulandari', 27, 'Perempuan', 5, 'Staff', 7800000, 3, 77, '2021-03-16'),
('Cahyo Prabowo', 38, 'Laki-laki', 6, 'Supervisor', 24000000, 14, 86, '2008-05-20'),
('Novi Lestari', 30, 'Perempuan', 7, 'Staff', 8000000, 6, 80, '2016-11-14'),
('Edy Susanto', 44, 'Laki-laki', 1, 'Senior Staff', 18000000, 21, 84, '2001-06-23'),
('Rahmi Aprilia', 25, 'Perempuan', 2, 'Staff', 7500000, 2, 76, '2022-07-18'),
('Kurniawan Jaya', 39, 'Laki-laki', 3, 'Senior Staff', 15500000, 13, 83, '2010-01-05'),
('Alifah Nur', 32, 'Perempuan', 4, 'Staff', 8300000, 7, 79, '2015-10-09'),
('Hendri Saputra', 47, 'Laki-laki', 5, 'Manager', 55000000, 24, 87, '1999-08-27'),
('Vina Amelia', 26, 'Perempuan', 6, 'Staff', 7800000, 3, 78, '2021-04-13'),
('Yoga Permadi', 34, 'Laki-laki', 7, 'Senior Staff', 14500000, 10, 82, '2012-11-19'),
('Nabila Zahra', 31, 'Perempuan', 1, 'Staff', 8200000, 6, 80, '2017-01-30'),
('Dedi Gunawan', 42, 'Laki-laki', 2, 'Senior Staff', 17000000, 18, 85, '2005-03-21'),
('Maya Fitri', 28, 'Perempuan', 3, 'Staff', 7700000, 4, 79, '2019-08-11'),
('Fauzan Ramli', 36, 'Laki-laki', 4, 'Staff', 8500000, 10, 81, '2012-05-23'),
('Indira Kusuma', 31, 'Perempuan', 5, 'Senior Staff', 14500000, 7, 84, '2015-09-14'),
('Rendy Firmansyah', 38, 'Laki-laki', 6, 'Supervisor', 23000000, 14, 86, '2009-07-18'),
('Selma Oktavia', 27, 'Perempuan', 7, 'Staff', 7800000, 3, 78, '2021-01-25'),
('Gunawan Adi', 41, 'Laki-laki', 1, 'Staff', 9000000, 18, 82, '2006-06-05'),
('Hana Lestari', 33, 'Perempuan', 2, 'Staff', 8200000, 9, 80, '2014-10-17'),
('Rudi Setiawan', 44, 'Laki-laki', 3, 'Senior Staff', 16000000, 20, 83, '2003-04-19'),
('Intan Maharani', 30, 'Perempuan', 4, 'Staff', 8100000, 6, 79, '2017-11-02'),
('Bagus Kurniawan', 37, 'Laki-laki', 5, 'Supervisor', 24000000, 13, 87, '2009-03-28'),
('Novi Amelia', 26, 'Perempuan', 6, 'Staff', 7600000, 3, 77, '2021-09-12'),
('Dwi Handoko', 39, 'Laki-laki', 7, 'Staff', 8700000, 15, 81, '2010-08-03'),
('Putri Wulandari', 35, 'Perempuan', 1, 'Senior Staff', 15000000, 12, 84, '2011-12-22'),
('Arman Siregar', 47, 'Laki-laki', 2, 'Manager', 60000000, 25, 88, '1998-07-15'),
('Cici Andriana', 29, 'Perempuan', 3, 'Staff', 8000000, 5, 80, '2018-02-08'),
('Yoga Darmawan', 32, 'Laki-laki', 4, 'Senior Staff', 14000000, 9, 83, '2013-11-05'),
('Fadhila Sari', 27, 'Perempuan', 5, 'Staff', 7700000, 4, 78, '2019-06-21'),
('Anwar Hakim', 36, 'Laki-laki', 6, 'Staff', 8800000, 11, 82, '2011-04-09'),
('Lisa Anggraini', 31, 'Perempuan', 7, 'Senior Staff', 14500000, 7, 85, '2015-01-14'),
('Rio Setiabudi', 40, 'Laki-laki', 1, 'Supervisor', 25000000, 16, 86, '2008-09-07'),
('Dian Permatasari', 29, 'Perempuan', 2, 'Staff', 7900000, 5, 80, '2018-07-12'),
('Rahmat Gunawan', 37, 'Laki-laki', 3, 'Senior Staff', 15500000, 12, 83, '2011-03-19'),
('Nadia Azzahra', 26, 'Perempuan', 4, 'Staff', 7700000, 3, 78, '2021-06-10'),
('Taufan Prakoso', 42, 'Laki-laki', 5, 'Supervisor', 26000000, 18, 85, '2005-11-25'),
('Silvia Anggun', 31, 'Perempuan', 6, 'Senior Staff', 14500000, 7, 82, '2015-04-14');

-- ========================
-- 5. JOIN 2 TABEL (Karyawan + Departemen)
-- ========================
ALTER TABLE karyawan
ADD COLUMN nama_departemen VARCHAR(100) AFTER departemen_id;

UPDATE karyawan k
JOIN departemen d ON k.departemen_id = d.departemen_id
SET k.nama_departemen = d.nama_departemen;

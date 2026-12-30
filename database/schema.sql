-- MySQL Workbench-এ root দিয়ে connect করে পুরো script run করো (⚡ আইকন)
CREATE DATABASE IF NOT EXISTS student_management_2;
USE student_management_2;

CREATE TABLE IF NOT EXISTS student (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  name       VARCHAR(100) NOT NULL,
  age        INT          NOT NULL,
  mail       VARCHAR(100) NOT NULL,
  roll       VARCHAR(100) NOT NULL UNIQUE,
  session    VARCHAR(20)  NOT NULL,
  english_score INT       NOT NULL,
  math_score    INT       NOT NULL,
  history_score INT       NOT NULL,
  created_at DATETIME,
  updated_at DATETIME
);

CREATE TABLE IF NOT EXISTS courses (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(100),
  description VARCHAR(100),
  code        VARCHAR(100)
);

-- যাচাই
SELECT * FROM student;

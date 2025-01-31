CREATE DATABASE IF NOT EXISTS test;
USE test;
CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id));
INSERT INTO users (username, passwd) VALUES ('Dumb', '54521'), ('Angelina', '122345'), ('Dummy', '1245'), ('secure', '12345'), ('stupid', 'ksdjfkl'), ('superman', 'sdkfljkds'), ('batman', 'skldjfs'), ('admin', 'sdklfjsld');

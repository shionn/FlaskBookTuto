-- il est important que le fichier soit réentrant
CREATE TABLE IF NOT EXISTS `book` (
	id INTEGER PRIMARY KEY,
	name VARCHAR(200) NOT NULL
);

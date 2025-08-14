
            
CREATE DATABASE news_db;
USE news_db;
CREATE TABLE news (
           id INT AUTO_INCREMENT PRIMARY KEY,
            title TEXT,
			text TEXT,
            label INT );

    USE news_db;
SELECT * FROM news LIMIT 10;
       
USE library_db;

SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE REVIEW;
TRUNCATE TABLE LOAN;
TRUNCATE TABLE MEMBER;
TRUNCATE TABLE BOOK;
TRUNCATE TABLE CATEGORY;
TRUNCATE TABLE PUBLISHER;
TRUNCATE TABLE AUTHOR;
SET FOREIGN_KEY_CHECKS = 1;

INSERT INTO AUTHOR (author_id, name, country) VALUES
(1, 'Naguib Mahfouz', 'Egypt'),
(2, 'Taha Hussein', 'Egypt'),
(3, 'William Shakespeare', 'UK'),
(4, 'Paulo Coelho', 'Brazil'),
(5, 'George Orwell', 'UK');

INSERT INTO PUBLISHER (publisher_id, name, country) VALUES
(1, 'Dar El Shorouk', 'Egypt'),
(2, 'Penguin Books', 'UK'),
(3, 'HarperCollins', 'USA');

INSERT INTO CATEGORY (category_id, name) VALUES
(1, 'Fiction'),
(2, 'History'),
(3, 'Philosophy');

INSERT INTO BOOK (book_id, title, price, publish_year, author_id, publisher_id, category_id) VALUES
(1, 'Palace Walk', 25.00, 1956, 1, 1, 1),
(2, 'Sugar Street', 18.00, 1957, 1, 1, 1),
(3, 'Midaq Alley', 15.00, 1947, 1, 1, 1),
(4, 'The Days', 12.00, 1929, 2, 1, 2),
(5, 'The Future of Culture in Egypt', 35.00, 1938, 2, 1, 2),
(6, 'Hamlet', 22.00, 1603, 3, 2, 1),
(7, 'Macbeth', 20.00, 1606, 3, 2, 1),
(8, 'The Alchemist', 30.00, 1988, 4, 3, 1),
(9, '1984', 14.00, 1949, 5, 2, 3),
(10, 'Animal Farm', 10.00, 1945, 5, 2, 3);

INSERT INTO MEMBER (member_id, name, email, join_date) VALUES
(1, 'Hamdy Mabrouk', 'hamdy@example.com', '2026-01-10'),
(2, 'Ahmed Ali', 'ahmed@example.com', '2026-02-15'),
(3, 'Sara Mahmoud', 'sara@example.com', '2026-03-01'),
(4, 'Omar Hassan', 'omar@example.com', '2026-03-20'),
(5, 'Nour Ebrahim', 'nour@example.com', '2026-04-05');

INSERT INTO LOAN (loan_id, book_id, member_id, loan_date, return_date) VALUES
(1, 1, 1, '2026-05-01', '2026-05-15'),
(2, 2, 1, '2026-05-10', '2026-05-20'),
(3, 5, 1, '2026-06-01', NULL),
(4, 6, 1, '2026-06-05', NULL),
(5, 3, 2, '2026-05-12', '2026-05-25'),
(6, 4, 3, '2026-05-18', NULL);

INSERT INTO REVIEW (review_id, book_id, member_id, rating, review_date) VALUES
(1, 1, 1, 5, '2026-05-16'),
(2, 1, 2, 4, '2026-05-17'),
(3, 2, 1, 5, '2026-05-21'),
(4, 3, 2, 3, '2026-05-26'),
(5, 5, 3, 5, '2026-06-02'),
(6, 6, 1, 4, '2026-06-06'),
(7, 8, 4, 5, '2026-06-10'),
(8, 9, 3, 2, '2026-06-11');
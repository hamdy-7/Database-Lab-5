USE library_db;

SELECT title, price, (SELECT AVG(price) FROM book_details) AS avg_library_price
FROM book_details
WHERE price > (SELECT AVG(price) FROM book_details)
ORDER BY price DESC;

SELECT B.book_id, B.title, B.price
FROM BOOK B
WHERE NOT EXISTS (
    SELECT 1 FROM LOAN L WHERE L.book_id = B.book_id
);

SELECT M.member_id, M.name, M.email
FROM MEMBER M
WHERE NOT EXISTS (
    SELECT 1 FROM LOAN L WHERE L.member_id = M.member_id
);

SELECT category_name, title, price
FROM book_details bd
WHERE price = (
    SELECT MAX(price)
    FROM book_details bd_inner
    WHERE bd_inner.category_id = bd.category_id
);

SELECT category_name, title, price
FROM book_details bd
WHERE price > (
    SELECT AVG(price)
    FROM book_details bd_inner
    WHERE bd_inner.category_id = bd.category_id
);

SELECT member_stats.member_id, member_stats.name, member_stats.email, member_stats.user_loans
FROM (
    SELECT M.member_id, M.name, M.email, COUNT(L.loan_id) AS user_loans
    FROM MEMBER M
    LEFT JOIN LOAN L ON M.member_id = L.member_id
    GROUP BY M.member_id, M.name, M.email
) member_stats,
(
    SELECT AVG(member_loan_count) AS avg_loans
    FROM (
        SELECT COUNT(loan_id) AS member_loan_count
        FROM MEMBER M
        LEFT JOIN LOAN L ON M.member_id = L.member_id
        GROUP BY M.member_id
    ) t
) overall_avg
WHERE member_stats.user_loans > overall_avg.avg_loans;

SELECT DISTINCT A.author_id, A.name, A.country
FROM AUTHOR A
WHERE EXISTS (
    SELECT 1 
    FROM BOOK B
    JOIN LOAN L ON B.book_id = L.book_id
    WHERE B.author_id = A.author_id
);

SELECT 
    B.book_id, 
    B.title, 
    COUNT(R.review_id) AS total_reviews,
    COALESCE(ROUND(AVG(R.rating), 2), 0) AS avg_rating,
    CASE 
        WHEN COUNT(R.review_id) = 0 THEN 'No review'
        WHEN AVG(R.rating) >= 4.5 THEN 'Excellent'
        WHEN AVG(R.rating) >= 3.5 THEN 'Good'
        ELSE 'Fair'
    END AS rating_label
FROM BOOK B
LEFT JOIN REVIEW R ON B.book_id = R.book_id
GROUP BY B.book_id, B.title;

SELECT B.book_id, B.title, ROUND(AVG(R.rating), 2) AS avg_rating
FROM BOOK B
JOIN REVIEW R ON B.book_id = R.book_id
GROUP BY B.book_id, B.title
HAVING AVG(R.rating) > (
    SELECT AVG(rating) FROM REVIEW
);

SELECT country FROM AUTHOR
UNION
SELECT country FROM PUBLISHER;

SELECT country FROM AUTHOR
INTERSECT
SELECT country FROM PUBLISHER;

SELECT country FROM AUTHOR
EXCEPT
SELECT country FROM PUBLISHER;

SELECT name, 'Author' AS type FROM AUTHOR
UNION ALL
SELECT name, 'Member' AS type FROM MEMBER
ORDER BY name ASC;
import os
from flask import Flask, render_template, request
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME', 'library_db')
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/above-average')
def above_average():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
        SELECT title, price, (SELECT AVG(price) FROM book_details) AS avg_library_price
        FROM book_details
        WHERE price > (SELECT AVG(price) FROM book_details)
        ORDER BY price DESC;
    """
    cursor.execute(query)
    books = cursor.fetchall()
    
    cursor.execute("SELECT AVG(price) AS overall_avg FROM book_details;")
    overall_avg_res = cursor.fetchone()['overall_avg']
    overall_avg = float(overall_avg_res) if overall_avg_res is not None else 0.0
    
    cursor.close()
    conn.close()
    return render_template('above_average.html', books=books, overall_avg=overall_avg)

@app.route('/never-borrowed')
def never_borrowed():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT B.book_id, B.title, B.price, C.name as category_name
        FROM BOOK B
        JOIN CATEGORY C ON B.category_id = C.category_id
        WHERE NOT EXISTS (
            SELECT 1 FROM LOAN L WHERE L.book_id = B.book_id
        );
    """)
    unborrowed_books = cursor.fetchall()
    
    cursor.execute("""
        SELECT M.member_id, M.name, M.email, M.join_date
        FROM MEMBER M
        WHERE NOT EXISTS (
            SELECT 1 FROM LOAN L WHERE L.member_id = M.member_id
        );
    """)
    unactive_members = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('never_borrowed.html', books=unborrowed_books, members=unactive_members)

@app.route('/best-category')
def best_category():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT category_name, title, price, author_name
        FROM book_details bd
        WHERE price = (
            SELECT MAX(price)
            FROM book_details bd_inner
            WHERE bd_inner.category_id = bd.category_id
        );
    """)
    top_books = cursor.fetchall()
    
    cursor.execute("""
        SELECT category_name, title, price, author_name
        FROM book_details bd
        WHERE price > (
            SELECT AVG(price)
            FROM book_details bd_inner
            WHERE bd_inner.category_id = bd.category_id
        );
    """)
    above_cat_avg_books = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('best_category.html', top_books=top_books, above_cat_avg_books=above_cat_avg_books)

@app.route('/active-members')
def active_members():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT AVG(member_loan_count) AS avg_loans
        FROM (
            SELECT COUNT(loan_id) AS member_loan_count
            FROM MEMBER M
            LEFT JOIN LOAN L ON M.member_id = L.member_id
            GROUP BY M.member_id
        ) t;
    """)
    avg_loans_raw = cursor.fetchone()['avg_loans']
    avg_loans_val = float(avg_loans_raw) if avg_loans_raw is not None else 0.0
    
    cursor.execute("""
        SELECT member_stats.member_id, member_stats.name, member_stats.email, member_stats.user_loans
        FROM (
            SELECT M.member_id, M.name, M.email, COUNT(L.loan_id) AS user_loans
            FROM MEMBER M
            LEFT JOIN LOAN L ON M.member_id = L.member_id
            GROUP BY M.member_id, M.name, M.email
        ) member_stats
        WHERE member_stats.user_loans > %s;
    """, (avg_loans_val,))
    top_members = cursor.fetchall()
    
    cursor.execute("""
        SELECT DISTINCT A.author_id, A.name, A.country
        FROM AUTHOR A
        WHERE EXISTS (
            SELECT 1 
            FROM BOOK B
            JOIN LOAN L ON B.book_id = L.book_id
            WHERE B.author_id = A.author_id
        );
    """)
    active_authors = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('active_members.html', top_members=top_members, active_authors=active_authors, avg_loans=round(avg_loans_val, 2))

@app.route('/reviews')
def reviews():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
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
    """)
    all_reviews = cursor.fetchall()
    
    cursor.execute("""
        SELECT B.book_id, B.title, ROUND(AVG(R.rating), 2) AS avg_rating
        FROM BOOK B
        JOIN REVIEW R ON B.book_id = R.book_id
        GROUP BY B.book_id, B.title
        HAVING AVG(R.rating) > (
            SELECT AVG(rating) FROM REVIEW
        );
    """)
    top_rated_books = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('reviews.html', reviews=all_reviews, top_rated_books=top_rated_books)

@app.route('/countries-people')
def countries_people():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT country FROM AUTHOR UNION SELECT country FROM PUBLISHER;")
    all_countries = [r['country'] for r in cursor.fetchall()]
    
    cursor.execute("SELECT country FROM AUTHOR INTERSECT SELECT country FROM PUBLISHER;")
    both_countries = [r['country'] for r in cursor.fetchall()]
    
    cursor.execute("SELECT country FROM AUTHOR EXCEPT SELECT country FROM PUBLISHER;")
    author_only_countries = [r['country'] for r in cursor.fetchall()]
    
    cursor.execute("""
        SELECT name, 'Author' AS type FROM AUTHOR
        UNION ALL
        SELECT name, 'Member' AS type FROM MEMBER
        ORDER BY name ASC;
    """)
    people_list = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('countries_people.html', 
                           all_countries=all_countries, 
                           both_countries=both_countries, 
                           author_only_countries=author_only_countries, 
                           people_list=people_list)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
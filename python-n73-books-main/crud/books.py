from core.db_settings import execute_query
from category import show_all_categories



def add_book():
    if show_all_categories() is None:
        return None
    category_id = input("Enter category id: ")
    # check this id is existing or not

    name = input("Enter book name: ")
    author = input("Enter book author: ")
    note = input("Enter note: ")
    status = input("Enter book status(done,ongoing,new): ")
    query = "INSERT INTO books (category_id, name, author, note, status) VALUES (%s, %s, %s, %s, %s)"
    params = (category_id, name, author, note, status,)
    if execute_query(query=query, params=params):
        print("Books is added")
        return None
    else:
        print("Something getting wrong, please try again later")
        return True

import psycopg2

def delete_book(book_id):
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="your_database",
            user="your_user",
            password="your_password"
        )

        cursor = conn.cursor()

        sql = "DELETE FROM books WHERE id = %s"
        cursor.execute(sql, (book_id,))

        conn.commit()

        if cursor.rowcount > 0:
            print(" Kitob muvaffaqiyatli o‘chirildi")
        else:
            print(" Bunday ID li kitob topilmadi")

        cursor.close()
        conn.close()

    except Exception as e:
        print("Xatolik:", e)



delete_book(3)







def search_book():
    """search with name, note, author"""
    key = input("Qidirish (name / author / note): ")

    query = """
          SELECT id, name, author, note, status
          FROM books
          WHERE name ILIKE %s
             OR author ILIKE %s
             OR note ILIKE %s
      """
    params = (f"%{key}%", f"%{key}%", f"%{key}%")

    result = execute_query(query, params, fetch=True)

    print("\n Qidiruv natijasi:")
    for row in result:
        print(row)


def show_all_books():
        query = """
            SELECT 
                b.id,
                b.name,
                b.author,
                b.note,
                b.status,
                c.name AS category
            FROM books b
            JOIN categories c ON c.id = b.category_id
            ORDER BY b.id
        """
        books = execute_query(query, fetch=True)

        print("\n Barcha kitoblar:")
        for book in books:
            print(book)
show_all_books()



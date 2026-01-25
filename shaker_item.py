from shaker_db import get_connection
import json

class ShakerItem:
    def __init__(self, name, alcohol, taste, instruction, ingredients, id=None):
        self.id = id
        self.name = name
        self.alcohol = alcohol
        self.taste = taste
        self.instruction = instruction
        self.ingredients = ingredients

    def add_cocktail(self):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO Cocktails (name, alcohol, taste, instruction, ingredients)
                VALUES (?, ?, ?, ?, ?)
            """, (self.name, self.alcohol, self.taste, self.instruction, json.dumps(self.ingredients)))
            conn.commit()
            return True
        except Exception as e:
            print("Error while adding:", e)
            return False
        finally:
            conn.close()

    @staticmethod
    def delete_cocktail(cocktail_id):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM Cocktails WHERE id=?", (cocktail_id,))
            conn.commit()

            if cursor.rowcount == 0:
                print(f"No cocktail found with id {cocktail_id}")
                return False
            
            return True
        except Exception as e:
            print("Error while deleting:", e)
            return False
        finally:
            conn.close()

    @staticmethod
    def search_by_alcohol(alcohol_type):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""SELECT * FROM Cocktails WHERE LOWER(alcohol) = LOWER(?)""", (alcohol_type,))
        rows = cursor.fetchall()
        conn.close()
        return rows

    @staticmethod
    def search_by_name(name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Cocktails WHERE name LIKE ?", (f"{name}%",))
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    @staticmethod
    def search_by_id(cocktail_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Cocktails WHERE id=?", (cocktail_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows
    
    def update_coctail(self):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                UPDATE Cocktails SET name = ?, alcohol = ?, taste = ?, instruction = ?, ingredients = ?
                WHERE id = ?
            """, (self.name, self.alcohol, self.taste, self.instruction, json.dumps(self.ingredients), self.id))
            conn.commit()

            if cursor.rowcount == 0:
                print(f"No cocktail found with id {self.id}")
                return False

            return True
        except Exception as e:
            print("Error while updating:", e)
            return False
        finally:
            conn.close()

from shaker_db import create_tables, load_from_json, get_connection
from shaker_item import ShakerItem
import json

def print_cocktails_table(rows):
    if not rows:
        print("No cocktails found!")
        return
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Alcohol: {row[2]} | Taste: {row[3]}")
        print(f"Instruction: {row[4]}")
        ingredients = json.loads(row[5])
        print("Ingredients:")
        for ing in ingredients:
            print(f"  - {ing['name']} ({ing['type']})")
        print("-"*50)

def view_all_cocktails():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Cocktails")
    rows = cursor.fetchall()
    conn.close()
    print("\nFULL COLLECTION\n")
    print_cocktails_table(rows)

def search_menu():
    while True:
        print("\nSEARCH MENU\n")
        print("1. Serch by ID")
        print("1. Search by alcohol")
        print("2. Search by name")
        print("0. Back to main")

        choice = input("Your choice: ").strip()
        if choice == "0":
            break

        elif choice == "1":
            id_input = int(input("Enter ID: ").strip())
            rows = ShakerItem.search_by_id(id_input)
            print(f"\n SEARCH BY {id_input} \n")
            print_cocktails_table(rows)

        elif choice == "2":
            alcohol = input("Enter alcohol type (like: Vodka, Gin, Rum, ...): ").strip().capitalize()
            rows = ShakerItem.search_by_alcohol(alcohol)
            print(f"\n SEARCH BY {alcohol} \n")
            print_cocktails_table(rows)

        elif choice == "3":
            name = input("Enter cocktail name: ").strip().capitalize()
            rows = ShakerItem.search_by_name(name)
            print(f"\n SEARCH BY {name} \n")
            print_cocktails_table(rows)
        else:
            print("Wrong input!")

def add_custom_cocktail():
    name = input("Name: ").strip()
    alcohol = input("Alcohol: ").strip()
    taste = input("Taste: ").strip()
    instruction = input("Instruction: ").strip()
    ingredients = []
    while True:
        ing_name = input("Ingredient name (leave empty to finish): ").strip()
        if not ing_name:
            break
        ing_type = input("Ingredient type: ").strip()
        ingredients.append({"name": ing_name, "type": ing_type})

    cocktail = ShakerItem(name, alcohol, taste, instruction, ingredients)
    if cocktail.add_cocktail():
        print("Cocktail added successfully!")

def update_coctail_in_collection():
    cocktail_id = input("Enter cocktail ID to update: ").strip()
    try:
        cocktail_id = int(cocktail_id)
    except ValueError:
        print("ID must be a number!")
        return
    
    name = input("Name: ").strip()
    alcohol = input("Alcohol: ").strip()
    taste = input("Taste: ").strip()
    instruction = input("Instruction: ").strip()
    ingredients = []
    while True:
        ing_name = input("Ingredient name (leave empty to finish): ").strip()
        if not ing_name:
            break
        ing_type = input("Ingredient type: ").strip()
        ingredients.append({"name": ing_name, "type": ing_type})

    cocktail = ShakerItem(name, alcohol, taste, instruction, ingredients, id=cocktail_id)
    if cocktail.update_coctail():
        print("Cocktail updated successfully!")

def delete_cocktail():
    cocktail_id = input("Enter cocktail ID to delete: ").strip()
    if ShakerItem.delete_cocktail(cocktail_id):
        print("\nCocktail deleted successfully!\n")

def main():
    create_tables()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Cocktails")
    count = cursor.fetchone()[0]
    conn.close()
    if count == 0:
        load_from_json()

    while True:
        print("\nSHAKER COCKTAIL COLLECTION\n")
        print("1. View all cocktails")
        print("2. Search cocktails")
        print("3. Add your own cocktail")
        print("4. Update cocktail")
        print("5. Delete cocktail by ID")
        print("0. Exit")

        choice = input("Your choice: ").strip()
        if choice == "0":
            break

        elif choice == "1":
            view_all_cocktails()

        elif choice == "2":
            search_menu()

        elif choice == "3":
            add_custom_cocktail()

        elif choice == "4":
            update_coctail_in_collection()

        elif choice == "5":
            delete_cocktail()

        else:
            print("Wrong input!")

if __name__ == "__main__":
    main()


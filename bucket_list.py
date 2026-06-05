import psycopg2

class Bucket_list:
    def __init__(self, user, place):
        self.user = user
        self.place = place

    def __str__(self):
        return f"Your Current list:|{self.place}|"
    
    @property
    def user(self):
        return self._user
    
    @user.setter
    def user(self, user):
        if not user:
            raise ValueError("Missing Username")
        self._user = user

    @property
    def place(self):
        return self._place

    @place.setter
    def place(self, place):
        if not place:
            raise ValueError("Missing Place")
        self._place = place


def find_user(cursor, password):
    cursor.execute(
        """SELECT users.user_id, users.user_name, 
          login_history.login_id,
          login_history.login_time, bucket_list.task_id, bucket_list.task, bucket_list.created_at
        FROM users 
        LEFT JOIN login_history ON users.user_id = login_history.user_id
        LEFT JOIN bucket_list ON users.user_id = bucket_list.user_id
        WHERE users.user_id = %s""",
        (password,)
    )
    return cursor.fetchone()  

def main():
    connect = psycopg2.connect(
    host="localhost",
    database="bucket_list",
    user="postgres",
    password="1234",
    port=5432
    )
    cursor = connect.cursor()
    while True:
        print("\n1.Create New Account")
        print("2.Already Have Account, Wanna Login...")
        print("3.Quit")
        choice = input("Chose: ")
        if choice == "1":

            user = input("Your Name: ")
            password = int(input("Password: "))
        

            
            cursor.execute("INSERT INTO users(user_id, user_name) VALUES (%s, %s)",
            (password, user)
            )

            connect.commit()
            print("Account Created Successfully")
        
        
        elif choice == "2":
            while True:
                password = int(input("Enter Password: "))
                user = find_user(cursor, password)
                if user:
                    print(f"\n Account Found{user}")
                    print("1.Update Your Name")
                    print("2.Add Bucket List")
                    print("3.Delete Account.")
                    print("4.See Your Bucket List")
                    print("5.Quit to main menu")
                    choice = input("Chose: ")
                    if choice == "1":
                        query = "UPDATE users SET user_name = %s WHERE user_name = %s"
                        values = (input("New username: "), input("Past Username: "))

                        cursor.execute(query, values)

                        connect.commit()
                        print("Name Change Succesfully👍")
                    elif choice == "2":
                        cursor.execute("INSERT INTO bucket_list(user_id, task) VALUES (%s, %s)", (password, input("Add Your Bucket List Here: ")))

                        connect.commit()
                        print("Your Bucket List added Successfully❤️")
                    elif choice == "3":
                        cursor.execute("DELETE FROM users WHERE user_id = %s", (password ,))

                        connect.commit()
                        print("Id Delete Successfully")
                        break
                    elif choice == "4":
                        print(f"Name: {user[1]} \nBucket List: {user[5]}\nDay planed: {user[6]}")
                    elif choice == "5":
                        break

        elif choice == "3":
            
            break
        
if __name__ == "__main__":
    main()
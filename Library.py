import random

class Libray:
    Books =[]
    Member =[]

    def genrate_memberId(self):
        memberid =''
        for i in range(12):
            rand = random.randint(0,9)
            memberid +=str(rand)
        if memberid == '0' :
            memberid = str(random.randint(1,9))+memberid[1:]

        return memberid

    def genrate_bookid(self):
        Bookid =''
        for i in range(13):
            rand = random.randint(0,9)
            Bookid +=str(rand)
        if Bookid == '0' :
            Bookid = str(random.randint(1,9)) +Bookid[1:]

        return Bookid

    def add_member(self):
        print("\n" + "="*40)
        print("   ➕  NEW MEMBER REGISTRATION")
        print("="*40)

        Name = input(" >> Enter Full Name      : ")
        number = input(" >> Enter Phone Number   : ")

        if len(number)!= 10:
            print("\n ⚠️  ERROR: Contact number must be 10 digits.")
            return

        for i in self.Member:
            if(number == i['number']) :
                print("\n ⚠️  ERROR: This number already exists.")
            return

        pin = int(input(" >> Set a 4-Digit PIN    : "))
        if len(str(pin))!= 4 :
            print("\n ⚠️  ERROR: PIN must be exactly 4 digits.")
            return

        member = {
            "name" : Name.capitalize(),
            "number" : str(number),
            'pin': str(pin),
            "memberid" :  self.genrate_memberId(),
            "borrowed_books" : []
        }
        self.Member.append(member)

        print("-" * 40)
        print(f" ✅ Success! Welcome, {member['name']}")
        print(f" 🆔 Your Member ID is: {member['memberid']}")
        print("-" * 40)
        return

    def add_book(self):
        print("\n" + "="*40)
        print("   📖  ADD NEW BOOK")
        print("="*40)

        title = input(" >> Enter Book Title     : ")
        author = input(" >> Enter Author Name    : ")

        book = {
            "title" : title.capitalize(),
            "author" : author.capitalize(),
            "bookid" : self.genrate_bookid(),
            "borrowerid" : '',
            "isavailable" : True
        }
        self.Books.append(book)
        print(f"\n ✅ Book '{title}' added to library.")
        return

    def Login(self):
        print("\n" + "="*40)
        print("   🔐  MEMBER LOGIN")
        print("="*40)

        id = input(" >> Enter Contact or Member ID : ")
        index = -1

        if len(id) == 12 :
            for i,s in enumerate(self.Member):
                if s['memberid'] == str(id) :
                    index = i
            if index ==-1 :
                print("\n ❌ ID not found.")
                return
        if len(id) == 10:
            for i, s in enumerate(self.Member):
                if s['number'] ==  str(id)  :
                    index = i
                    break
                if index == -1 :
                    print("\n ❌ Number not found.")
                    return

        # checking the pin
        pin = input(' >> Enter your PIN            : ')
        if(self.Member[index]['pin'] == pin) :
                print("\n ✅ Login Successful!")
        else :
            print("\n ❌ Incorrect PIN.")
            return

        while True:
            print("\n" + "-"*30)
            print(f"   👤 DASHBOARD: {self.Member[index]['name']}")
            print("-"*30)
            print(" 1. 📖 Borrow a book")
            print(" 2. ↩️  Return a book")
            print(" 3. 🎒 My Borrowed Books")
            print(" 0. 🚪 Logout")
            print("-"*30)

            choice = input(" >> Select Option: ")

            if choice == "0":
                print("\n 🔒 Logged out successfully.")
                break
            elif choice == "1":
                self.borrow(index)
            elif choice == "2":
                self.return_book(index)
            elif choice == "3":
                print("\n 🎒 YOUR BOOKSHELF:")
                self.view_books(index)
            else:
                print("\n ⚠️  Invalid choice. Try again.")

    def search_book(self):
        book_index =[]
        print("\n" + "."*30)
        print("   🔍 SEARCH BOOKS")

        title = input(" >> Enter Title to search : ")
        author = input(" >> Enter Author to search: ")

        for i , book in enumerate(self.Books):
            if (book['title'] == title.capitalize() or book['author']==author.capitalize()) and book['isavailable'] == True  :
                book_index.append(i)
        return book_index

    def borrow(self , index):
        book_index_index = self.search_book()

        if not book_index_index:
            print("\n ⚠️  No available books found.")
            return

        print("\n" + "~"*40)
        print("   AVAILABLE BOOKS")
        print("~"*40)

        for i in range(len(book_index_index)):
            b_idx = book_index_index[i]
            print(f" {i+1}. {self.Books[b_idx]['title']:<20} | By: {self.Books[b_idx]['author']}")

        choice = int(input("\n >> Which book number do you want? "))

        if choice > len(book_index_index) :
            print("\n ❌ Number out of bounds")
            return

        choice -=1
        book_index = book_index_index[choice]
        self.Books[book_index]['isavailable'] = False
        self.Books[book_index]['borrowerid'] = self.Member[index]['memberid']

        self.Member[index]['borrowed_books'].append(self.Books[book_index]['bookid'] )

        print(f"\n ✅ Book Borrowed! Happy Reading.")

    def view_books(self ,index):
        memberid = self.Member[index]['memberid']
        found = False
        print("-" * 40)
        for i , book in enumerate(self.Books):
            if book['borrowerid'] == memberid  :
                print(f" 📘 Title: {book['title']:<15} | Author: {book['author']}")
                found = True

        if not found:
            print("    (No books borrowed yet)")
        print("-" * 40)
    def return_book(self, index):
        print("\n" + "="*40)
        print("   ↩️  RETURN BOOK")
        print("="*40)

        # Get the list of IDs the user has borrowed
        borrowed_ids = self.Member[index]['borrowed_books']

        if not borrowed_ids:
            print("\n ⚠️  You have no books to return.")
            return

        print("\n 📚 Your Borrowed Books:")
        # We need to find the titles for these IDs to show the user
        for b_id in borrowed_ids:
            for book in self.Books:
                if book['bookid'] == b_id:
                    print(f" 🆔 ID: {book['bookid']} | 📖 {book['title']}")

        id_to_return = input("\n >> Enter the Book ID to return: ")

        if id_to_return in borrowed_ids:
            # 1. Remove from Member's list
            self.Member[index]['borrowed_books'].remove(id_to_return)

            # 2. Update Library Database (Make it available again)
            for book in self.Books:
                if book['bookid'] == id_to_return:
                    book['isavailable'] = True
                    book['borrowerid'] = ''
                    break

            print(f"\n ✅ Book returned successfully!")
        else:
            print("\n ❌ You don't have a book with that ID.")

def main_menu():
    lib = Libray()

    while True:
        print("\n")
        print("╔══════════════════════════════╗")
        print("║   📚  LIBRARY SYSTEM v1.0    ║")
        print("╠══════════════════════════════╣")
        print("║  1. ➕ Add Member            ║")
        print("║  2. 📖 Add Book              ║")
        print("║  3. 🔐 Login / Dashboard     ║")
        print("║  5. 🛑 Exit                  ║")
        print("╚══════════════════════════════╝")

        choice = input(" >> Enter your choice: ")

        if choice == "1":
            lib.add_member()
        elif choice == "2":
            lib.add_book()
        elif choice == "3":
            lib.Login()
        elif choice == "5":
            print("\n 👋 Exiting... Have a great day!")
            break
        else:
            print("\n ❌ Invalid choice. Please try again.")

main_menu()
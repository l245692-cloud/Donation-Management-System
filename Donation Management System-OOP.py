USER_FILE = "simple_users.txt"
DONOR_FILE = "simple_donors.txt"
RECEIVER_FILE = "simple_receivers.txt"
DONATION_FILE = "simple_donations.txt"

class User:
    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password

    def to_line(self):
        return f"{self.name}|{self.email}|{self.password}"
    
    @staticmethod
    def from_line(line):
        parts = line.strip().split('|')
        if len(parts) == 3:
            return User(parts[0], parts[1], parts[2])
        return None

class Donor:
    def __init__(self, donor_id, company_name, contact_name):
        self.donor_id = str(donor_id) 
        self.company_name = company_name
        self.contact_name = contact_name

    def display(self):
        print(f"ID: {self.donor_id.ljust(4)} | Company: {self.company_name.ljust(15)} | Rabta Karne Wala: {self.contact_name}")

    def to_line(self):
        return f"{self.donor_id}|{self.company_name}|{self.contact_name}"

    @staticmethod
    def from_line(line):
        parts = line.strip().split('|')
        if len(parts) == 3:
            return Donor(parts[0], parts[1], parts[2])
        return None

class Receiver:
    def __init__(self, receiver_id, name, description):
        self.receiver_id = str(receiver_id)
        self.name = name
        self.description = description

    def display(self):
        print(f"ID: {self.receiver_id.ljust(4)} | Naam: {self.name.ljust(15)} | Tafseel: {self.description}")

    def to_line(self):
        return f"{self.receiver_id}|{self.name}|{self.description}"

    @staticmethod
    def from_line(line):
        parts = line.strip().split('|')
        if len(parts) == 3:
            return Receiver(parts[0], parts[1], parts[2])
        return None

class Donation:
    def __init__(self, donor_id, receiver_id, amount, user_email):
        self.donor_id = str(donor_id)
        self.receiver_id = str(receiver_id)
        self.amount = str(amount) 
        self.user_email = user_email

    def display(self):
        print(f"Donor ID: {self.donor_id} -> Receiver ID: {self.receiver_id} | Raqam: ${self.amount.ljust(8)} | Record Kiya: {self.user_email}")

    def to_line(self):
        return f"{self.donor_id}|{self.receiver_id}|{self.amount}|{self.user_email}"

    @staticmethod
    def from_line(line):
        parts = line.strip().split('|')
        if len(parts) == 4:
            return Donation(parts[0], parts[1], parts[2], parts[3])
        return None

class DonationSystem:
    def __init__(self, user_file, donor_file, receiver_file, donation_file):
        self.user_file = user_file
        self.donor_file = donor_file
        self.receiver_file = receiver_file
        self.donation_file = donation_file
        
        self.users = []
        self.donors = []
        self.receivers = []
        self.donations = []
        self.admin_password = "admin123"

        self.next_donor_id = 1
        self.next_receiver_id = 1

        self.load_data()
        print("System shuru ho gaya. Data load ho chuka hai.")

    def _load_data_list(self, filename, cls):
        data_list = []
        try:
            with open(filename, 'r') as f:
                for line in f:
                    obj = cls.from_line(line)
                    if obj:
                        data_list.append(obj)
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error: {filename} file parhne mein masla. {e}")
        return data_list

    def _save_data_list(self, filename, data_list):
        lines = []
        for obj in data_list:
            lines.append(obj.to_line())
        try:
            with open(filename, 'w') as f:
                f.write('\n'.join(lines)) 
        except IOError as e:    
            print(f"ERROR: Data save nahi ho saka {filename} mein. Detail: {e}")

    def load_data(self):
        self.users = self._load_data_list(self.user_file, User)

        self.donors = self._load_data_list(self.donor_file, Donor)
        if self.donors:
            max_id = max(int(d.donor_id) for d in self.donors)
            self.next_donor_id = max_id + 1

        self.receivers = self._load_data_list(self.receiver_file, Receiver)
        if self.receivers:
            max_id = max(int(r.receiver_id) for r in self.receivers)
            self.next_receiver_id = max_id + 1

        self.donations = self._load_data_list(self.donation_file, Donation)

    def add_donor(self):
        donor_id = self.next_donor_id
        self.next_donor_id += 1 
        
        print(f"--- Naya Donor ID: {donor_id} ---")
        
        company = input("Company ka Naam: ")
        contact = input("Rabta Karne Waale Shakhs ka Naam: ")
        
        new_donor = Donor(donor_id, company, contact)
        self.donors.append(new_donor)
        
        self._save_data_list(self.donor_file, self.donors)
        print("Donor kamyabi se daakhil ho gaya!")

    def list_donors(self):
        if not self.donors:
            print("Abhi tak koi donor register nahi hua.")
            return
        print("\n--- Donors ki List ---")
        for d in self.donors:
            d.display()

    def delete_donor(self):
        self.list_donors()
        did = input("Jis Donor ka ID delete karna hai, woh darj karein: ")
        
        initial_count = len(self.donors)
        self.donors = [d for d in self.donors if d.donor_id != did]
        
        if len(self.donors) < initial_count:
            self._save_data_list(self.donor_file, self.donors)
            print(f"Donor ID {did} delete ho gaya!")
        else:
            print(f"Donor ID '{did}' nahi mila!")

    def update_donor(self):
        self.list_donors()
        did = input("Jis Donor ki ID update karni hai, woh darj karein: ")
        
        for d in self.donors:
            if d.donor_id == did:
                print(f"--- Donor ID {did} ko update karein ---")
                d.company_name = input(f"New Company Naam (Pehle: {d.company_name}): ")
                d.contact_name = input(f"New Rabta Karne Waale ka Naam (Pehle: {d.contact_name}): ")
                self._save_data_list(self.donor_file, self.donors)
                print("Donor update ho gaya!")
                return
        print(f"Donor ID '{did}' nahi mili..!")
    
    def add_receiver(self):
        receiver_id = self.next_receiver_id
        self.next_receiver_id += 1 
        
        print(f"--- Naya  Receiver ID: {receiver_id} ---")
        
        name = input("Receiver ka Naam: ")
        description = input("Tafseel (maslan: Shelter, School, Waghaira): ")
        
        new_receiver = Receiver(receiver_id, name, description)
        self.receivers.append(new_receiver)
        
        self._save_data_list(self.receiver_file, self.receivers)
        print("Receiver kamyabi se daakhil ho gaya!")

    def list_receivers(self):
        if not self.receivers:
            print("Abhi tak koi receiver register nahi hua.")
            return
        print("\n--- Receivers ki List ---")
        for r in self.receivers:
            r.display()
    
    def record_donation(self, user_email):
        if not self.donors or not self.receivers:
            print("Pehle kam az kam ek Donor aur ek Receiver register karein.")
            return

        self.list_donors()
        self.list_receivers()
        
        donor_id = input("Donor ID darj karein: ")
        receiver_id = input("Receiver ID darj karein: ")
        
        try:
            amount_str = input("Donation ki Raqam darj karein (maslan: 50.00): ")
            float(amount_str) 
        except ValueError:
            print("Ghalat input. Raqam sirf number mein honi chahiye.")
            return

        new_donation = Donation(donor_id, receiver_id, amount_str, user_email)
        self.donations.append(new_donation)
        
        self._save_data_list(self.donation_file, self.donations)
        print("Donation kamyabi se record ho gayi!")

    def list_donations(self):
        if not self.donations:
            print("Abhi tak koi donation record nahi hui.")
            return
        print("\n--- Saari Donations ki History ---")
        for d in self.donations:
            d.display()

    def list_user_donations(self, user_email):
        if not self.donations:
            print("Abhi tak koi donation record nahi hui.")
            return
        print(f"\n--- Aapki Donation History ({user_email}) ---")
        found = False
        for d in self.donations:
            if d.user_email == user_email:
                d.display()
                found = True
        if not found:
            print("Aapne abhi tak koi donation record nahi ki hai.")
    
    def register_user(self):
        name = input("Naam darj karein: ")
        email = input("Email darj karein (login ke liye istemaal hoga): ")
        
        if any(u.email == email for u in self.users):
            print("Registration fail ho gaya. Yeh email pehle se register hai.")
            return

        password = input("Password darj karein: ")
        new_user = User(name, email, password)
        self.users.append(new_user)
        self._save_data_list(self.user_file, self.users)
        print("User kamyabi se register ho gaya! Ab login karein.")

    def login_user(self):
        email = input("Email darj karein: ")
        password = input("Password darj karein: ")
        for user in self.users:
            if user.email == email and user.password == password:
                print(f"Khush Amdeed, {user.name}! User login kamyab.")
                self.user_menu(user.email) 
                return
        print("Ghalat credentials. Email ya password ghalat hai.")
    
    def admin_login(self):
        pwd = input("Admin Password darj karein: ")
        if pwd == self.admin_password:
            print("Admin login kamyab!")
            self.admin_menu()
        else:
            print("Ghalat password! Dakhil hone ki ijazat nahi.")

    def admin_menu(self):
        while True:
            print("\n--- Admin Menu (Poora Intezaam) ---")
            print("1. Donor daakhil karein")
            print("2. Donor update karein")
            print("3. Donor delete karein")
            print("4. Donors ki list dekhein")
            print("5. Receiver daakhil karein")
            print("6. Receivers ki list dekhein")
            print("7. Saari Donations ki list dekhein")
            print("0. Logout karein")

            choice = input("Apni choice darj karein: ")
            
            if choice == "1": self.add_donor()
            elif choice == "2": self.update_donor()
            elif choice == "3": self.delete_donor()
            elif choice == "4": self.list_donors()
            elif choice == "5": self.add_receiver()
            elif choice == "6": self.list_receivers()
            elif choice == "7": self.list_donations()
            elif choice == "0": break
            else: print("Ghalat choice. Dobara koshish karein!")

    def user_menu(self, user_email):
        while True:
            print(f"\n--- User Menu ({user_email}) ---")
            print("1. Nayi Donation record karein")
            print("2. Apni Donation History dekhein")
            print("0. Logout karein")
            choice = input("Apna choice darj karein: ")
            
            if choice == "1":
                self.record_donation(user_email)
            elif choice == "2":
                self.list_user_donations(user_email)
            elif choice == "0":
                break
            else:
                print("Ghalat choice. Dobara koshish karein!")

if __name__ == "__main__":        
    system = DonationSystem(user_file='C:\\simple_users.txt', donor_file='C:\\simple_donors.txt', receiver_file='C:\\simple_receivers.txt', donation_file='C:\\simple_donations.txt')
    while True:
        print("\n--- Donation Management System ---")
        print("1. User Register (Naya account banayein)")
        print("2. User Login")
        print("3. Admin Login")
        print("0. Exit (Band karein)")

        choice = input("Apna choice darj karein: ")

        if choice == "1":
            system.register_user()
        elif choice == "2":
            system.login_user()
        elif choice == "3":
            system.admin_login()
        elif choice == "0":
            print("Application band ho rahi hai. Saara data save ho chuka hai.")
            break
        else:
            print("Ghalat choice. Dobara koshish karein.")
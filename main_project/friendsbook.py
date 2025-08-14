import pickle, os.path

class my_contacts:
    
    def dump_data(self):
        with open("main_project/my_contacts.pickle", "wb") as pkl:
            pickle.dump(self.contacts, pkl)
            pkl.close()

    def load_data(self):
        if os.path.exists("main_project/my_contacts.pickle"):
            with open("main_project/my_contacts.pickle", "rb") as pkl:
                self.contacts = pickle.load(pkl)
                pkl.close()
    
    def __init__(self):
        self.contacts: dict = {}
        self.fullname: str
        self.age: int
        self.gender: str
        self.kinship: str
        self.load_data()
        self.contacts_exsist: bool = False
    
    def contact_list(self):
        return self.contacts
    
    def add_contact(self, fullname, age, gender, kinship):
        for index in range(1, len(self.contacts) + 2):
            if str(index) in self.contacts:
                continue
            else:
                self.contacts[str(index)] = {"fullname": fullname, "age": age, "gender": gender, "kinship": kinship}
                break
        self.dump_data()

    def del_contact(self, contact_id):
        if self.contacts:
            try:
                del self.contacts[str(contact_id)]
                self.dump_data()
            except:
                print("Contact Was Not Found")
        else: print("There are no contacts")
    
    def update_contact(self, contact_id, fullname, age, gender, kinship):
        if self.contacts:
            try:
                self.contacts[str(contact_id)] = {"fullname": fullname, "age": age, "gender": gender, "kinship": kinship}
                self.dump_data()
            except:
                print("Contact Was Not Found")
        else: print("There are no contacts to edit.")

'''
####################################################################################################
'''

class my_groups:
    def __init__(self):
        self.groups = {}
        self.next_id = 1
        self.load_data()
        
    def add_group(self, name, tag, members):
        self.groups[str(self.next_id)] = {"name": name, "tag": tag, "members": members}
        self.next_id += 1
        self.dump_data()
        
    def del_group(self, group_id):
        if group_id in self.groups:
            del self.groups[group_id]
            self.dump_data()
    
    def group_list(self):
        return self.groups
    
    def dump_data(self):
        with open("main_project/my_groups.pickle", "wb") as pkl:
            pickle.dump((self.groups, self.next_id), pkl)
    
    def load_data(self):
        if os.path.exists("main_project/my_groups.pickle"):
            with open("main_project/my_groups.pickle", "rb") as pkl:
                self.groups, self.next_id = pickle.load(pkl)

contact = my_contacts()
group = my_groups()
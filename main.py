from pyscript import document

#defines functions and class for the program
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"✨ <b>{self.name}</b> from {self.section} (Loves {self.favorite_subject})"

#initializes the classmate list with two classmates
classm = [
    Classmate("Pauline", "Topaz", "English"),
    Classmate("Aurora", "Topaz", "Social Studies")
]

#function to add new classmate information from the input fields
def add_info(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    #checks if all fields are filled before adding the new classmate to the list
    if name and section and subject:
        new_student = Classmate(name, section, subject)
        classm.append(new_student)
        document.getElementById("name").value = ""
        document.getElementById("subject").value = ""
        document.getElementById("output").innerHTML = "<b>Added successfully!</b>"
    else:
        document.getElementById("output").innerHTML = "<b>Fields cannot be empty!</b>"
        
#function to display the list of classmates in the output div
def show_output(event):
    output_div = document.getElementById('output')
    output_div.innerHTML = ""
    for person in classm:
        output_div.innerHTML += f"<p>{person.introduce()}</p>"
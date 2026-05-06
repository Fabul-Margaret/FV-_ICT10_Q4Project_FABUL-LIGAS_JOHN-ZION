from pyscript import document, display
import matplotlib.pyplot as plt

# Data for the attendance tracker
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
absences = [0, 0, 0, 0, 0]                                             #this code quite simillar to the ones that Zion and I used tweaked it out a pit to be mmore effecient 

# Function to update the attendance data and display the graph
def see_stuff(e):
    absent_input = document.getElementById('absent').value
    day_select = document.getElementById('Month').value

# this is a check to make sure that the user has filled in all the details
    if not absent_input or not day_select:
        document.getElementById('output').innerHTML = "Fill in all details!"  #acts as a check to make sure that the user has filled in all the details and if not it will prompt them to do so instead of just crashing or giving an error.
        return
# this is the code that updates the absences list with the new data input by the user and then creates a graph to display the attendance data for the week.
    day_index = days.index(day_select)
    absences[day_index] = int(absent_input)

    chart_area = document.getElementById('chart-area')
    chart_area.innerHTML = ""
    
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(days, absences, marker='o', color='#606C38', linewidth=3, markersize=8)  #basically just a graph that shows the absences for each day of the week, it updates every time the user inputs new data and clicks the button.
    ax.set_title("Weekly Absences", color='#283618', fontweight='bold')
    ax.set_facecolor('#FEFAE0')
    fig.patch.set_facecolor('#FEFAE0')
    
    display(fig, target='chart-area')
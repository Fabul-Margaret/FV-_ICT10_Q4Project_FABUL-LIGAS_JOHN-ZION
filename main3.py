from pyscript import document

# List of your class activities
class_photos = [
    {"url": "Aud.png", "caption": "Audrey getting first place in Ted Talk 2026"},
    {"url": "Cy.png", "caption": "Cyrenne getting awarded the leadership medal for CAT graduation"},
    {"url": "fil.png", "caption": "FIl SPIKE GOD"},
    {"url": "Gio.png", "caption": "Gio being whimsical in JCO."},    #used this code insted of coding in html so we have the liberty of adding as much as we want image-wise and it won't affect the layput that much. Plus it's much easier and simpler to do. 
    {"url": "JV.png", "caption": "JV getting first place in public speaking."},
    {"url": "Nathan.png", "caption": "Nathan being awesome!"},
    {"url": "Riso.png", "caption": "Riso being a fantastic band member."},
    {"url": "Zion.png", "caption": "Being Saudi in AMUN"}
]

# Function to render photos in the grid, also the very layout/design that will be used.        
def render_photos():
    grid = document.getElementById("photo-grid")
    for item in class_photos:
        card = f"""
        <div class="photo-card">
            <img src="{item['url']}" alt="Activity">
            <div class="desc">{item['caption']}</div>
        </div>
        """ 
        grid.innerHTML += card #adds photos to grid

render_photos()
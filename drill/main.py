from pyscript import document 

# base groups for the club grades example
g7 = {"Squirtle"}
g8 = {"Dragonite"}
g9 = {"Jigglypuff"}
g10 = {"Lucario"}

# combine everything into the top
full_set = g7 | g8 | g9 | g10

def add_member(e):
    global full_set
    
    # html layout
    txt1 = document.getElementById("first_name").value
    txt2 = document.getElementById("last_name").value
    
    # stick into a new set item
    joined_name = txt1 + " " + txt2
    fresh_set = {joined_name}
    
    # union tool to combine sets
    full_set = full_set | fresh_set
    
    # for alphabetical order
    sorted_names = sorted(list(full_set))
    
    # formatting output string block
    list_str = "<br> - ".join(sorted_names)
    size = len(full_set)
    
    # etc
    target_box = document.getElementById("output")
    target_box.innerHTML = f"All members:<br> - {list_str}<br><br>Total members: {size}"
    
    # reset form fields back to blank
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""
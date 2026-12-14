from pyscript import document

# my details
name = "Rafa"
region = "Manila"
partner = "Mew"
badge1 = "Psychic"
badge2 = "Soul"
quote = " A Quote from a Pokemon Movie: It is what you do with the gift of life that determines who you are."

# show them on the page
document.getElementById("trainer_name").innerText = "Trainer " + name
document.getElementById("region").innerText = region
document.getElementById("partner").innerText = partner
document.getElementById("quote").innerText = '"' + quote + '"'

# make the two badges
badge_style = 'class="badge bg-warning text-dark me-2 mb-2 p-2"'
document.getElementById("badges").innerHTML = (
    "<span " + badge_style + ">" + badge1 + "</span>"
    + "<span " + badge_style + ">" + badge2 + "</span>"
)
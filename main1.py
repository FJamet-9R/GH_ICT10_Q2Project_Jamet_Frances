from pyscript import display, document

def art(a):
    document.getElementById("clubs").innerHTML = ""
    art_club = {
        'Name' : 'Art Club',
        'Description' : 'A community for those who share a passion for art',
        'Meeting Time' : 'Monday and Wednesday 1:30-3:30 PM' ,
        'Location' : 'Room 607',
        'Administrator' : 'Ms. Uena',
        'Current Number of Members' : '19',
    }

    display(art_club, target = "clubs")
   
    


def literature(l):
    document.getElementById("clubs").innerHTML = ""
    literature_club = {
        'Name' : 'Literature Club',
        'Description' : 'Create beautifully written pieces with a group who is dedicated towards doing the same!',
        'Meeting Time' : 'Wednesday 2:30-3:30 PM' ,
        'Location' : 'Room 701',
        'Administrator' : 'Mr. Villianueva',
        'Current Number of Members' : '14',
    }

    display(literature_club, target = "clubs")


def drama(d):
    document.getElementById("clubs").innerHTML = ""
    drama_club = {
        'Name' : 'Drama Club',
        'Description' : 'A club dedicated to acting and performances--- usually making an appearance in school events and school plays.',
        'Meeting Time' : 'Tuesday 2:00-6:30 PM' ,
        'Location' : 'Room 609',
        'Administrator' : 'Ms. Hernandez',
        'Current Number of Members' : '17',
    }

    display(drama_club, target = "clubs")

def badminton(b):
    document.getElementById("clubs").innerHTML = ""
    badminton_club = {
        'Name' : 'Badminton Club',
        'Description' : 'Find people to play badminton with after school! Open for all skills and all levels.',
        'Meeting Time' : 'Friday 2:00-3:00PM' ,
        'Location' : 'Campus Field Area 02',
        'Administrator' : 'Ms. Mogal',
        'Current Number of Members' : '21',
    }

    display(badminton_club, target = "clubs")


def debate(l):
    document.getElementById("clubs").innerHTML = ""
    debate_club = {
        'Name' : 'Debate Club',
        'Description' : 'Fight and debate over various topics concering the media.',
        'Meeting Time' : 'Thursday 1:00PM-3:00PM' ,
        'Location' : 'Room 709',
        'Administrator' : 'Mr. Adia',
        'Current Number of Members' : '9',
    }

    display(debate_club, target = "clubs")
    



def orchestra(d):
    document.getElementById("clubs").innerHTML = ""
    orchestra = {
        'Name' : 'School Orchestra',
        'Description' : 'An orchestra full of various talented performers that are often seen during school performances. Open for autitions to any and all instrument players!',
        'Meeting Time' : 'Monday and Friday 2:00-4:00PM' ,
        'Location' : 'Room 605',
        'Administrator' : 'Ms. Habalo',
        'Current Number of Members' : '23',
    }

    display(orchestra, target = "clubs")

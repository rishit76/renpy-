define config.console = True

define e = ("Divya")
define f = ("Rishit")
define g = ("Waiter")

default done_cafe = False
default done_dhaba = False
default quiz_score = 0

image bga = im.Scale("images/background.jpg", 1920, 1080)
image bgb = im.Scale("images/backgroundtwo.jpg", 1920, 1080)
image bgc = im.Scale("images/backgroundthree.jpg", 1920, 1080)
image bgd = im.Scale("images/backgroundfour.jpg", 1920, 1080)
image bge = im.Scale("images/backgroundfive.jpg", 1920, 1080)
image e = "images/divya.png"
image f = "images/rishit.png"
image g = "images/waiter.png"

transform Rishit_position:
    xalign 0.1
    yalign 0.7

transform Divya_position:
    xalign 0.9
    yalign 0.7

transform Waiter_position:
    xalign 0.5
    yalign 0.7

label start:
    scene bga with fade
    play music "audio/music.mp3.mp3"
    show e at Divya_position with fade
    e "Hello"
    show f at Rishit_position with fade
    f "Hello, how are you?"
    scene bgb with fade
    show e at Divya_position with dissolve
    e "I am fine. What about you?" 
    show f at Rishit_position with dissolve
    f "I am also fine"
    jump destination_choices

label destination_choices:
    menu:
        "Cafe chalte hai" if not done_cafe:
            $ done_cafe = True
            jump go_cafe
    
        "Dhaba chalte hai" if not done_dhaba:
            $ done_dhaba = True
            jump go_dhaba

        "Let's move":
            jump ending_scene

label go_cafe:
    e "YAYAYAYAYAYAYA"
    f "CHALOOOO"
    scene bgc with fade
    show f at Rishit_position with dissolve
    show e at Divya_position with dissolve
    show g at Waiter_position with dissolve
    jump ending_scene

label go_dhaba: 
    e "Okay but cafe wouldve been better"
    f "its okay"
    jump destination_choices

label ending_scene:
    if done_cafe and done_dhaba:
        e "Take out bhi kara lenge"

    elif done_cafe:
        play music "audio/cafe_music.mp3"
        g "hello sir and maam, what would you want today?"
        e "We would like to have Lasagna, please."
        f "And i would like to have pasta."
        g "Anything else? Maam and Sir?"
        e "No. Nothing else for today."
        scene bge with dissolve
        show f at Rishit_position with dissolve
        show e at Divya_position with dissolve
        e "Enjoyed a lot, right?"
        e "Take out bhi kara lete hai, hehe"
        f "Okay ji"
        scene bgd with dissolve 

    elif done_dhaba:
        f "Ate a lot man"
        e "Its okay, as you love eating"

    elif "Let's move":
        e "Yes"
    jump mini_quiz

label mini_quiz:
    "QUICK CHECK: what did you learn from this interaction?"

    menu: 
        "Is cafe good?":
            $ quiz_score += 1
            "Correct! Yes! Cafe is good. Go Cafe!"
            jump mini_quiz

        "Is Dhaba good?":
            $ quiz_score -= 1
            "Yes. Dhaba not good."
            jump mini_quiz

        "Should we eat very good?":
            $ quiz_score += 2
            "YES! WE SHOULD EAT GOOD EVERYDAY!."
            jump show_results

label show_results:
    "Your final score is [quiz_score] out of 3"

    stop music fadeout 3.0
    hide e with dissolve
    hide f with dissolve


    return


  
define s = Character("Stan")
define stewie = Character("Stewie")
define steven = Character("Steven")
define f = Character("Finn")
define t = Character("Theodore")
define m = Character("Mabel")

image bg living room = im.Scale("images/living_room.png", config.screen_width, config.screen_height)
image bg garden = im.Scale("images/garden.png", config.screen_width, config.screen_height)



label start:
    scene bg living room
    "All four of you are sitting in your parents' room."
    "The room is hot."
    "Your mum and dad are also in the room, seated slightly higher than you."
    t "I have brought you all here today to inform you of some very sad news."
    t "All of you will find this news a great shock, and I am afraid it will cause cracks in our family."
    s "What is it?"
    "Theodore Ashford had four boys. He was 60 years old, and his wife was Mabel Ashford."
    "He was a man who loved to play."
    "Chess, board games, cards."
    "Everything was a game to him."
    "One time, I asked him what he knew about Monaco for a school project."
    "He told me to wait, and printed out a puzzle of Monaco for me to do."
    "It didn't help me with my project, but it was fun."
    t "I received a call from the doctor this week. He informed me that I only have one month left to live."
    "Everyone's face crumples."
    "Everyone cries and weeps."
    "You know not everyone is really sad."
    "You know some of you are acting."
    stewie "Why, Pa, why?"
    t "I have pancreatic cancer."
    t "It's been growing in me for years."
    t "If only I had stopped putting off that blood test."
    s "I love you so much, Pa. This can't be happening."
    t "I'm sorry, Stan. I'm so sorry."
    f "Why didn't you tell us?"
    t "I started treatment as soon as I found out. But it was unsuccessful. I didn't want to scare you."
    t "Only your mum and I knew. We didn't want to tell anybody."
    f "So we only have one month with you? Thats it?"
    "You speak up to say something."
    steven "I'm sorry dad. I'm so, so, so sorry. This is all my fault!"
    "Everyone in the room looks at you, confused."
    t "What? It isn't steven. Not in the slightest."
    steven "You always told me to organise your blood test, but I was always too busy!"
    steven "I'm so sorry. I'm the worst son in the world."
    t "Steven, your a doctor, of course your going to be busy."
    "You have only set a few scentences, but you have already made the whole night about you."
    steven "I'm sorry. I need some time alone."
    t "It's okay steven. Please, take as much time as you need."
    "You walk outside of your Dads mansion."
    scene bg garden
    "You regret storming out."
    "But you know that it was better for you."
    "You sit down outside, on one of the benches."
    "It is a sunny day. The clouds are drifting slowly and making patterns in the sky."
    "You like looking at clouds and imagining a picture behind them."
    "You also like how everyone sees clouds differently."
    "You lie down crying."
    "Your dad is dying. You should be spending time with him now."
    menu:
        "Go back to the family":
            jump back_into_family_room
        "Spend more time alone":
            "You stay ouside, for hours. Just thinking, crying and spiraling."
            "Flutters of emotions rush through your brain, feeling like electric shcokcs."
            "It's painful, and draining."
            "After an hour you decide you want to go back to your family"
            jump back_into_family_room

label back_into_family_room:
    scene bg living room
    "You walk back into the room where your family sits"
    t "Steven, your back!"
    steven "How are you happy dad?"
    t "I have had some time to process it."
    t "But now that stewie is back, I have some good news."
    t "Mabel, would you like to tell them?"
    m "Ok."
    "Your mum breathes in."
    m "We will be going on a family trip around the world, to cross off your dads bucket list!"
    "She expects everyone to cheer, but everyone stays silent."
    t "Yay!"
    f "I don't think I can handle it."
    t "We can all do this"
    "Nobody else wants to defy your dad."
    t "So everyones free?"
    stewie "Ok"
    s "Sounds like fun!"
    f "I'm in."
    menu:
        "Say yes":
            "Sure"
        "Say yes (You have no choice)":
            "I guess I have no choice."
    t "Amazing! Our flights are booked for this afternoon!"
    s "What?"

    return

# how can I stop using the word yuo over nad over and over.
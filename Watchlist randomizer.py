import random
Serie_Action = ["Alice in Borderland", "All Of Us Are Dead", "Arrow", "Band Of Brothers", "Cobra Kai", "Daredevil", "Game Of Thrones", "Lupin", "Money Heist", "Outer Banks", "Person of Interest", "Prison Break", "Supacell", "The 100", "The Boys", "The Gentlemen", "The Walking Dead", "The Witcher", "Umbrella Academy", "Vikings", "Warrior", "Weak Hero"]
Serie_Adventure = ["1899", "Arrow", "Game Of Thrones", "Godless", "Outer Banks", "The 100", "The Walking Dead", "The Witcher", "Vikings", "Warrior", "S.W.A.T."]
Serie_Biography = ["Goodfellas"]
Serie_Comedy = ["Cobra Kai", "Deli Boys", "Empire", "How To Sell Drugs Online", "Never Have I Ever", "Shameless", "Succession", "The Boys", "The Gentlemen", "The Office", "Umbrella Academy"]
Serie_Crime = ["A Killer Paradox", "Arrow", "Breaking Bad", "Clickbait", "Dark", "Dept.Q", "Dexter", "Daredevil", "Goodfellas", "Lupin", "Mindhunter", "Money Heist", "Ozark", "Peaky Blinders", "Person of Interest", "Prison Break", "Pyramid Game", "Snowfall", "The Godfather", "The Gentlemen", "The Sinner", "The Sopranos", "The Wire", "Vigilante", "Warrior", "Weak Hero", "When They See Us", "S.W.A.T."]
Serie_Drama = ["1899", "A Killer Paradox", "Alice in Borderland", "All Of Us Are Dead", "Arrow", "Band Of Brothers", "Behind Her Eyes", "Breaking Bad", "Buffy The Vampire Slayer", "Chernobyl", "Clickbait", "Cobra Kai", "Dark", "Dept.Q", "Dexter", "Deli Boys", "Daredevil", "Echoes", "Empire", "From", "Game Of Thrones", "Ginny and Georgia", "Godless", "Goodfellas", "H/Jack", "How To Sell Drugs Online", "Lupin", "Mad Men", "Manifest", "Midnight Mass", "Mindhunter", "Money Heist", "Never Have I Ever", "Night Has Come", "Outer Banks", "Ozark", "Peaky Blinders", "Person of Interest", "Prison Break", "Silo", "Shameless", "Snowfall", "Stranger Things", "Succession", "Supacell", "Swagger", "The 100", "The Boys", "The Gentlemen", "The Leftovers", "The Sinner", "The Sopranos", "The Walking Dead", "The Wire", "The Witcher", "Twin Peaks", "Umbrella Academy", "Vigilante", "Vikings", "Warrior", "Weak Hero", "When They See Us", "S.W.A.T."]
Serie_Fantasy = ["Buffy The Vampire Slayer", "Game Of Thrones", "Stranger Things", "The Witcher", "Umbrella Academy"]
Serie_Historical = ["Mad Men", "Peaky Blinders", "The Sopranos", "Vikings", "Warrior"]
Serie_History = ["Band Of Brothers", "Chernobyl", "Godless", "Peaky Blinders", "Vikings", "When They See Us"]
Serie_Horror = ["1899", "All Of Us Are Dead", "Buffy The Vampire Slayer", "From", "Midnight Mass", "Stranger From Hell", "Stranger Things", "The Walking Dead", "Twin Peaks", "The Witcher"]
Serie_Legal = ["Daredevil", "When They See Us"]
Serie_Martial_Arts = ["Cobra Kai", "Warrior"]
Serie_Mockumentary = ["The Office"]
Serie_Mystery = ["1899", "A Killer Paradox", "Alice in Borderland", "All Of Us Are Dead", "Arrow", "Behind Her Eyes", "Clickbait", "Dark", "Dept.Q", "Dexter", "Echoes", "From", "Ginny and Georgia", "H/Jack", "Lupin", "Manifest", "Midnight Mass", "Outer Banks", "Person of Interest", "Pyramid Game", "Silo", "Stranger Things", "The 100", "The Cage", "The Leftovers", "The Sinner", "The Walking Dead", "Twin Peaks", "Umbrella Academy", "Warrior"]
Serie_Neo_noir = ["Ozark"]
Serie_Period_Piece = ["Mad Men", "Peaky Blinders"]
Serie_Political = ["The Wire"]
Serie_Political_Thriller = ["Fubar"]
Serie_Post_Apocalypse = ["The Walking Dead"]
Serie_Psychological = ["The Leftovers", "Stranger From Hell", "The Sopranos"]
Serie_Psychological_Drama = ["Dexter"]
Serie_Psychological_Thriller = ["Mindhunter", "The Sinner"]
Serie_Reality_TV = ["Empire"]
Serie_Revenge = ["Vigilante"]
Serie_Romance = ["Buffy The Vampire Slayer", "Game Of Thrones", "Ginny and Georgia", "Never Have I Ever", "The Witcher", "Vikings"]
Serie_Saga = ["The Godfather"]
Serie_Satire = ["Shameless", "Succession", "The Boys"]
Serie_Sci_Fi = ["1899", "Alice in Borderland", "All Of Us Are Dead", "Dark", "From", "H/Jack", "Manifest", "Person of Interest", "Silo", "Stranger Things", "Supacell", "The 100", "The Cage"]
Serie_Sitcom = ["The Office"]
Serie_Slice_OF_Life = ["Deli Boys"]
Serie_Sports = ["Cobra Kai", "Swagger"]
Serie_Superhero = ["Arrow", "Daredevil", "The Boys", "Umbrella Academy"]
Serie_Supernatural = ["A Killer Paradox", "Behind Her Eyes", "Buffy The Vampire Slayer", "Dark", "Echoes", "From", "Manifest", "Midnight Mass", "Stranger Things", "The Leftovers", "The Walking Dead", "The Witcher", "Twin Peaks"]
Serie_Suspense = ["Midnight Mass", "Prison Break"]
Serie_Teen = ["All Of Us Are Dead", "Buffy The Vampire Slayer", "Ginny and Georgia", "How To Sell Drugs Online", "Never Have I Ever", "Outer Banks", "Supacell", "The 100", "Weak Hero"]
Serie_Thriller = ["1899", "A Killer Paradox", "Alice in Borderland", "Arrow", "Behind Her Eyes", "Breaking Bad", "Clickbait", "Dark", "Dept.Q", "Dexter", "Daredevil", "Echoes", "Fubar", "H/Jack", "How To Sell Drugs Online", "Lupin", "Mindhunter", "Money Heist", "Night Has Come", "Ozark", "Peaky Blinders", "Person of Interest", "Prison Break", "Pyramid Game", "Silo", "Snowfall", "Stranger From Hell", "The 100", "The Boys", "The Cage", "The Sinner", "The Wire", "The Gentlemen", "Vigilante", "Warrior"]
Serie_War = ["Band Of Brothers", "Chernobyl", "Game Of Thrones", "Vikings"]
Serie_Western = ["Godless", "The Walking Dead"]
Serie_Workplace = ["The Office"]
Serie_Experimental = ["Twin Peaks"]
Serie_Surreal = ["Twin Peaks"]
Serie_Based_On_True_Events = ["When They See Us"]
Serie_Classic = ["The Godfather"]
Serie_Dystopian = ["Silo"]
Serie_Heist = ["Lupin", "Money Heist"]
Anime_Romance = ["2.5 Dimensional Seduction", "3D Kanojo: Real Girl", "A Couple of Cuckoos", "A Silent Voice", "Ao no Hako (Blue Box)", "Boku no Kokoro no Yabai Yatsu", "Clannad: After Story", "Fruits Basket", "Hige wo Soru", "I Want to Eat Your Pancreas", "Juliet of Boarding School", "Kaguya-sama: Love Is War", "Kimi ni Todoke", "Maid Sama", "Masamune-kun's Revenge", "More Than a Married Couple", "My Dress-Up Darling", "My Happy Marriage", "My Little Monster", "Nisekoi", "Oregairu", "Our Dating Story", "ReLIFE", "Rent-a-Girlfriend", "Sakurasou no Pet na Kanojo", "Say I Love You", "Shikimori: Not Just a Cutie", "The 100 Girlfriends", "The Angel Next Door", "The Café Terrace and Its Goddesses", "Tonikaku Kawaii", "Tying the Knot With an Amagami Sister", "We never Learn", "Wotakoi", "Your Lie in April", "Your Name"]
Anime_Comedy = ["2.5 Dimensional Seduction", "3D Kanojo: Real Girl", "A Couple of Cuckoos", "Aharen Is Indecipherable", "Boku no Kokoro no Yabai Yatsu", "Grand Blue", "Juliet of Boarding School", "Kaguya-sama: Love Is War", "KonoSuba", "Maid Sama", "Masamune-kun's Revenge", "More Than a Married Couple", "My Dress-Up Darling", "My Little Monster", "Nisekoi", "Our Dating Story", "ReLIFE", "Rent-a-Girlfriend", "Sakurasou no Pet na Kanojo", "Shikimori: Not Just a Cutie", "Shimoneta", "The 100 Girlfriends", "The Café Terrace and Its Goddesses", "Tonikaku Kawaii", "Tying the Knot With an Amagami Sister", "We never Learn", "Wotakoi"]
Anime_School = ["2.5 Dimensional Seduction", "3D Kanojo: Real Girl", "A Couple of Cuckoos", "Aharen Is Indecipherable", "Ao no Hako (Blue Box)", "Boku no Kokoro no Yabai Yatsu", "Charlotte", "Fruits Basket", "Hige wo Soru", "Juliet of Boarding School", "Kaguya-sama: Love Is War", "Kimi ni Todoke", "Maid Sama", "Masamune-kun's Revenge", "More Than a Married Couple", "My Dress-Up Darling", "My Little Monster", "Nisekoi", "Oregairu", "Our Dating Story", "ReLIFE", "Rent-a-Girlfriend", "Sakurasou no Pet na Kanojo", "Say I Love You", "Shikimori: Not Just a Cutie", "The 100 Girlfriends", "The Angel Next Door", "The Café Terrace and Its Goddesses", "Tonikaku Kawaii", "Tying the Knot With an Amagami Sister", "We never Learn"]
Anime_Ecchi = ["2.5 Dimensional Seduction", "KonoSuba", "Rent-a-Girlfriend", "Shimoneta", "The 100 Girlfriends", "The Café Terrace and Its Goddesses", ]
Anime_Action = ["86 (Eighty-Six)", "Akame ga Kill", "Danmachi", "Dororo", "Fire Force", "Fate", "Hellsing", "Hellsing Ultimate", "Mushoku Tensei", "Overlord", "Re:Zero", "Solo Leveling", "One Piece", "That Time I Got Reincarnated", "The Future Diary", "The Rising of the Shield Hero", "Yona Of The Dawn"]
Anime_Sci_Fi = ["86 (Eighty-Six)", "A Silent Voice", "Steins;Gate", ]
Anime_Mecha = ["86 (Eighty-Six)"]
Anime_Drama = ["A Silent Voice", "Angel Beats", "Clannad: After Story", "Charlotte", "Fruits Basket", "Hige wo Soru", "Hotarubi no Mori e", "I Want to Eat Your Pancreas", "My Happy Marriage", "Oregairu", "Say I Love You", "Violet Evergarden", "Your Lie in April", "Your Name"]
Anime_Slice_of_Life = ["A Silent Voice", "Ao no Hako (Blue Box)", "Fruits Basket", "Grand Blue", "Hige wo Soru", "Hotarubi no Mori e", "I Want to Eat Your Pancreas", "Kimi ni Todoke", "My Happy Marriage", "ReLIFE", "Rent-a-Girlfriend", "The Angel Next Door", "Tonikaku Kawaii", "Violet Evergarden", "Wotakoi", "Your Lie in April", "Your Name"]
Anime_Tragedy = ["A Silent Voice", "Angel Beats", "Hotarubi no Mori e", "I Want to Eat Your Pancreas", "Violet Evergarden", "Your Lie in April", "Your Name"]
Anime_Supernatural = ["Angel Beats", "Another", "Clannad: After Story", "Charlotte", "Dororo", "Fire Force", "Fate", "Hellsing", "Hellsing Ultimate", "Mushoku Tensei", "Overlord", "Re:Zero", "Shimoneta", "Tasogare Otome x Amnesia", "The Future Diary"]
Anime_Horror = ["Another", "Hellsing", "Hellsing Ultimate", "Perfect Blue", "Tasogare Otome x Amnesia"]
Anime_Mystery = ["Another", "Perfect Blue", "Steins;Gate", "Tasogare Otome x Amnesia", "The Future Diary"]
Anime_Fantasy = ["Danmachi", "Dororo", "Fate", "KonoSuba", "Mushoku Tensei", "Overlord", "Re:Zero", "Solo Leveling", "That Time I Got Reincarnated", "The Rising of the Shield Hero", "Yona Of The Dawn"]
Anime_Isekai = ["Danmachi", "KonoSuba", "Overlord", "Re:Zero", "That Time I Got Reincarnated", "The Rising of the Shield Hero"]
Anime_Psychological = ["Perfect Blue", "Steins;Gate", "The Future Diary"]
Anime_Alle = ["2.5 Dimensional Seduction ", "3D Kanojo: Real Girl ", "86 (Eighty-Six)", "A Couple of Cuckoos", "A Sign of Affection", "A Silent Voice", "Aharen Is Indecipherable", "Akame ga Kill", "Aho Girl", "Angel Beats", "Another", "Another Layer", "Ao no Hako", "Apotheker's Diary", "Arifureta: From Commonplace to World's Strongest", "Boku no Kokoro no Yabai Yatsu", "Black Clover", "Blue Box", "Blue Spring Ride", "Call of the Night", "Cautious Hero: The Hero is Overpowered but Overly Cautious", "Charlotte", "Chained Soldier", "Chivalry Of A Failed Knight", "Clannad: After Story", "Danmachi", "Death Parade", "Dororo", "Fate", "Fire Force", "Food Wars", "Fruits Basket", "Full Metal Panic", "Gushing Over Magical Girls", "Grand Blue", "Hellsing", "Hellsing Ultimate", "Hibike! Euphonium", "High School DxD", "High School of the Dead", "Hige wo Soru", "Hotarubi no Mori e", "Hyakkano", "I Killed Slimes for 300 Years and Maxed Out My Level", "I Want to Eat Your Pancreas", "Juliet of Boarding School", "Kaguya-sama: Love Is War", "Killing Bites", "Kimi ni Todoke", "KonoSuba: God's Blessing on This Wonderful World!", "Kurakon", "Lazarus", "Link Click", "Make Heroine", "Maid Sama", "Masamune-kun's Revenge", "Medakawa", "Mob Psycho 100", "More Than a Married Couple", "But Not Lovers", "My Happy Marriage", "My Little Monster", "Mystery Disappearances", "Nisekoi", "No Game No Life", "Oregairu", "Oshi no Ko", "Our Dating Story", "Overlord", "Perfect Blue", "Plastic Memories", "Pop Team Epic", "Pseudo Harem", "Re:Zero", "ReLIFE", "Renai Flops", "Rent-a-Girlfriend", "Ride Your Wave", "Sakurasou no Pet na Kanojo ", "Sakamoto Desu ga?", "Say I Love You", "Shangri-La Frontier", "Shikimori: Not Just a Cutie", "Shimoneta", "Sounds of Life", "Spice and Wolf", "Steins;Gate", "Summer Ghost", "Suzume", "Tasogare Otome x Amnesia", "Takt op.Destiny", "The 100 Girlfriends Who Really, Really, Really, Really, Really Love You", "The Angel Next Door", "The Beginning After the End", "The Café Terrace and Its Goddesses", "The Dangers in My Heart", "The Future Diary", "The Most Notorious Evil Runs the World's Greatest Clan", "The Rising of the Shield Hero", "The Tunnel to Summer", "To Love Ru", "Tomodachi ame", "Tonikaku Kawaii", "Tying the Knot With an Amagami Sister", "Violet Evergarden", "Weathering With You", "We never Learn", "Welcome to the NHK", "Why the Hell Are You Here, Teacher!?", "Wind Breaker", "Wotakoi", "Yona Of The Dawn", "Your Lie in April", "Your Name"]
Genren_Anime = { 
  "Romance": Anime_Romance, 
  "Comedy": Anime_Comedy, 
  "School": Anime_School, 
  "Ecchi": Anime_Ecchi, 
  "Action": Anime_Action, 
  "Sci-Fi": Anime_Sci_Fi, 
  "Mecha": Anime_Mecha, 
  "Drama": Anime_Drama, 
  "Slice of Life": Anime_Slice_of_Life, 
  "Tragedy": Anime_Tragedy, 
  "Supernatural": Anime_Supernatural, 
  "Horror": Anime_Horror, 
  "Mystery": Anime_Mystery, 
  "Fantasy": Anime_Fantasy, 
  "Isekai": Anime_Isekai,
  "Psychological": Anime_Psychological,
  "Alle": Anime_Alle, 
}
Genren_Serien = {
  "Action": Serie_Action,
  "Adventure": Serie_Adventure,
  "Biography": Serie_Biography,
  "Comedy": Serie_Comedy,
  "Crime": Serie_Crime,
  "Drama": Serie_Drama,
  "Fantasy": Serie_Fantasy,
  "Historical": Serie_Historical,
  "History": Serie_History,
  "Horror": Serie_Horror,
  "Legal": Serie_Legal,
  "Martial Arts": Serie_Martial_Arts,
  "Mockumentary": Serie_Mockumentary,
  "Mystery": Serie_Mystery,
  "Neo-noir": Serie_Neo_noir,
  "Period Piece": Serie_Period_Piece,
  "Political" : Serie_Political,
  "Political Thriller": Serie_Political_Thriller,
  "Post-Apocalypse": Serie_Post_Apocalypse,
  "Psychological": Serie_Psychological,
  "Psychological Drama": Serie_Psychological_Drama,
  "Psychological Thriller": Serie_Psychological_Thriller,
  "Reality-TV": Serie_Reality_TV,
  "Revenge": Serie_Revenge,
  "Romance": Serie_Romance,
  "Saga": Serie_Saga,
  "Satire": Serie_Satire,
  "Sci-Fi": Serie_Sci_Fi,
  "Sitcom": Serie_Sitcom, 
  "Slice Of Life": Serie_Slice_OF_Life,
  "Sports": Serie_Sports,
  "Superhero": Serie_Superhero,
  "Supernatural": Serie_Supernatural,
  "Suspense": Serie_Suspense,
  "Teen": Serie_Teen,
  "Thriller": Serie_Thriller,
  "War": Serie_War,
  "Western": Serie_Western,
  "Workplace": Serie_Workplace,
  "Experimental": Serie_Experimental,
  "Surreal": Serie_Surreal,
  "Based On True Events": Serie_Based_On_True_Events,
  "Classic": Serie_Classic,
  "Dystopian": Serie_Dystopian,
  "Heist": Serie_Heist,
}
antwort = ""
import random
antwort = ""
while antwort != "bye":
  antwort = input("Möchtest du einen Anime oder eine Serie schauen? Für Anime gebe Anime ein, für eine Serie gib Serie ein.: ")
  if antwort == "Anime":
    Frage_2 = input("""Okay, was für eine Genre hättest du gerne? Derzeit gibt es:
    Romance
    Comedy
    School
    Ecchi
    Action
    Sci-Fi
    Mecha
    Drama
    Slice of Life
    Tragedy
    Supernatural
    Horror
    Mystery
    Fantasy
    Isekai
    Psychological
    Bitte beachte, dass die Genre eins zu eins, wie hier abgebildet, eingegeben werden muss! 
    Du kannst dir aber auch einen aus allen Genren raussuchen lassen. Gebe dafür Alle ein! 
    Für eine Übersicht aller derzeitigen Titel, geben Sie bitte Titel ein:\n """)
    if Frage_2 in Genren_Anime:
      print(random.choice(Genren_Anime[Frage_2]))
    elif Frage_2 == "Titel":
      print(f"Hier sind alle derzeit verfügbaren Titel: {Anime_Alle}")
    else:
      print(f"Bitte achte darauf die Genre eins zu eins einzugeben und nicht {Frage_2}!")
  elif antwort == "Serie":
    Frage_3 = input("""Okay, was für eine Genre hättest du gerne? Derzeit gibt es:
    Action
    Adventure
    Biography
    Comedy
    Crime
    Drama
    Fantasy
    Historical
    History
    Horror
    Legal
    Martial Arts
    Mockumentary
    Mystery
    Neo-noir
    Period Piece
    Political
    Political Thriller
    Reality-TV
    Revenge
    Romance
    Saga
    Satire
    Sci-Fi
    Sitcom
    Slice Of Life
    Sports
    Superhero
    Supernatural
    Suspense
    Teen
    Thriller
    War
    Western
    Workplace
    Experimental
    Surreal
    Based On True Events
    Classic
    Dystopian
    Heist
    Bitte beachte, dass die Genre eins zu eins eingegeben werden muss:\n """)
    if Frage_3 in Genren_Serien:
      print(random.choice(Genren_Serien[Frage_3]))
    else:
      print(f"Bitte achte darauf die Genre eins zu eins einzugeben und nicht {Frage_3}!")
  elif antwort == "bye":
    print("Tschüss")
    break
  else:
    print("Ungültige Eingabe. Bitte gib entweder 'Anime', 'Serie' oder 'bye' ein.")
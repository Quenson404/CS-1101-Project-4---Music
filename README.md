# CS-1101-Project-4---Music
An interactive program which recommends their possible new favorite song for the user after having a ‘conversation’ with them through an UI interface. The UI interface will code for specific pathways, eventually providing the user with a song they would like based on their preferences (music genre, song length, frequency, tempo, etc.). The UI interface accesses an online music database that contains information about a song, like the tempo, frequency, genre, and more. Our code will narrow down the song choice of our user by finding a close match to the users’ inputs. Our program will have long term storage in the form of files that will keep the users recommended songs, allowing for continuous use of our program that returns unique songs.  

Breakdown of the project:  

  "Must have":  
    Storage what has been already recommended to the user, so the program doesn’t recommend it again. Recommend the user an album based on (ex. a parameter, or weighted scores rating their preferences) loops that continue asking users for inputs with exceptions built inside that avoids raising an error and stops the program. The UI interface structure that is composed of loops will expect a tree structure behind the scenes and go through unique branches with each user. Correct (specific for each exception) exception handling that tells the user what went wrong/ what to do next.
    "Should have": 
      Our own list of Music and our own data set that guides users to explore their preferences starting from a smaller entry point, then trying to match the closest sound in our data set. Simple code (docstrings, minimum number of operations used).
    "Could have":  
      A Full Dataset of Music from online archives with parameters extracted / built-inside access to outside resources.
    "Want to have": 
      Time and Space complexity improvement in our codes. Using multiple music datasets.
    
What each one wants & CAN DO 

  Mitchell: Constructing UI interface, with loops (while/for), that asks user for genre/ artist preference, using exceptions to guide the code further (exception with direct Error statement, opening/closing data base with music artist, genre, etc.
  Quenson: Preference matching our recommendation system: including weighing and rating the user’s specific interest in different areas and deciding how that will ultimately affect the output.  
  Laura: Ensuring that the songs recommended once are not repeated to the same user by using a txt file that keeps the full name of the user and the songs recommended to him. Collaborating in the construction of the UI interface through the connection of the database with the user’s preference and process of match. 
